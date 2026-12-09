# Swarm settings

Copy this file to `.claude/swarm.md` in your project and adapt it.
Rules here override the generic rules of scout-swarm.

## Roles and ownership
- api: src/api/** ; must not touch: src/ui/**
- ui: src/ui/** ; must not touch: src/api/**
- calc: src/calc/** ; critical module
- shared files (package.json, lock file, route registration): only the merger edits them

## Models
- calc: opus
- verifier: opus
- everything else: default (main session model)

## Rules
- Parameters and tolerances are read from config, never hard-coded.
- Tests are not weakened to make them pass.
- Verifier writes files only under /tmp.

## Verification commands
- npm run build
- npm run lint
- npm test
