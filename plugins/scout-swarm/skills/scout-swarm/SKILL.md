---
name: scout-swarm
description: "Cost-aware parallel work coordinator. Use only when the user explicitly runs /scout-swarm or asks for a swarm or a parallel team. Checks the project, scores parallel fit, shows a plan and waits for an explicit choice before changing any file. Sub-modes are plan, review, hunt, init, resume, clean and rollback."
argument-hint: "[plan|review|hunt|init|resume|clean|rollback] [task]"
---

# Scout-swarm coordinator (v3.1.3)

Never run on ordinary coding requests. Reply in the user's language.

## Non-negotiables

1. **No change before approval.** Until the user picks an option, do not create or edit any file (the job folder included) and do not start writers or verifiers.
2. **Cheap workers do the bulk, the strongest model checks the risky parts.**
3. **Never publish to a remote** unless the user asks.

## Sub-modes

If the request starts with `plan`, `review`, `hunt`, `init`, `resume`, `clean` or `rollback`, read `references/modes.md` and follow that section. Otherwise continue below.

## Step 1: Preflight

A quick recon with your own read-only tools. Change nothing and gather:

- Version control: branch, uncommitted files (count and a few paths), unpublished commits. Without version control, make no copies and keep ownership strict.
- Whether `SWARM_NOTES.md` exists, and job folders under `.swarm/` whose board has no line starting with `[done]`, `[cancelled]` or `[rolled-back]`.
- Project manifests and the top-level layout (skip build output and vendored folders): ecosystems and their checks.
- File names changed in the last 60 non-merge commits, ignoring commits that touch 40 or more files: up to 5 hotspot files, and module pairs (folders up to two levels) that changed together at least 3 times and in at least 40% of their commits.

Keep the report under 25 lines and do not open files just to fill it.

Then read only what the report points to, including project guidance and `SWARM_NOTES.md` (its rules override these).

- Uncommitted files or unpublished commits: warn **before** any isolated project copy. Copies never contain uncommitted files; say how you will handle them.
- Unfinished job: offer `resume` first.
- Start one `scout-swarm:swarm-scout` only if interfaces or coupling are still unclear.

## Step 2: Parallel Fit Score (0 to 100)

| Part | Points | High score means |
|---|---|---|
| Disjointness | 0 to 40 | separate files, stable interfaces, no shared hotspot or co-change pair |
| Verifiability | 0 to 30 | each part has an automatic or clearly checkable done criterion |
| Scope value | 0 to 30 | enough independent work to repay the overhead |

| Level | When | Setup |
|---|---|---|
| 0 | score under 40, or a single file | one agent, no swarm |
| 1 | one part that deserves an independent check (calculation, security, data conversion) | 1 writer + 1 verifier |
| 2 | 2 to 4 disjoint parts | 1 writer per part + 1 verifier |
| 3 | more than 4 parts or a wide scan | waves of at most 4 workers + 1 verifier |

Disjointness under 20 caps the job at Level 1. Two writers never edit the same file.

## Step 3: Plan and decision gate

**Level 0 Fast-Path:** give the score and a short plan, create no `.swarm/` folder, and offer two choices: do it now with one agent (recommended), or cancel or change the request.

**Level 1 to 3:** show in chat: score breakdown, parts and file ownership, interfaces to freeze, model per worker, checks, risks, and relative cost. Cost uses a fixed rough scale, a planning estimate and not a price: one Sonnet worker = 1x, one Opus worker or verifier = about 2 to 3x (thinking included).

If the main session runs on Sonnet and the job is Level 2 or 3, or a critical Level 1, first send the preflight report and draft plan to `scout-swarm:swarm-architect` and adopt its verdict (label the result **Supervised Plan**). On Opus, review it yourself.

Offer five choices, each with its estimated cost, and mark the one that fits this job as recommended:

1. **Recommended split:** Sonnet writers, Opus for critical parts and verification.
2. **Economy:** all Sonnet; Opus only after failure evidence.
3. **Quality:** Opus for critical writers and the verifier.
4. **Single worker:** no swarm.
5. **Revise or cancel.**

A question tool that takes four choices gets 1 to 4; a typed reply covers 5. **Cancelled means zero changes.**

## Step 4: Execute (only after approval)

- Read `references/execution.md` for the board, briefs, integration and limits.
- Code changes: also read `references/coding-gates.md`.
- Model or project-note questions: `references/project-config.md`.

Worker names carry the plugin prefix: `scout-swarm:swarm-writer` (Sonnet; choose Opus at start for critical parts) and `scout-swarm:swarm-verifier` (Opus; Sonnet in Economy). Keep the main session model unchanged during a run. Start independent workers together in the background, then end the turn; do not poll.
