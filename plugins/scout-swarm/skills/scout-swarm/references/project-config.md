# Project notes and model tuning

## 1. Choosing between the two modes

- **Mode A, Opus main session (most design control):** the user starts the session on Opus. Opus plans directly, assigns Sonnet or Opus to each worker, and keeps its own cached context warm while heavy implementation runs on Sonnet workers.
- **Mode B, Sonnet main session (best price for performance):** the user starts the session on Sonnet. For Level 2 and 3, or a critical Level 1, the read-only `swarm-architect` worker (Opus) reviews the plan from compact inputs, which is cheaper and more predictable than an advisor reading a long conversation.

## 2. How an advisor feature fits in

An advisor is model-driven and cannot be forced by a skill, and it re-reads the whole conversation.

- Best used early in Mode B, at Level 0 or 1, while the conversation is still small, or optionally once before the final merge at Level 3.
- Do not rely on it alone as the gate at Level 2 and 3; the `swarm-architect` worker gives a deterministic Opus review.
- Do not ask the user to switch the main model during a swarm; it discards cached context.

## 3. Cache and copy hygiene

- Avoid actions that break the cache during a running swarm: changing the main model, editing project guidance files, or toggling connected tools.
- Cached context expires after a few minutes, so review and approve plans promptly.
- A project may keep an ignore list for build output and large data so workers do not scan them, and a list of local-only files to copy into isolated project copies. Suggest this in the plan when tests need such files.
- If the user starts from local commits that are not published, mention that isolated copies may need to start from the current commit; ask the user to confirm the base before starting.

## 4. Per-project notes (`SWARM_NOTES.md`)

A project may keep a plain notes file named `SWARM_NOTES.md` in its root. The user writes it; this plugin only reads it and creates it only if the user asks. If a large project has none, offer to have `swarm-scout` draft one from the project structure, show the draft, and save it only after approval.

Suggested contents:

```markdown
# Swarm notes

## Base branch
- main

## Roles and ownership
- api: src/api/** ; must not touch: src/ui/**
- ui: src/ui/** ; must not touch: src/api/**
- calc: src/calc/** ; critical module
- shared files (manifests, lock files, route registration): merge writer only

## Models
- calc: opus
- verifier: opus
- others: sonnet

## Rules
- Read parameters and tolerances from configuration, never hard-code them.
- Never weaken tests to make them pass.
- The verifier writes scratch files only inside the system temporary folder.
- Tests that run in parallel use ephemeral ports and separate temporary storage.

## Checks
- the project's build command
- the project's lint command
- the project's test command
```

## 5. Optional third-party planner

If the user already has a model-planning skill named `modelplan`, run it just before the decision gate and show a 3 to 4 line "modelplan suggestion" block, for information only. Do not obtain or run it yourself, and do not read subscription or quota files directly.
