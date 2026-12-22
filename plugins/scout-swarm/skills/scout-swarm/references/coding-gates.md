# Coding gates

For jobs that change code. For research or writing, use an output checklist instead.

## 1. Wave 0: contract freeze

Before any project copy is created:

- Fix every shared type, function signature, data format and error shape on the board.
- If parts must import them, save small stubs first (about 50 lines at most; larger ones go to a single writer) on the job's integration branch. That commit is the workers' BASE.
- Assign one owner to each shared file (manifests, central lists, generated code) and to each conflict hotspot from the preflight.
- Keep strongly co-changing modules with the same writer.

A frozen interface that must change mid-run pauses the affected writers until they have the new version.

## 2. Quiet checks

Use the project's own checks; those in `SWARM_NOTES.md` come first; otherwise find them in the manifests of the ecosystems the preflight named. Order, cheapest first, stop at the first failure: build, style and types, tests of changed modules, full suite. Use quiet output modes and keep failing logs to the last 40 lines.

A project copy holds only tracked files. If checks need something else, ask the user; do not fetch or add it yourself. Writers testing at the same time use separate temporary locations and ports.

## 3. Two-stage verification

**Stage 1, mechanical, no extra agent:** run build, lint and quiet tests on the integrated state, and compare the list of changed file names against the ownership table. Red with a clear cause goes straight back to the owning writer.

**Stage 2, `scout-swarm:swarm-verifier`:** only when Stage 1 is green, or a failure has no clear cause. Run it inside the integration copy and give it that path, the base commit, the plan path, the report paths and the Stage 1 result. The coordinator does not repeat its review.

## 4. Quality rules

- Never weaken, skip or mock away a test to make it pass; explain any needed test change.
- Check critical calculations against known input and output examples.
- At least one test runs the merged parts together for real.
- Fix critical and major findings before merging; report minor ones.
