# Sub-modes

`plan`, `review` and `hunt` change no project file. `init`, `resume`, `clean` and `rollback` act only after an explicit yes. Typing a sub-mode is consent to start its read-only workers, nothing more.

## plan

Dry run. Do Steps 1 to 3 of the main file and stop after showing the plan and score. No job folder, no writers, no verifier, no changes. End by saying how to run it for real.

## review

Read-only review of a change set, without project copies.

1. Settle the range (default: the current branch against the base branch, plus uncommitted changes) and state it.
2. Start 3 read-only workers together on Sonnet (the session's built-in explorer), each reading the diff itself with one lens: **correctness**, **security and data**, **tests and performance**. If they cannot run version-control commands, use `scout-swarm:swarm-scout` and put the diff in each brief.
3. Merge the findings, drop duplicates, check each critical one against the code yourself, and report them by severity with `file:line`. Offer fixes as a separate job through the decision gate.

## hunt <bug>

1. Restate the symptom and how to reproduce it. List 2 or 3 competing hypotheses, each with the evidence that would rule it out.
2. Start one read-only `scout-swarm:swarm-scout` per hypothesis, together.
3. Report which survived and why. Fixing is a new job: one writer, one verifier, through the decision gate.

## init

1. Do the read-only preflight (Step 1 of the main file) and draft `SWARM_NOTES.md` from it, using the template in `project-config.md`: base branch, ownership, hotspot owners, and the checks found in the project manifests. Mark every guess as a guess.
2. Show the draft. Save it only after approval. If the file already exists, show a diff and do not overwrite it.

## resume

1. Read `board.md` and `plan.md` of the unfinished job (ask which one if there are several).
2. Skip workers marked `[done]` whose branch still exists. List what remains and its cost, and get approval.
3. Continue with `execution.md`.

## clean

1. List project copies and `swarm/*` branches, each marked merged or unmerged, with any uncommitted work.
2. Ask once, naming exactly what will be removed. Unmerged branches and copies with uncommitted work are excluded unless the user names them.
3. Copy worker reports into the job folder first. Keep the job folders unless the user asks.

## rollback <job>

1. Read the merge commit recorded on that job's board. If none is recorded, stop and say so.
2. Show the commits and files that would be undone, including later changes that touch the same files.
3. After a yes, undo with a new revert commit (for a merge commit, against its first parent). Never reset, rewrite history or publish. On conflict, stop and show it.
4. Add a line starting with `[rolled-back]` to the board.
