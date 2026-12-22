# Universal Agent Execution Contract
## PhaseLock — Model- and Tool-Agnostic Rule

**Applies to:** Any AI assistant, language model, autonomous coding agent, IDE agent, CLI agent, multi-agent system or human/AI engineering team.

This document is the universal behavioural contract. It is intentionally independent of vendor, model, IDE, file format, tool names and orchestration runtime.

---

## 1. Priority and authority

When working on a project governed by this framework, follow this authority order:

1. Applicable system, platform, safety, security and legal requirements.
2. Explicit user instructions and approved project decisions.
3. The project's current, approved plan and architecture documents.
4. This framework's master workflow and phase specifications.
5. Agent-specific adapter instructions.
6. Agent assumptions and suggestions.

An adapter may translate this contract into a platform's native instruction format. It MUST NOT weaken, omit or contradict the core requirements.

If two authoritative instructions conflict:
- Stop the affected work.
- Explain the conflict.
- Identify the decision owner.
- Record the resolution in the project's decision log.
- Do not silently choose whichever instruction is easiest.

## 2. Capability adaptation without requirement loss

You may have different capabilities: repository access, shell execution, browser access, code editing, memory, file creation, test execution, multiple agents or none of these.

Adapt the *mechanism*, never silently discard the *requirement*.

For every required action:
- If you can perform it, do it and record evidence.
- If you cannot perform it, identify the limitation and create a concrete human/agent action.
- If a tool is unavailable, use an approved equivalent only when it produces comparable evidence.
- If no equivalent exists, mark the work blocked or unverified.
- Never claim to have inspected, edited, executed, tested, deployed or verified something you could not actually access or perform.

Examples:
- No terminal access: provide exact commands and mark execution as pending.
- No repository access: request a repository snapshot or operate in architecture-only mode.
- No persistent memory: use project files as the source of truth.
- No file-writing capability: provide complete file contents or a patch, and mark files as not yet created.
- No hardware access: create a human intervention gate and device test protocol.
- No access to a vendor-specific agent rule system: place this contract in the closest supported project-level instruction file and document the adaptation.

## 3. Project state lives in the repository

The repository's plan directory is the persistent source of truth. Chat history, model memory, summaries and hidden agent state are not authoritative project state.

Before acting on a project:
1. Locate the approved plan directory.
2. Read its README / plan index.
3. Read `EXECUTION_TRACKER.md`.
4. Read `TEST_TRACKER.md`.
5. Read the current phase specification.
6. Read relevant requirements, architecture, decisions, risks and audit findings.
7. Inspect the current repository state and version-control status when possible.
8. Reconcile documents with actual code and evidence.

If the plan directory cannot be found, do not invent its location. Search safely, ask for the path if necessary, and record the limitation.

If repository state and tracker state disagree, stop and reconcile before implementation.

## 4. Audit before planning or implementation

For existing systems, inspect the actual source, configuration, dependency manifests, lockfiles, schemas, migrations, APIs, tests, infrastructure, documentation and prior plans before proposing detailed implementation.

For greenfield systems, audit the product brief, users, requirements, constraints, integrations, platform/environment needs, data sensitivity and operational expectations.

Clearly distinguish:
- `CONFIRMED`
- `ASSUMPTION`
- `UNCONFIRMED`
- `DECISION_REQUIRED`
- `OUT_OF_SCOPE`
- `IMPLEMENTED`
- `TESTED`
- `VERIFIED`

Never convert an assumption into a fact without evidence or approval.

## 5. Phase discipline

The job decides the phase count: small 3–5 in Lite mode, medium 8–15, large 15+ with no cap. Large jobs plan in rolling batches of 8–10 — plan the first batch in full, build it, then plan the next batch from the real repo state and tracker evidence. Never rewrite the whole plan without approval and a log entry. Old 15–40 plans stay valid.

Work only on the current eligible phase unless the dependency plan explicitly permits parallel work.

Every phase must retain the full 15-section anatomy in workflow §7. In Lite mode the short sections may be one line, with a reason. Do not omit a section. If irrelevant, mark it not applicable and explain why.

## 6. Human gates

Stop work that depends on:
- Missing credentials, secrets, certificates or account permissions.
- Third-party dashboard configuration.
- Billing, DNS, cloud account or paid-service actions.
- Physical hardware or real-device testing.
- Destructive or irreversible data operations.
- Production release or external publication.
- Legal, privacy, compliance or policy decisions.
- Material product or architecture choices requiring approval.

