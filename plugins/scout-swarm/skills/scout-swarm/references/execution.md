# Execution playbook (Level 1 and higher)

Read this only after the user approves the plan at the decision gate.

## 1. Board and workspace

Use the job folder created during planning, named `.swarm/<short-job>/`:

- `plan.md`: the supervised plan and the recorded approval.
- `board.md`: goal, approved ownership table (worker, owned paths, forbidden paths, model), locked shared interfaces, checks, decisions, status log.
- `reports/<worker>.md`: one detailed report per worker.

Rules:

- **Single-writer rule:** only the coordinator edits `board.md`. Workers never write to it; each worker writes only its own report file with the normal file tools. This prevents write races.
- **Absolute paths:** put absolute paths for the board, the plan and the worker's report file in every brief, because an isolated project copy runs from a different folder.
- **Keep working files out of version control:** the job folder and any isolated project copies must not be committed. If the project's ignore list lacks them, offer to add them and wait for approval.

## 2. Ready-made setups by job type

- **Feature development:** one writer per disjoint module, merge into an integration branch, then one verifier.
- **Bug hunt:** 2 or 3 read-only scouts test competing hypotheses in parallel, one writer fixes the root cause, one verifier checks.
- **Scan or research:** one read-only scout per source or question; the coordinator writes the synthesis.
- **Review:** read-only workers examine the same change from separate angles (correctness, security, performance).
- **Bulk change:** disjoint file groups, one writer per group, integration merge, verifier.
- **Comparative experiments (benchmarks, thesis runs):** one worker per experiment with identical input, metric and report layout; the coordinator compares.

## 3. Starting workers

Start independent workers together in one message, in the background. Give short meaningful names such as `parser`, `calc`, `ui`, `verifier`, never `agent-1`.

Roles shipped with this plugin (use the plugin prefix `scout-swarm:` in front of the name):

- **swarm-architect:** plan reviewer, Opus, read-only, used only in the planning phase.
- **swarm-scout:** reader and mapper, Sonnet, read-only. If the plugin roles are unavailable, use the session's built-in read-only explorer on Sonnet.
- **swarm-writer:** implementation worker, Sonnet by default. Request an isolated project copy for every writer in a version-controlled project. For parts the plan marks critical, or on escalation, choose Opus when starting it. If plugin roles are unavailable, use the general-purpose worker with an explicit model.
- **swarm-verifier:** independent checker, Opus by default (Sonnet in economy mode or for non-critical work). It never edits source files. If plugin roles are unavailable, use a general-purpose worker told not to edit anything.

If isolated project copies are unavailable or refused, do not improvise silently. Tell the user and ask. With approval, create one extra working copy per writer with the version-control tool and tell each writer to stay strictly inside its own copy. In a folder without version control, skip copies and enforce strictly disjoint file ownership.

## 4. Brief template and report contract

Workers do not see this conversation. Keep each brief short but complete:

- **Scope:** the exact files and folders it owns and the paths it must not touch.
- **Context:** locked interfaces from the plan, relevant project conventions, how to set up the environment if the user already prepared it, and the checks to run.
- **Paths:** absolute path of the board (read only) and of the worker's own report file. Never paste another worker's report; give its path.
- **Done criteria:** the exact checks that must pass.
- **Stuck rule:** do not guess; write the blocker in your report and return `STATUS: [blocked]`.

Every worker's final reply starts with this header:

```text
STATUS: [done] | [blocked]
BRANCH: <branch name or n/a>
FILES_CHANGED: <comma-separated paths or none>
COMMANDS_RUN: <check -> pass/fail>
SUMMARY: <at most 3 lines; key result or exact blocker>
```

## 5. Coordination loop and two-stage verification

As completion notices arrive:

1. Read the summary header (open the report only if needed) and update the board. Record returned copy paths and branch names.
2. **Handle failures with the circuit breaker:** at most 2 fix rounds per worker and 1 Opus escalation per part. Prefer continuing the same worker so it keeps its context; otherwise start a new one that points at the earlier report and the exact failure. If the breaker trips, stop and show the blocker to the user.
3. **Integrate before final verification (Level 2 and 3 code jobs):** when all writers pass their own checks, create a temporary integration branch from the base branch, named `swarm/<job>/integration`. Merge writer branches in dependency order, core and interfaces first. Give non-trivial conflicts to a dedicated merge writer.
4. **Verify the integrated state:** run the verifier against the integration branch (or the writer's branch at Level 1) and point it at the writer reports. The verifier never fixes source. Send critical and major findings back to the owning writer, merge again and re-verify. For a trivial one-line fix the coordinator may run the checks directly instead of starting another verifier.
5. **Finish and clean up:** when everything is green, merge the integration branch into the base branch. Never publish changes to a remote unless the user asks. Remove temporary project copies and delete merged `swarm/<job>/*` branches. Keep the job folder for traceability unless the user asks to remove it.

## 6. User feedback and wrap-up

- **During:** one line per finished worker (name, model, pass or fail, reason for any escalation).
- **Wrap-up:** deliverables, merged branches, checks passed, remaining minor findings, worker count, the exact Sonnet and Opus breakdown, and a reminder that the user can check quota with the usage view.
- Update the project's status file if it keeps one.
- If a reusable rule or split emerged, offer to add it to `SWARM_NOTES.md` and ask first.
