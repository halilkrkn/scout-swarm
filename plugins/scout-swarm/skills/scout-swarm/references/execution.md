# Execution playbook (Level 1 and higher, after approval)

## 1. Board and job folder

Create `.swarm/<short-job>/`:

- `plan.md`: the approved plan, chosen option and approval.
- `board.md`: goal, base commit, worker table, frozen interfaces, decisions, and a final status line.
- `reports/<worker>.md`: collected worker reports.

**Only the coordinator edits `board.md`** (single writer, no races):

| worker | owns | model | branch | status | fix rounds |
|---|---|---|---|---|---|
| api | `src/api/**` | sonnet | `swarm/job/api` | running | 0 |

Finish the board with a line that starts with `[done]` (or `[cancelled]`); resume detection depends on it. Keep `.swarm/` out of commits, and offer to add it to the ignore list.

## 2. Micro-Brief (about 25 lines; workers see nothing else)

Write each field as a plain line that starts with its name:

- `JOB:` job name; `WORKER:` worker name; `MODEL:` `sonnet` or `opus`
- `GOAL:` one sentence
- `BASE:` commit; `BRANCH:` `swarm/<job>/<worker>`
- `FIRST STEP:` create your branch at BASE inside your own copy
- `OWNS:` exact files or folders
- `DO NOT TOUCH:` paths, shared hotspots and their owner
- `LOCKED INTERFACES:` signatures, types, formats or their file paths
- `CONTEXT:` 2 to 5 facts that are hard to discover
- `SETUP:` what the user already prepared, or `none`
- `CHECKS:` quiet commands, in order
- `DONE WHEN:` observable criteria
- `REPORT:` path inside your copy, under `.swarm/<job>/reports/`
- `PLAN:` absolute path of `plan.md`, read only
- `IF BLOCKED:` do not guess; reply `STATUS: [blocked]`
- `IF A SHARED FILE MUST CHANGE:` stop; reply `NEEDED_SHARED_CHANGE: <file> -> <minimal change>`
- `REPLY:` 5-line header, then at most 60 lines in total

`FIRST STEP` matters: by default an isolated copy starts from the remote's default branch, not from your local commit. Point at reports by path; never paste them.

## 3. Starting workers

Start independent workers together, in the background, with short names (`parser`, `calc`, `ui`). Request an isolated copy for every writer in a version-controlled project. If copies are unavailable, tell the user and agree on another way; in a folder without version control, enforce strictly disjoint ownership instead. Read-only scouts need no copy.

## 4. Coordination

- Read the reply header first; open a report only when the header is not enough. Record branch and copy path on the board, then send one line to the user.
- **NEEDED_SHARED_CHANGE:** the coordinator decides. Apply it once through the shared file's single owner (or yourself if tiny and frozen interfaces allow), update the base commit, and tell the affected workers. If it changes scope or a public interface, ask the user.
- **Circuit breaker:** at most 2 fix rounds per worker, then 1 Opus escalation per part. If that fails, stop that part and report `[blocked]` with the evidence.
- **Level 3:** after each wave, report results and usage so far, restate the cost of the next wave and wait for approval.

## 5. Integrate and finish

1. Use `swarm/<job>/integration` (create it from the base commit unless Wave 0 already did) in a separate copy, so the user's checkout stays untouched. Merge worker branches in dependency order, core first.
2. Verify the integrated state (two stages in `coding-gates.md`; for non-code work, check the output list). Critical and major findings go back to the owning writer.
3. When green, merge into the user's branch with a merge commit and record it on the board (rollback needs it). If the user's checkout has uncommitted changes in the same files, stop and ask.
4. Copy reports into `reports/`, remove the job's project copies, delete merged `swarm/<job>/*` branches, and close the board.

Wrap-up: what was delivered, checks passed, open minor findings, worker count and models used, escalations.

## 6. Post-Swarm Learning Loop

List only what this run actually showed: real merge conflicts and hotspot owners, commands that worked, parts that needed escalation. Propose them as additions to `SWARM_NOTES.md` and write them after one approval. Propose nothing if nothing new was learned.
