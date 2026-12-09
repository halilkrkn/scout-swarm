# Execution Playbook (Level 1+)

Read this file only after the user approves the plan and `.swarm/.plan-lock` is removed.

## 1. Board & Workspace (`.swarm/<short-job>/`)

Use the job folder created during planning (`.swarm/<short-job>/`):
- `plan.md`: Opus-supervised plan + recorded user approval decision.
- `board.md`: goal, approved ownership table (`worker | owned | forbidden | model | effort`), locked shared interfaces, verification commands, decisions, and status log.
- `reports/<worker>.md`: per-worker detailed report.

Rules:
- **Single-writer rule:** ONLY the coordinator edits `board.md`. Workers NEVER write or append to `board.md` (prevents parallel write races and cross-platform shell encoding corruption). Workers write exclusively to their own `reports/<worker>.md` using native file tools.
- **Absolute paths:** always put absolute paths for `board.md`, `plan.md`, and `reports/<worker>.md` in worker briefs, because git worktrees run in a different working directory.
- **Git hygiene:** never commit `.swarm/` or `.claude/worktrees/`. If either is missing from `.gitignore`, offer to add it (with user approval).

## 2. Ready-Made Setups by Job Type

- **Feature development:** 1 writer per disjoint module -> merge to integration branch -> 1 verifier.
- **Bug hunt:** 2–3 read-only `swarm-scout` workers test competing hypotheses in parallel -> 1 writer fixes root cause -> 1 verifier checks.
- **Scan / research:** 1 read-only `swarm-scout` per source/question -> coordinator synthesizes.
- **Review:** read-only `swarm-scout` (or `swarm-architect` for critical review) audits the same diff from separate angles (correctness, security, performance).
- **Bulk change:** disjoint file groups, 1 writer per group -> integration merge -> verifier.
- **Comparative experiments (benchmarks, ML/thesis runs):** 1 worker per experiment, identical input/metric/report schema -> coordinator compares.

## 3. Spawning Parallel Workers (Plugin Agent Names)

Launch independent workers in parallel in a **single message** with `run_in_background: true`. Use meaningful short names (`parser`, `calc`, `ui`, `verifier`), never `agent-1`.

When installed as a plugin, agent names are namespaced under `scout-swarm:` (if copied manually into `.claude/agents/`, omit the prefix):

- **Plan Auditor (planning phase only, Mode B):** `scout-swarm:swarm-architect` (`opus`, `effort: high`, read-only, `omitClaudeMd: true`).
- **Scouts / Readers:** `scout-swarm:swarm-scout` (`sonnet`, `effort: low`, read-only, `omitClaudeMd: true`). Fallback: `Explore` with `model: "sonnet"`.
- **Writers:** `scout-swarm:swarm-writer` (`sonnet`, `effort: medium`, `isolation: "worktree"`, `omitClaudeMd: true`).
  - For parts Opus designated as critical (or on escalation), pass explicit `model: "opus"` when invoking the Agent tool.
  - Fallback if plugin agents unavailable: `general-purpose` with `isolation: "worktree"` and explicit `model`.
  - If worktree isolation is unavailable or denied, do not improvise silently—ask the user. With approval, create manual worktrees (`git worktree add -b swarm/<job>/<worker> ../<repo>-wt-<worker>`) and instruct each writer to work strictly inside that path.
  - In non-git directories, skip worktrees and enforce strict disjoint file ownership.
- **Verifiers:** `scout-swarm:swarm-verifier` (`opus`, `effort: high`, `omitClaudeMd: true`, no source edits). Pass `model: "sonnet"` in Economy mode or for non-critical tasks. Fallback: `general-purpose` with strict no-edit instructions.

## 4. Brief Template & Report Contract

Workers do not see this conversation (and plugin agents use `omitClaudeMd: true` to save tokens). Include everything each worker needs concisely:
- **Scope:** exact files/folders owned, and explicitly forbidden paths.
- **Context:** locked shared interfaces from `plan.md`, key project conventions from `CLAUDE.md` relevant to this part, setup command (if dependencies must be installed once), and verification commands.
- **Paths:** absolute path to `board.md` (read-only reference) and absolute path to `reports/<worker>.md` (write target). Never paste another worker's full report into a brief—pass its file path.
- **Done criteria:** exact tests/checks that must pass before finishing.
- **Stuck rule:** do not guess; document the blocker in `reports/<worker>.md` and return `STATUS: [blocked]`.

Require every worker's final response to start with this strict header:

```text
STATUS: [done] | [blocked]
BRANCH: <branch-name or n/a>
FILES_CHANGED: <comma-separated paths or none>
COMMANDS_RUN: <command -> pass/fail>
SUMMARY: <max 3 lines; key result or exact blocker>
```

## 5. Coordination Loop & Two-Stage Verification

As background notifications arrive:
1. Read the worker's summary header (open `reports/<worker>.md` only if needed) and update `board.md`. Record returned worktree paths and branch names.
2. **Handle failures with circuit breaker:** max 2 fix rounds per worker, max 1 Opus escalation per part.
   - Prefer `SendMessage` (if available) to continue with the same worker's context; otherwise spawn a new worker pointing to the prior report path and exact failure cause.
   - If the circuit breaker trips, stop the loop and present the blocker to the user.
3. **Integrate before final verification (Level 2–3 code jobs):**
   - Once all writers finish and pass their local checks, create a temporary integration branch from `base_branch`: `swarm/<job>/integration`.
   - Merge writer branches in dependency order (interfaces/core first, then dependent modules). Delegate non-trivial merge conflicts to a dedicated `merger` writer.
4. **Run verifier on the integrated state:**
   - Launch `scout-swarm:swarm-verifier` against `swarm/<job>/integration` (or the writer's branch at Level 1), pointing to writer report paths.
   - Verifier never fixes source code. Route `critical` and `major` findings back to the owning writer(s), re-merge into `swarm/<job>/integration`, and re-verify (for trivial 1-line fixes, coordinator may run the test suite directly instead of opening a second verifier).
5. **Finalize & Cleanup:**
   - Once green, merge `swarm/<job>/integration` into `base_branch` (never `git push` unless asked).
   - Clean up temporary worktrees (`git worktree remove`) and delete merged `swarm/<job>/*` branches.
   - Ensure `.swarm/.plan-lock` does not exist. Keep `.swarm/<job>/` for traceability unless the user asks to delete it.

## 6. User Feedback & Wrap-Up

- **During:** 1-line progress note per finished worker (name, model, pass/fail, any escalation reason).
- **Wrap-up:** concise summary covering deliverables, merged branches, checks passed, remaining minor findings, worker count, exact Sonnet/Opus breakdown, and a reminder that quota can be checked via `/usage`.
- Update `docs/STATUS.md` if the project maintains one.
- If a reusable project rule or split emerged, offer to add it to `.claude/swarm.md` (ask first).
