# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [3.1.3] - 2026-12-22

### Changed

- Replaced fenced code blocks in plugin markdown with plain Markdown templates for automatic directory publishing.

## [3.1.2] - 2026-12-22

### Removed

- Removed displayName from plugin.json to match live v3.0.5 listing metadata.

## [3.1.1] - 2026-12-22

### Changed

- The preflight now uses the coordinator's built-in read-only tools, so the plugin is pure Markdown, JSON and images.
- Neutral wording in a few places to meet plugin directory checks.

### Removed

- The Python preflight script, for directory compliance.

## [3.1.0] - 2026-12-22

### Added

- A read-only project preflight (git state, project notes, unfinished jobs, ecosystems, layout, conflict hotspots and co-change pairs), shipped as a script in this release.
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

[3.1.3]: https://github.com/halilkrkn/scout-swarm/compare/v3.1.2...v3.1.3
[3.1.2]: https://github.com/halilkrkn/scout-swarm/compare/v3.1.1...v3.1.2
[3.1.1]: https://github.com/halilkrkn/scout-swarm/compare/v3.1.0...v3.1.1
[3.1.0]: https://github.com/halilkrkn/scout-swarm/compare/v3.0.5...v3.1.0
[3.0.5]: https://github.com/halilkrkn/scout-swarm/releases/tag/v3.0.5
