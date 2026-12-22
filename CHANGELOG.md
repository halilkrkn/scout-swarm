# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [3.1.0] - 2026-12-22

### Added

- `preflight.py`: a read-only, standard-library project check (git state, project notes, unfinished jobs, detected ecosystems, layout, conflict hotspots and co-change pairs).
- Sub-modes `plan`, `review`, `hunt`, `init`, `resume`, `clean` and `rollback`.
- Parallel Fit Score, a two-choice Fast-Path for small work and a relative cost scale.
- Wave 0 contract freeze, two-stage verification, `NEEDED_SHARED_CHANGE` routing, inter-wave budget approval and a post-swarm learning loop.
- Regression scenarios in `evals/`, this changelog and a `.gitignore`.
- `displayName` and more keywords in the plugin manifest.

### Changed

- Agent frontmatter now fixes model, effort and tool limits per role.
- The verifier reads diffs first and runs a three-part adversarial audit.
- `SKILL.md` is shorter; details moved to `references/`.
- README rewritten in English and Turkish.

### Fixed

- Nothing is written before approval, so cancelling leaves no files behind.
- Writers now start from the agreed base commit; isolated copies otherwise start from the remote default branch.
- Writers keep reports inside their own copy, because edits from an isolated worker into the main checkout are blocked.
- The decision gate works with a question tool that accepts at most four choices.

### Removed

- The reference to a third-party model planner.

## [3.0.5] - 2026-12-22

### Changed

- Reworded the coding gates to meet plugin directory policy.

[3.1.0]: https://github.com/halilkrkn/scout-swarm/compare/v3.0.5...v3.1.0
[3.0.5]: https://github.com/halilkrkn/scout-swarm/releases/tag/v3.0.5
