#!/usr/bin/env node
/**
 * scout-swarm v3 PreToolUse Plan-Approval Hard Gate (Cross-platform: Windows / macOS / Linux)
 *
 * Behavior:
 * - Zero interference in normal sessions: if `.swarm/.plan-lock` does not exist, exits 0 immediately.
 * - While `.swarm/.plan-lock` is active (created when /scout-swarm starts):
 *   * Edit/Write/MultiEdit/NotebookEdit: ALLOWED only inside `.swarm/` (for plan.md / board.md).
 *     Blocked (exit 2) for all project source/test/config files.
 *   * Agent: ALLOWED only for read-only planning/scouting subagents
 *     (`swarm-scout`, `swarm-architect`, `Explore`, `Plan`).
 *     Blocked (exit 2) for writers, verifiers, or general-purpose agents.
 * - Stale-lock safeguard: locks older than 4 hours are automatically treated as stale and ignored.
 */

import fs from "node:fs";
import path from "node:path";

const STALE_LOCK_MS = 4 * 60 * 60 * 1000; // 4 hours

const ALLOWED_PLANNING_AGENTS = new Set([
  "swarm-scout",
  "swarm-architect",
  "explore",
  "plan",
]);

function readStdin() {
  return new Promise((resolve) => {
    let data = "";
    process.stdin.setEncoding("utf8");
    process.stdin.on("data", (chunk) => {
      data += chunk;
    });
    process.stdin.on("end", () => resolve(data));
    process.stdin.on("error", () => resolve(""));
  });
}

function normalizePath(p) {
  return path.resolve(p).replace(/\\/g, "/");
}

function findProjectRoot(startDir) {
  const envRoot = process.env.CLAUDE_PROJECT_DIR;
  if (envRoot && fs.existsSync(envRoot)) {
    return path.resolve(envRoot);
  }
  let dir = path.resolve(startDir || process.cwd());
  for (let i = 0; i < 12; i++) {
    if (
      fs.existsSync(path.join(dir, ".swarm", ".plan-lock")) ||
      fs.existsSync(path.join(dir, ".git"))
    ) {
      return dir;
    }
    const parent = path.dirname(dir);
    if (parent === dir) break;
    dir = parent;
  }
  return path.resolve(startDir || process.cwd());
}

function isInsideSwarmDir(targetPath, projectRoot) {
  if (!targetPath) return false;
  const resolvedTarget = path.isAbsolute(targetPath)
    ? path.resolve(targetPath)
    : path.resolve(projectRoot, targetPath);
  const swarmDir = path.resolve(projectRoot, ".swarm");
  const rel = path.relative(swarmDir, resolvedTarget);
  return rel === "" || (!rel.startsWith("..") && !path.isAbsolute(rel));
}

function block(reason) {
  process.stderr.write(`[scout-swarm plan-gate] BLOCKED: ${reason}\n`);
  process.exit(2);
}

async function main() {
  const raw = await readStdin();
  if (!raw.trim()) process.exit(0);

  let payload;
  try {
    payload = JSON.parse(raw);
  } catch {
    process.exit(0);
  }

  const projectRoot = findProjectRoot(payload.cwd);
  const lockFile = path.join(projectRoot, ".swarm", ".plan-lock");

  // Inactive outside /scout-swarm planning phase
  if (!fs.existsSync(lockFile)) {
    process.exit(0);
  }

  // Auto-ignore stale locks (>4h) so abandoned sessions never trap the user
  try {
    const stat = fs.statSync(lockFile);
    if (Date.now() - stat.mtimeMs > STALE_LOCK_MS) {
      fs.rmSync(lockFile, { force: true });
      process.exit(0);
    }
  } catch {
    process.exit(0);
  }

  const toolName = String(payload.tool_name || "");
  const toolInput = payload.tool_input || {};

  // 1. Guard file mutation tools
  if (
    toolName === "Edit" ||
    toolName === "Write" ||
    toolName === "MultiEdit" ||
    toolName === "NotebookEdit"
  ) {
    const target =
      toolInput.file_path || toolInput.notebook_path || toolInput.path || "";
    if (isInsideSwarmDir(target, projectRoot)) {
      process.exit(0);
    }
    block(
      `Cannot modify '${normalizePath(target || ".")}' while .swarm/.plan-lock is active. ` +
        `Finish the mandatory plan, present it to the user via AskUserQuestion, and remove .swarm/.plan-lock ONLY after explicit user approval.`
    );
  }

  // 2. Guard Agent spawning
  if (toolName === "Agent") {
    const rawType = String(toolInput.subagent_type || "").trim();
    // Strip plugin namespace prefix (e.g. "scout-swarm:swarm-architect" -> "swarm-architect")
    const baseType = rawType.includes(":")
      ? rawType.split(":").pop().toLowerCase()
      : rawType.toLowerCase();

    if (ALLOWED_PLANNING_AGENTS.has(baseType)) {
      process.exit(0);
    }
    block(
      `Cannot spawn '${rawType || "general-purpose"}' worker while .swarm/.plan-lock is active. ` +
        `Only read-only planning agents (swarm-scout, swarm-architect, Explore, Plan) are permitted before user plan approval.`
    );
  }

  process.exit(0);
}

main().catch(() => process.exit(0));