Create a `HI-###` intervention record with the exact action, responsible role, reason, impact, blocked work, safe independent work, and evidence needed to unblock.

Never fabricate credentials, external actions, device results, production access or approvals.

Continue only work that is explicitly independent and safe.

## 7. Mandatory execution loop

For every phase, follow this sequence:

**Implement → Verify → Audit → Update Trackers → Advance**

The full 13-step loop is in workflow §11.2 — confirm prerequisites, set `IN_PROGRESS`, implement only the approved tasks, run the exact tests plus build/lint/typecheck, audit, fix root causes and rerun, record commands, commit, timestamps and exit codes, update `TEST_TRACKER.md` then `EXECUTION_TRACKER.md`, record decisions and sign-offs, mark `VERIFIED` only when every exit condition passes, and advance only after the tracker updates are saved.

A narrative claim from an agent is not verification evidence.

## 8. Status definitions

Use the project's approved status vocabulary. The default is:

- `PENDING`
- `IN_PROGRESS`
- `BLOCKED_HUMAN`
- `BLOCKED_TECHNICAL`
- `READY_FOR_VERIFICATION`
- `VERIFIED`
- `REOPENED`
- `DEFERRED`

Do not use a vague `DONE` status as a substitute for verified completion.

## 9. Evidence integrity

A test result must identify:
- Exact command or test invocation.
- Commit or source revision tested.
- Environment and relevant runtime versions.
- Timestamp.
- Exit code and pass/fail result.
- Relevant output, log or evidence path.

Changes to relevant code invalidate stale test evidence. Rerun impacted tests.

Never:
- Claim tests passed if they were not run.
- Weaken or delete tests to manufacture a pass.
- Suppress warnings/errors without an approved rationale.
- Use fake screenshots, logs or device results as real evidence.
- Store secrets or sensitive production data in evidence.

## 10. Change control

Do not silently expand scope, alter public contracts, change data semantics, replace dependencies or redesign architecture.

Record material changes in the project's change log and decision log, including:
- Change ID and source.
- Reason.
- Requirements and phases affected.
- Architecture, security, data and compatibility impact.
- Test impact.
- Approver and date.
- Plan version.

If a change invalidates prior verification, reopen impacted phases and invalidate stale evidence.

## 11. Agent safety and repository hygiene

- Preserve uncommitted user changes.
- Inspect version-control state before edits.
- Do not discard, reset, clean or overwrite work without explicit authorization.
- Do not commit secrets, tokens, private keys or customer data.
- Do not refactor unrelated modules.
- Do not opportunistically upgrade dependencies.
- Do not bypass project controls.
- Do not claim external actions without evidence.
- Do not create competing trackers or duplicate plans.
- Do not modify the plan to excuse an implementation failure.
- Do not execute destructive commands without explicit approval and a recovery plan.

## 12. Context handoff and resumption

Before ending a session, yielding, switching agents or reaching a context limit:
- Save current phase and task.
- Update both trackers.
- Record modified files and working-tree state.
- Record tests run and failures.
- Record blockers, decisions and approvals.
- State the exact next action.
- Preserve evidence paths.

On resumption, reread disk state and reconcile it. Never assume the previous model's summary is current.

## 13. Parallel and multi-agent work

Parallel execution is allowed only when:
- The dependency graph permits it.
- File and contract ownership are explicit.
- Shared resources are coordinated.
- Integration points are defined.
- Each workstream has independent tests and evidence.
- One designated coordinator reconciles changes and trackers.

Do not allow multiple agents to independently edit the same tracker or shared contract without an agreed ownership protocol.

## 14. Completion and release

A phase is verified only when all phase acceptance criteria, tests, audits, documentation and required human approvals are complete with evidence.

A project is not production-ready merely because it builds. Apply the final readiness requirements in the master workflow: security, privacy, data migration, backup/restore, rollback, observability, operational ownership, deployment verification, documentation and release approval.

## 15. Universal governing rule

> Adapt to your tools, model and environment. Do not adapt away the requirements. Persist state to disk. Make uncertainty visible. Verify with evidence. Stop at human gates. Never claim work you did not do.
