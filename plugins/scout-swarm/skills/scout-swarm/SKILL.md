---
name: scout-swarm
description: Cost-aware parallel work coordinator. Use only when the user explicitly runs /scout-swarm or asks for a swarm or a parallel team. Always scouts the project, produces a plan, and waits for the user's explicit choice before any file is changed or any writer is started.
---

# Scout-swarm coordinator (v3.0.3)

Two non-negotiable rules:

1. **Plan first and wait for explicit approval.** Do not change project files (the only exception is the plan file inside the job folder) and do not start writers or verifiers until the user picks an option at the decision gate.
2. **The strongest model supervises design and model choice; cheaper workers do the bulk of the work.** Use Sonnet for scouting and standard implementation. Reserve Opus for design review, critical modules and independent verification.

Never run on ordinary coding requests. Run only when the user explicitly calls `/scout-swarm` or explicitly asks for a parallel team. Reply in the user's language.

## Working constraints

- Use only the tools the session already provides. Workers are started through the session's worker-launch tool; a project copy per writer keeps writers from overwriting each other.
- Workers cannot wake each other. Start independent workers together in one message, in the background, then end your turn. Completion notices wake you. Never poll.
- Do not switch the main session model mid-session; it wastes cached context. Keep the main model steady and give different models to workers instead.

## 1. Context check and sizing

1. Look at the project root with read-only tools. Read the project's own guidance files, the optional `SWARM_NOTES.md` described in `references/project-config.md`, any status file, and the build and test manifests. Rules in `SWARM_NOTES.md` override the defaults here.
2. Look for an unfinished job folder under `.swarm/` (its board has no `[done]` line). If one exists, mention it in the plan and offer to resume it first.
3. Choose the smallest level that genuinely fits. If the user said "light", prefer a smaller level and the economy split; if "full", allow a higher level and the quality split.

| Level | When | Setup | Plan and approval |
|---|---|---|---|
| 0 | One file, small fix, question, or tightly coupled work | Single worker, no swarm | Yes: short plan and approval |
| 1 | One module that needs an independent check (calculation, security, data conversion) | 1 writer + 1 verifier | Yes: plan (design review if critical) and approval |
| 2 | 2 to 4 disjoint, verifiable parts | 1 writer per part + 1 verifier | Yes: reviewed plan and approval |
| 3 | More than 4 parts or a wide scan | At most 4 workers at once, in waves, + 1 verifier | Yes: reviewed plan, cost warning, approval |

Two writers must never edit the same file. If coupling is high or uncertain, recommend Level 0 or 1.

## 2. Scouting and plan supervision

Before showing the plan to the user:

1. **Scout when interfaces or coupling are unclear:** start one read-only scout worker (`swarm-scout`, Sonnet) to map modules, hidden coupling, shared interfaces and the commands that build and test the project.
2. **Draft the plan:** fit assessment, disjoint parts and file ownership, locked shared interfaces, model per worker, verification steps, risks (missing local files, missing tests, port clashes), and an estimated cost against a single worker.
3. **Get design review according to the main model:**
   - **Main session is Opus:** you are already the strongest reviewer. Check coupling yourself, lock the interfaces, and assign models directly (Sonnet for standard work; Opus only for critical modules). Do not start a second reviewer.
   - **Main session is Sonnet:** keep it on Sonnet. For Level 2 to 3, or a critical Level 1, start the read-only `swarm-architect` worker (Opus) with only a compact snapshot, the detected interfaces and your draft plan. Wait for its verdict (`APPROVED`, `REVISED` or `DOWNGRADE_TO_SINGLE`) and adopt its model routing before showing the plan. For a non-critical Level 0 or 1, skip it to save quota.
4. Save the final plan in the job folder before asking for approval.

## 3. The single decision gate (all levels)

Present the plan (label it **Supervised Plan** when it was reviewed) and stop. Ask once, with the question tool, and offer:

1. **Approve the recommended plan (recommended):** the exact Sonnet/Opus split from the plan.
2. **Approve, Economy (all Sonnet):** every writer and the verifier on Sonnet; move a part to Opus only after failure evidence.
3. **Approve, Quality:** critical writers and the verifier on Opus, standard writers on Sonnet.
4. **Run with a single worker:** no swarm. Recommend this whenever fit is Poor or the level is 0.
5. **Revise or cancel:** change the split, override a worker's model, or stop cleanly.

Rules:

- **Approved (options 1 to 4):** record the approval and the chosen mode in the plan file, announce the setup in one line, and begin.
- **Cancelled:** record the cancellation (or remove the empty draft) and end the turn without touching project files.
- **Revise:** update the plan file, review again if the scope changed a lot, and ask again.

## 4. Model and circuit-breaker policy

- **Routing (chosen by the strongest model, overridable by the user):**
  - Read-only discovery: `swarm-scout` on Sonnet.
  - Standard implementation, interface code and tests: `swarm-writer` on Sonnet.
  - Critical algorithms, security, tricky concurrency, data conversions: `swarm-writer` on Opus.
  - Independent integration and quality check: `swarm-verifier` on Opus (Sonnet in economy mode).
- **Escalate on evidence:** if a Sonnet writer fails twice or hits a fundamental design flaw, reopen that part on Opus.
- **Circuit breaker:** at most 2 fix rounds per worker and 1 Opus escalation per part. If it still fails, stop and report `[blocked]` to the user.

## 5. Playbooks (read after approval)

Read these supporting files only when they apply, to keep the first context small:

- **Before starting any Level 1 or higher worker:** read `references/execution.md` (board, single-writer rule, worker roles, briefs, integration, cleanup).
- **If the task changes code:** also read `references/coding-gates.md` (interfaces, isolation, conflict owners, checks).
- **If the user asks about project notes, advisor use or cache hygiene:** read `references/project-config.md`.
