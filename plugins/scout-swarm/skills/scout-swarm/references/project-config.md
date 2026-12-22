# Models, hygiene and project notes

## 1. Two ways to run

- **Mode A, Opus main session:** the coordinator plans and reviews itself; no architect is needed. Most design control, higher cost per turn.
- **Mode B, Sonnet main session (best price for performance):** `swarm-architect` gives one focused Opus review from compact inputs.

A `scout: haiku` line in `SWARM_NOTES.md` makes mapping cheaper. Never use Haiku for design review, critical code or verification.

## 2. Cache and copy hygiene

- During a run do not change the main model, edit project guidance files or toggle connected tools; each can throw away cached context.
- Cached context expires quickly, so approve plans promptly.
- Briefs give exact paths so workers do not scan build output or large data.
- Uncommitted files never reach project copies. Ask the user to commit, stash or keep that area with one agent.
- Local-only files needed by tests must be named in the plan and provided by the user.

## 3. Per-project notes (`SWARM_NOTES.md`)

A plain file in the project root. The user owns it; scout-swarm reads it and writes it only after approval (`init` or the learning loop). Its rules override the plugin defaults.

Template: give the file the title `Swarm notes` and these sections as second-level headings, each holding list items.

- **Base branch**
  - `main`
- **Roles and ownership**
  - `api: src/api/** ; must not touch: src/ui/**`
  - `calc: src/calc/** ; critical module`
  - `shared files (manifests, lock files, route registration): one merge writer`
- **Models**
  - `scout: sonnet`
  - `calc: opus`
  - `verifier: opus`
  - `others: sonnet`
- **Rules**
  - Never weaken tests to make them pass.
- **Checks**
  - quiet build command
  - quiet lint command
  - quiet test command
