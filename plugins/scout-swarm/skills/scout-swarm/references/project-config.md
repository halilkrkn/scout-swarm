# Project Config, Dual-Mode Opus Tuning & Cache Hygiene

## 1. Choosing Between Mode A and Mode B

- **Mode A (Opus Main Session — highest architectural control):** start Claude Code on Opus. Opus plans directly, assigns Sonnet/Opus to parallel workers, and keeps its own prompt cache warm while heavy implementation runs on parallel Sonnet worktrees.
- **Mode B (Sonnet Main Session — best price/performance):** start Claude Code on Sonnet. For Level 2–3 (or critical Level 1), `scout-swarm:swarm-architect` (Opus, read-only) deterministically audits the plan using only compact inputs (cheaper and more predictable than `/advisor` on long histories).

## 2. How `/advisor opus` Fits In

`/advisor` is server-side, model-driven (cannot be forced by a skill), and re-reads full conversation history without prompt cache reuse.
- Best used **early** in Mode B (Level 0–1) while conversation history is tiny, or optionally before final merge at Level 3.
- Do NOT rely on `/advisor` alone as a mandatory gate at Level 2–3; `swarm-architect` guarantees deterministic Opus review.
- Do NOT use `/model opusplan`: switching the main session model mid-session invalidates the prompt cache.

## 3. Prompt Cache & Worktree Hygiene

- **Avoid mid-session cache breakers:** do not switch `/model`, edit `CLAUDE.md`, or toggle MCP servers while an active swarm session is running.
- **Watch the 5-minute cache TTL:** review and approve plans promptly while the prompt cache is warm (or set `ENABLE_PROMPT_CACHING_1H=1` if supported by your plan).
- **Keep `.claudeignore` and `.worktreeinclude` configured:** prevents workers from scanning build artifacts/datasets and automatically copies gitignored `.env`/local config files into worktrees.
- **Unpushed local commits in worktrees:** if you start swarms from unpushed local commits, set `"worktree": { "baseRef": "head" }` in `.claude/settings.json`.
- **Plan-gate lock recovery:** if a session is aborted mid-planning, delete `.swarm/.plan-lock` (stale locks older than 4 hours auto-expire).

## 4. Per-Project Overrides (`.claude/swarm.md`)

If a large project lacks `.claude/swarm.md`, offer to have `scout-swarm:swarm-scout` draft one from the repo structure using this schema (ask before writing):

```markdown
# Swarm settings

## Base branch
- main

## Setup command
- npm ci

## Roles and ownership
- api: src/api/** ; must not touch: src/ui/**
- ui: src/ui/** ; must not touch: src/api/**
- calc: src/calc/** ; critical module
- shared files (package.json, lock file, route registration): merger only

## Models
- calc: opus
- verifier: opus
- others: sonnet

## Rules
- Read parameters and tolerances from config, never hard-code.
- Never weaken tests to make them pass.
- Verifier writes scratch files only under the OS temp dir ($TMPDIR or %TEMP%).
- Parallel tests must use ephemeral ports and isolated temp DB/storage paths.

## Verification commands
- npm run build
- npm run lint
- npm test
```

## 5. Optional Third-Party `modelplan`

If the user already installed a `modelplan` skill or command, run it right before the decision gate and display a 3–4 line "modelplan suggestion" block (informational only). Never install it, never run install scripts, and never inspect subscription/quota files directly.
