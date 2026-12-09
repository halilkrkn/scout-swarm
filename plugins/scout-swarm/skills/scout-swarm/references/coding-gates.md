# Coding Project Gates

Skip this file for non-code projects (research, writing, pure data analysis); use an explicit output checklist as the done criterion instead.

## 1. Commands, Worktree Env & Parallel Isolation

- **Commands:** derive build, lint, typecheck, and test commands from project files (`package.json`, `pyproject.toml`, `*.sln`/`*.csproj`, `Cargo.toml`, `go.mod`, `Makefile`, CI configs). Commands in `.claude/swarm.md` take precedence. Record them in `board.md` and worker briefs.
- **Gitignored local files (`.worktreeinclude`):** git worktrees do not copy gitignored files (`.env`, `.env.local`, local app settings). Before launching worktree writers, check whether tests require gitignored config files; if `.worktreeinclude` is missing, warn the user in the plan so writers do not burn tokens debugging missing env vars.
- **Dependencies:** if fresh worktrees require dependency installation (e.g., `npm ci`, `dotnet restore`, `uv sync`), include the setup command in the brief as step 1.
- **Port & database isolation:** worktrees isolate files, not localhost ports or shared local databases. When parallel writers run tests concurrently, instruct them to use ephemeral ports (`0`), worker-specific port offsets, or isolated SQLite/temp DB paths under `$TMPDIR` / `%TEMP%`.

## 2. Interfaces First, Complete

- Before spawning parallel writers, lock all shared types, API signatures, data formats, and cross-module helper functions in `plan.md` / `board.md` or commit a skeleton first.
- Coordinator may write a small skeleton (up to ~50 lines) directly after user plan approval; for larger skeletons, run one writer first.
- If a shared interface must change mid-run, pause affected writers and broadcast the updated contract.

## 3. Single Owner for Conflict Hotspots

Only a `merger` or one designated writer may edit shared conflict files:
- Package/project manifests and lockfiles (`package.json`, `*.csproj`, `*.sln`, `Cargo.toml`, lockfiles)
- Shared configuration, DI containers, route registries, database migrations, generated code

Other workers document required additions in their `reports/<worker>.md` for the owner/merger to apply.

## 4. Verification Gate Order (Fail-Fast)

The verifier runs gates from cheapest to most expensive and stops at the first failure:
1. Build / compile
2. Lint & static type check
3. Targeted unit tests for changed modules
4. Full test suite + **at least one real, mock-free end-to-end integration test** (real files/storage/CLI) exercising the merged modules together on `swarm/<job>/integration`

## 5. Quality & Integrity Rules

- **No weakened tests:** writers must never relax assertions or skip tests to pass. If a test genuinely needs updating, document why in the report. The verifier explicitly inspects diffs of test files.
- **Critical calculations & conversions:** verify with golden-file input/output fixtures; read tolerances and parameters from config, never hard-code them.
- **Verifier side-effect boundary:** verifier must leave `git status` clean and write temporary test artifacts strictly under the OS temp directory (`$TMPDIR` / `%TEMP%`), plus its report under `.swarm/<job>/reports/verifier.md`.
- **Severity triage:** verifier tags findings as `critical`, `major`, or `minor`. Fix `critical` and `major` before merging; report `minor` items to the user in the wrap-up.
