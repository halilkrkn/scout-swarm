# Coding project gates

Skip this file for non-code work (research, writing, data analysis); use an output checklist as the done criterion instead.

## 1. Checks and parallel safety

- Read the project's own files to learn how it is built and tested. Checks listed in `SWARM_NOTES.md` come first. Record them on the board and in every brief.
- A separate project copy holds only what version control tracks. If the tests need anything else, say so in the plan and ask the user how to provide it.
- If something needed to run the checks is missing, stop and tell the user. Do not add it yourself.
- Writers that test at the same time must not share any temporary data or running service. Give each its own temporary location.

## 2. Interfaces first

- Before parallel writers start, fix every shared type, function signature, data format and helper on the board, or save a skeleton first.
- After approval the coordinator may write a small skeleton (about 50 lines at most); a larger one goes to a single writer.
- If a shared interface changes mid-run, pause the affected writers and send them the new version.

## 3. One owner for shared files

Files that several parts depend on, such as project manifests, central lists and generated code, have one owner. Other workers describe the changes they need in their own report.

## 4. Check order

Run the cheapest checks first and stop at the first failure: build, style and type checks, tests for changed modules, then the full test suite. At least one test must run the merged parts together for real, without stand-ins.

## 5. Quality rules

- Writers never weaken or skip tests to make them pass; a needed test change is explained in the report, and the verifier reads it.
- Critical calculations are checked against known input and output examples. Tolerances and parameters are not written directly into the code.
- The verifier leaves the project unchanged and writes only its own report and temporary scratch files.
- Findings are labelled critical, major or minor. Fix the first two before merging and report the minor ones to the user.
