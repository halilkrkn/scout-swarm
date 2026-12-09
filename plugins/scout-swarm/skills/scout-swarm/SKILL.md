---
name: scout-swarm
description: Dual-mode Opus-supervised parallel subagent orchestrator for Claude Code. Invoke ONLY when the user explicitly runs /scout-swarm or asks for a swarm or parallel team. Always produces an audited plan and waits for explicit user approval before modifying files or spawning writers.
---

# Opus-Supervised Swarm Coordinator (v3.0.2)

Two non-negotiable rules:
1. **Always plan first and wait for explicit user approval.** Never modify project files (except creating `.swarm/<short-job>/plan.md`) and never spawn implementation or verifier subagents until the user explicitly chooses an option at the decision gate.
2. **Opus supervises architecture and model routing; parallel workers execute efficiently.** Use **Sonnet** for scouting and standard implementation, and reserve **Opus** for architectural auditing, critical modules, and independent verification.

Do not auto-trigger this skill on ordinary coding requests. Run only when explicitly invoked via `/scout-swarm` or when the user explicitly asks to coordinate parallel subagents. Reply in the user's language.

## Runtime Constraints (Claude Code)

- Use native tools only: `Agent` (subagents), `isolation: "worktree"` for git isolation, and `.swarm/<job>/` files for coordination.
- Workers cannot wake each other. Launch independent workers in parallel in one message (`run_in_background: true`), then end your turn; completion notifications wake you. Never poll.
- Never switch the main session model mid-session (switching invalidates the prompt cache). Keep the main session model steady and assign different models inside subagents.

## 1. Context Check & Sizing

1. Inspect the repository root using read-only tools (`Glob` / `Read`):
   - Check for `.claude/swarm.md`, `CLAUDE.md`, `AGENTS.md`, `docs/STATUS.md`, `.worktreeinclude`, `.claudeignore`, and build/test manifests (`package.json`, `pyproject.toml`, `*.sln`, `*.csproj`, `Cargo.toml`, `go.mod`, `Makefile`).
   - Rules in `.claude/swarm.md` override defaults here.
2. Check `.swarm/` for any unfinished job (`board.md` without `[done]`). If found, mention it in the plan and offer to resume it first.
3. Choose the smallest level that genuinely fits (if the user passed `light`, prefer smaller level/economy; if `full`, allow higher level/quality):

| Level | When | Setup | Mandatory Plan & Approval |
|---|---|---|---|
| 0 | Single file, small fix, Q&A, or tightly coupled work | Single agent (no swarm) | **Yes** — concise plan + user approval |
| 1 | 1 module needing independent check (calc, security, data conversion) | 1 writer + 1 verifier | **Yes** — plan (+ Opus audit if critical) + user approval |
| 2 | 2–4 disjoint, verifiable parts | 1 writer/part (Opus-assigned models) + 1 verifier | **Yes** — Opus-verified plan + user approval |
| 3 | >4 parts or wide scan | Max 4 concurrent workers in waves + 1 verifier | **Yes** — Opus-verified plan + cost warning + user approval |

Two writers must never edit the same file. If coupling is high or uncertain, recommend Level 0 or 1.

## 2. Scouting & Dual-Mode Opus Plan Supervision

Before presenting the plan to the user:

