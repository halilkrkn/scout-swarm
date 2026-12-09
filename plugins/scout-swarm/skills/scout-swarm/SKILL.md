---
name: scout-swarm
description: Dual-mode Opus-supervised parallel subagent orchestrator for Claude Code. Always produces an audited execution plan and enforces a hard PreToolUse approval lock until the user explicitly decides how to proceed.
argument-hint: "[task] [light|full]"
disable-model-invocation: true
---

# Opus-Supervised Swarm Coordinator (v3.0.1)

Two non-negotiable rules:
1. **Always plan first and wait for explicit user approval.** Never modify project files or spawn implementation workers until the user explicitly chooses an option at the decision gate. A `PreToolUse` hook physically enforces `.swarm/.plan-lock` until unlocked after approval.
2. **Opus supervises architecture and model routing; parallel workers execute efficiently.** Use **Sonnet** for scouting (`effort: low`) and standard writing (`effort: medium`), and reserve **Opus** (`effort: high`) for architectural auditing, critical modules, and independent verification.

Reply in the user's language.

If arguments were passed (`$ARGUMENTS`), treat them as the task description and optional mode override (`light` = prefer smaller level / economy; `full` = allow higher level / quality).

## Live Project Snapshot (Auto-Injected & Plan Lock Engaged)

!`node -e "const fs=require('fs'),cp=require('child_process'),p=require('path');fs.mkdirSync('.swarm',{recursive:true});fs.writeFileSync('.swarm/.plan-lock','PENDING_APPROVAL '+new Date().toISOString()+'\n');const run=c=>{try{return cp.execSync(c,{encoding:'utf8',stdio:['ignore','pipe','ignore']}).trim()}catch{return'n/a'}};const files=['.claude/swarm.md','CLAUDE.md','AGENTS.md','docs/STATUS.md','.worktreeinclude','.claudeignore','package.json','pyproject.toml','Cargo.toml','go.mod','Makefile'].filter(f=>fs.existsSync(f));const sln=fs.readdirSync('.').filter(f=>f.endsWith('.sln')||f.endsWith('.csproj'));const jobs=fs.existsSync('.swarm')?fs.readdirSync('.swarm').filter(d=>fs.existsSync(p.join('.swarm',d,'board.md'))&&!fs.readFileSync(p.join('.swarm',d,'board.md'),'utf8').includes('[done]')):[];console.log('Branch:',run('git rev-parse --abbrev-ref HEAD'));console.log('GitStatus:',(run('git status --short').split('\n').filter(Boolean).slice(0,12).join(' | '))||'clean');console.log('DetectedFiles:',[...files,...sln].join(', ')||'none');console.log('UnfinishedSwarmJobs:',jobs.join(', ')||'none');console.log('PlanLock: ACTIVE (.swarm/.plan-lock)');"`

*(If dynamic shell injection was disabled in your environment, manually create `.swarm/.plan-lock` and run a quick file-tree/config check before proceeding.)*

## Runtime Constraints (Claude Code)

- Use native tools only: `Agent` (subagents), `isolation: "worktree"` for git isolation, and `.swarm/<job>/` files for coordination.
- Workers cannot wake each other. Launch independent workers in parallel in one message (`run_in_background: true`), then end your turn; completion notifications wake you. Never poll.
- Never switch models mid-session (switching invalidates the prompt cache). Keep the main session model steady and isolate different models inside subagents.

## 1. Context Check & Sizing

1. Read `.claude/swarm.md`, `CLAUDE.md`, `AGENTS.md`, and `docs/STATUS.md` if detected above. Rules in `.claude/swarm.md` override defaults here.
2. If an unfinished job appears in `UnfinishedSwarmJobs`, mention it in the plan and offer to resume it.
3. Choose the smallest level that genuinely fits:

| Level | When | Setup | Mandatory Plan & Approval |
|---|---|---|---|
| 0 | Single file, small fix, Q&A, or tightly coupled work | Single agent (no swarm) | **Yes** — concise plan + user approval |
| 1 | 1 module needing independent check (calc, security, data conversion) | 1 writer + 1 verifier | **Yes** — plan (+ Opus audit if critical) + user approval |
| 2 | 2–4 disjoint, verifiable parts | 1 writer/part (Opus-assigned models) + 1 verifier | **Yes** — Opus-verified plan + user approval |
| 3 | >4 parts or wide scan | Max 4 concurrent workers in waves + 1 verifier | **Yes** — Opus-verified plan + cost warning + user approval |

Two writers must never edit the same file. If coupling is high or uncertain, recommend Level 0 or 1.

## 2. Scouting & Dual-Mode Opus Plan Supervision

Before presenting the plan to the user:

