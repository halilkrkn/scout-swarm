# Coding project gates

Skip this file for non-code projects (research, writing, pure data analysis); use an explicit output checklist as the done criterion instead.

## 1. Checks, local files and parallel isolation

- **Checks:** work out how the project builds, lints, type-checks and tests from its own manifests, build files and CI definitions. Checks listed in `SWARM_NOTES.md` take precedence. Record them on the board and in worker briefs.
- **Local-only files:** an isolated project copy does not contain files that version control ignores, such as local environment files and local app configuration. Before starting writers, check whether the tests need such files. If they do, warn the user in the plan so writers do not waste effort debugging missing configuration.
- **Dependencies:** do not set up the environment yourself. If a fresh copy lacks its dependencies, tell the user what is missing and let them prepare it, or put the exact preparation step the user approved in the brief as step 1.
- **Ports and databases:** isolated copies separate files, not local network ports or shared local databases. When writers run tests at the same time, tell them to use ephemeral ports, worker-specific port offsets, or separate temporary database or storage paths inside the system temporary folder.

## 2. Interfaces first, and complete

- Before starting parallel writers, lock every shared type, function signature, data format and cross-module helper in the plan and on the board, or save a skeleton first.
- After the plan is approved, the coordinator may write a small skeleton (up to about 50 lines) itself; for a larger skeleton, run one writer first.
- If a shared interface must change mid-run, pause the affected writers and send them the updated contract.

## 3. One owner for conflict hotspots

Only a dedicated merge writer or one designated writer may edit shared conflict files:

- Package and project manifests and their lock files.
- Shared configuration, dependency-registration code, route registries, database migrations, generated code.

Other workers describe the additions they need in their own report for the owner to apply.

## 4. Verification order (fail fast)

The verifier runs checks from cheapest to most expensive and stops at the first failure:

1. Build or compile.
2. Lint and static type check.
3. Targeted unit tests for the changed modules.
4. The full test suite plus at least one real, mock-free end-to-end test (real files, real storage, real command-line run) that exercises the merged modules together on the integration branch.

## 5. Quality and integrity rules

- **No weakened tests:** writers must never relax assertions or skip tests to make them pass. If a test genuinely needs to change, the writer explains why in the report. The verifier reads the changes to test files explicitly.
- **Critical calculations and conversions:** verify with known input and output fixtures; read tolerances and parameters from configuration, never hard-code them.
- **Verifier side effects:** the verifier leaves the working tree clean and writes scratch files only inside the system temporary folder, plus its own report file in the job folder.
- **Severity triage:** the verifier labels every finding `critical`, `major` or `minor`. Fix critical and major findings before merging; report minor ones to the user in the wrap-up.