1. **Scout if interfaces or coupling are unclear:** spawn one read-only **`scout-swarm:swarm-scout`** (or `swarm-scout` — Sonnet) to map modules, hidden coupling points, shared interfaces, and build/lint/test commands.
2. **Draft the plan** covering: fit assessment, disjoint parts & file ownership, locked shared interfaces, per-worker model assignment, verification commands, risks (`.worktreeinclude`, missing tests, port isolation), and estimated token cost vs. single agent.
3. **Apply Dual-Mode Opus Supervision:**
   - **Mode A (Main session is Opus):** You are already the Opus commander. Self-audit coupling, lock shared interfaces, and assign each parallel worker's model (`sonnet` for standard work, `opus` only for genuinely critical modules) directly. Do NOT spawn a redundant `swarm-architect`.
   - **Mode B (Main session is Sonnet):** Keep the main session on Sonnet (preserving prompt cache) and apply tiered Opus verification:
     - **Level 2–3 (or critical Level 1):** Deterministically spawn **`scout-swarm:swarm-architect`** (or `swarm-architect` — `model: opus`, read-only) passing ONLY the compact repo snapshot, detected interfaces, and your draft plan. Wait for its structured verdict (`APPROVED`, `REVISED`, or `DOWNGRADE_TO_SINGLE`) and adopt its per-worker model routing before showing the plan to the user.
     - **Level 0–1 (non-critical):** If the user has `/advisor opus` enabled, consult it once early while context is small; otherwise skip `swarm-architect` to save quota and present your concise plan directly.
4. Save the finalized plan to `.swarm/<short-job>/plan.md` before asking for approval.

## 3. Mandatory Single Decision Gate (All Levels)

Present the finalized plan (clearly labeled **Opus-Supervised Plan** when audited by Mode A or `swarm-architect`) and stop for user decision in **one** `AskUserQuestion` turn:

1. **Approve Opus-Recommended Plan (recommended):** run with the exact per-worker Sonnet/Opus split from the plan.
2. **Approve — Economy (All Sonnet):** run all writers and verifier on `sonnet`; escalate to `opus` only on failure evidence.
3. **Approve — Quality (Critical + Verifier Opus):** run critical writers and verifier on `opus`, standard writers on `sonnet`.
4. **Run with Single Agent:** execute sequentially without spawning a swarm (recommend this whenever Fit is Poor or Level is 0).
5. **Revise / Cancel:** adjust the split, override individual worker models (e.g., "make worker 2 Sonnet"), or cancel cleanly.

### Approval Gate Rules (Strict)

- **On Approval (Options 1–4):** append `USER_APPROVED` + chosen mode to `.swarm/<short-job>/plan.md`, announce the setup in one line, and begin execution.
- **On Cancel:** record `USER_CANCELLED` in `.swarm/<short-job>/plan.md` (or remove the empty draft) and end the turn without touching project files.
- **On Revise:** update `.swarm/<short-job>/plan.md`, re-audit with Opus if scope changed significantly, and ask again via `AskUserQuestion`.

## 4. Model, Cache & Circuit-Breaker Policy

- **Dynamic per-worker routing (chosen by Opus, overridable by user):**
  - Read-only discovery/mapping: `swarm-scout` (`sonnet`)
  - Standard implementation/UI/tests: `swarm-writer` (`sonnet`)
  - Critical algorithms, security, complex concurrency, data conversions: `swarm-writer` with `model: "opus"` override
  - Independent integration & quality audit: `swarm-verifier` (`opus`)
- **Escalate on evidence:** if a Sonnet writer fails twice or hits a fundamental architectural flaw, reopen that part with `model: "opus"`.
- **Circuit breaker:** max **2 fix rounds** per worker and max **1 Opus escalation** per part. If still failing, stop and report `[blocked]` to the user.

## 5. On-Demand Playbooks (Read After Approval)

Load these supporting files only when applicable (keeps initial context compact):

- **Before spawning any Level 1+ worker:** read `${CLAUDE_SKILL_DIR}/references/execution.md` (board, single-writer rule, spawning plugin agents, briefs, integration branch, cleanup).
- **If the task modifies code:** also read `${CLAUDE_SKILL_DIR}/references/coding-gates.md` (interfaces, `.worktreeinclude`, port/DB isolation, conflict owners, fail-fast verification gates).
- **If drafting `.claude/swarm.md` or asked about `/advisor`, prompt cache hygiene, or `modelplan`:** read `${CLAUDE_SKILL_DIR}/references/project-config.md`.
