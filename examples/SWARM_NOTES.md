# Swarm notes

Copy this file to the root of your project as `SWARM_NOTES.md` and adapt it, or run `/scout-swarm init` to get a draft from your own project. Rules here override the generic rules of scout-swarm.

## Base branch
- main

## Roles and ownership
- api: src/api/** ; must not touch: src/ui/**
- ui: src/ui/** ; must not touch: src/api/**
- calc: src/calc/** ; critical module
- shared files (manifests, lock files, route registration): merge writer only

## Models
- scout: sonnet   # use haiku for cheaper mapping
- calc: opus
- verifier: opus
- others: sonnet

## Rules
- Read parameters and tolerances from configuration, never hard-code them.
- Never weaken tests to make them pass.
- The verifier writes scratch files only inside the system temporary folder.

## Checks (keep only your stack; quiet output, last 40 lines)
- Python: `pytest -q`
- Node/TS: `vitest run --reporter=dot`
- .NET: `dotnet test --verbosity minimal`
- Rust: `cargo test -q`
- Go: `go test ./...`