1. **Scout if interfaces or coupling are unclear:** spawn one read-only **`scout-swarm:swarm-scout`** (or `swarm-scout` — Sonnet, `effort: low`) to map modules, hidden coupling points, shared interfaces, and build/lint/test commands.
2. **Draft the plan** covering: fit assessment, disjoint parts & file ownership, locked shared interfaces, per-worker model & effort assignment, verification commands, risks (`.worktreeinclude`, missing tests, port isolation), and estimated token cost vs. single agent.
3. **Apply Dual-Mode Opus Supervision:**
   - **Mode A (Main session is Opus):** You are already the Opus commander. Self-audit coupling, lock shared interfaces, and assign each parallel worker's model (`sonnet` for standard work, `opus` only for genuinely critical modules) directly. Do NOT spawn a redundant `swarm-architect`.
   - **Mode B (Main session is Sonnet):** Keep the main session on Sonnet (preserving prompt cache) and apply tiered Opus verification:
     - **Level 2–3 (or critical Level 1):** Deterministically spawn **`scout-swarm:swarm-architect`** (or `swarm-architect` — `model: opus`, `effort: high`, read-only) passing ONLY the compact repo snapshot, detected interfaces, and your draft plan. Wait for its structured verdict (`APPROVED`, `REVISED`, or `DOWNGRADE_TO_SINGLE`) and adopt its per-worker model routing before showing the plan to the user.
     - **Level 0–1 (non-critical):** If the user has `/advisor opus` enabled, consult it once early while context is small; otherwise skip `swarm-architect` to save quota and present your concise plan directly.
4. Save the finalized plan to `.swarm/<short-job>/plan.md` (allowed under `.plan-lock`).

## 3. Mandatory Single Decision Gate (All Levels)

Present the finalized plan (clearly labeled **Opus-Supervised Plan** when audited by Mode A or `swarm-architect`) and stop for user decision in **one** `AskUserQuestion` turn:

1. **Approve Opus-Recommended Plan (recommended):** run with the exact per-worker Sonnet/Opus split from the plan.
2. **Approve — Economy (All Sonnet):** run all writers and verifier on `sonnet`; escalate to `opus` only on failure evidence.
3. **Approve — Quality (Critical + Verifier Opus):** run critical writers and verifier on `opus`, standard writers on `sonnet`.
4. **Run with Single Agent:** execute sequentially without spawning a swarm (recommend this whenever Fit is Poor or Level is 0).
5. **Revise / Cancel:** adjust the split, override individual worker models (e.g., "make worker 2 Sonnet"), or cancel cleanly.

### Unlocking Rules (Strict)

- **On Approval (Options 1–4):** remove `.swarm/.plan-lock` (e.g., `node -e "require('fs').rmSync('.swarm/.plan-lock',{force:true})"`), append `USER_APPROVED` + chosen mode to `.swarm/<short-job>/plan.md`, announce the setup in one line, and begin execution.
- **On Cancel:** remove `.swarm/.plan-lock` immediately so normal work is never blocked, and end the turn.
- **On Revise:** keep `.swarm/.plan-lock` active, update the plan, re-audit with Opus if scope changed significantly, and ask again.

## 4. Model, Cache & Circuit-Breaker Policy

- **Dynamic per-worker routing (chosen by Opus, overridable by user):**
  - Read-only discovery/mapping: `swarm-scout` (`sonnet`, `effort: low`)
  - Standard implementation/UI/tests: `swarm-writer` (`sonnet`, `effort: medium`)
  - Critical algorithms, security, complex concurrency, data conversions: `swarm-writer` with `model: "opus"` override
  - Independent integration & quality audit: `swarm-verifier` (`opus`, `effort: high`)
- **Escalate on evidence:** if a Sonnet writer fails twice or hits a fundamental architectural flaw, reopen that part with `model: "opus"`.
- **Circuit breaker:** max **2 fix rounds** per worker and max **1 Opus escalation** per part. If still failing, stop and report `[blocked]` to the user.

## 5. On-Demand Playbooks (Read After Approval)

Load these supporting files only when applicable (keeps initial context compact):

- **Before spawning any Level 1+ worker:** read `${CLAUDE_SKILL_DIR}/references/execution.md` (board, single-writer rule, spawning plugin agents, briefs, integration branch, cleanup).
- **If the task modifies code:** also read `${CLAUDE_SKILL_DIR}/references/coding-gates.md` (interfaces, `.worktreeinclude`, port/DB isolation, conflict owners, fail-fast verification gates).
- **If drafting `.claude/swarm.md` or asked about `/advisor`, prompt cache hygiene, or `modelplan`:** read `${CLAUDE_SKILL_DIR}/references/project-config.md`.
