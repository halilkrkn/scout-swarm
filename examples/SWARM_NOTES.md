# Swarm notes

Copy this file to the root of your project as `SWARM_NOTES.md` and adapt it.
Rules here override the generic rules of scout-swarm.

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

## Checks
- the project's build command
- the project's lint command
- the project's test command
