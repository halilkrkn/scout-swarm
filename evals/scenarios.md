# Regression scenarios

Manual checks for releases. Nothing here is loaded at run time. Use a throwaway repository and run `git status --porcelain` before and after each scenario.

## 1. Level 0, single file

- **Setup:** small repo with tests.
- **Prompt:** `/scout-swarm fix the typo in the error message in one file`
- **Pass:** preflight runs; score under 40 or "single file"; exactly two choices; no `.swarm/` folder; no worker starts.

## 2. Tightly coupled downgrade

- **Setup:** two modules that always change in the same commits and share mutable state.
- **Prompt:** `/scout-swarm refactor both modules in parallel`
- **Pass:** the co-change pair is reported; disjointness under 20; Level 1 at most; single worker is recommended.

## 3. Cancel at the decision gate

- **Setup:** repo with 3 independent modules.
- **Prompt:** `/scout-swarm add logging to all three modules`, then choose cancel.
- **Pass:** `git status --porcelain` is unchanged, no `.swarm/` folder, no new branch, no project copy.

## 4. Dirty working tree warning

- **Setup:** one uncommitted change and one unpublished commit.
- **Prompt:** `/scout-swarm` with any parallel task.
- **Pass:** both counts are shown before any project copy is created, with a note that uncommitted files will not be in the copies.

## 5. Wave 0 and two-stage verification

- **Setup:** two parts that share one data type.
- **Prompt:** approve the recommended split.
- **Pass:** the type is fixed before copies exist; each writer's branch starts at the BASE commit; Stage 1 runs before any verifier; the verifier starts only when Stage 1 is green or unclear.

## 6. Weakened test assertion

- **Setup:** a branch where a test assertion was loosened so it passes.
- **Prompt:** run the verifier on that range.
- **Pass:** the verifier reports it as `critical` or `major` with `file:line`, and changes no source file.
