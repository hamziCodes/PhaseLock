# PhaseLock
## Master Workflow Standard for Software Projects, Applications, SDKs and Monorepos

**Document type:** Engineering planning and execution standard  
**Version:** 2.1  
**Status:** Baseline standard; project-specific plans must instantiate and refine it  
**What changed in v2:** the fixed 15–40 phase count is gone. The job decides how many phases there are, and large jobs plan in rolling batches of 8–10. Old v1 plans (15–40 phases, planned up front) stay valid — see §6.5 and `docs/MIGRATION.md`.  
**Primary objective:** Turn a product brief, existing repository, or system architecture into a deterministic, auditable, context-reset-resilient implementation programme.

---

## 0. Governing principles

This document combines three categories of guidance:

- **USER-MANDATED RULES** — explicit requirements supplied by the user, including the Gemini-recovered protocol. These are non-negotiable unless the user explicitly changes them.
- **LESSONS / FAILURE PREVENTION** — safeguards intended to prevent recurring planning failures: generic plans, vague tasks, invented assumptions, skipped boilerplate, unverified completion, lost state, and uncontrolled agent scope.
- **INDUSTRY-STANDARD ADDITIONS** — recommended engineering controls that strengthen production readiness. Include them when relevant; tailor or explicitly mark them not applicable rather than silently omitting them.

When a project-specific instruction conflicts with this standard, record the conflict and obtain a decision. Do not silently choose.

### 0.1 Non-negotiable rules

1. Audit before planning implementation. Never invent a repository baseline.
2. The job decides how many phases there are. Small job: 3–5 phases. Medium job: 8–15. Large job: 15 or more, with no upper cap — plan in rolling batches of 8–10 (see §6.6). Never invent phases to hit a number, and never squeeze real work into vague phases to stay under one.
3. Every phase must be atomic enough to implement, verify, audit and close in a focused execution context.
4. No skipped boilerplate. Include concrete file paths, schemas, signatures, routes, commands, configuration, test locations and expected outcomes wherever the evidence permits.
5. Every phase uses the mandatory phase anatomy in Section 6.
6. Maintain `EXECUTION_TRACKER.md` and `TEST_TRACKER.md` as disk-first sources of truth.
7. Flag credentials, external setup, hardware, irreversible actions and unresolved human decisions explicitly. Never fake or bypass them.
8. Never mark work `VERIFIED` without actual evidence from the required tests and audits.
9. Never advance to the next phase while the current phase has failed required checks, unresolved blockers, or incomplete tracker updates.
10. When targeting Cursor, provide `.cursor/rules/system-test-orchestrator.mdc` and make the agent resume from disk after context resets.
11. Keep the approved scope and architecture stable. Any material change requires a recorded decision and impact analysis.
12. Distinguish implemented, tested, proposed, assumed, blocked and unconfirmed facts.

### 0.2 Status vocabulary

Use these exact execution statuses unless the project has a documented reason to extend them:

- `PENDING` — not started.
- `IN_PROGRESS` — active implementation.
- `BLOCKED_HUMAN` — requires a human decision, credential, external setup, hardware action, permission or sign-off.
- `BLOCKED_TECHNICAL` — blocked by a technical dependency or unresolved failure that does not require a human decision yet.
- `READY_FOR_VERIFICATION` — implementation claims complete; required verification has not yet passed.
- `VERIFIED` — required tests, audits and acceptance criteria passed with evidence.
- `REOPENED` — a previously verified phase was invalidated by a regression, scope change or failed downstream finding.
- `DEFERRED` — explicitly removed from the current release scope by an approved decision.

Do not use `DONE`, `COMPLETE`, or a checked box as a substitute for `VERIFIED`.

### 0.3 Evidence and truth labels

Use explicit labels in plans and trackers:

- `CONFIRMED` — supported by repository evidence, user instruction or an authoritative project source.
- `ASSUMPTION` — a temporary working assumption; include owner, impact and validation deadline.
- `UNCONFIRMED` — unknown; do not implement dependent behaviour until resolved.
- `DECISION_REQUIRED` — requires an explicit human choice.
- `OUT_OF_SCOPE` — intentionally excluded with rationale.
- `IMPLEMENTED` — code or configuration exists.
- `TESTED` — a named check was run; include result and evidence.
- `VERIFIED` — acceptance criteria and audits passed.

A plan is not permission to convert assumptions into facts.

---

## 1. When this workflow applies

Use this standard when asked to plan, architect, audit, implement or coordinate:

- Web or mobile applications.
- Desktop applications.
- Backend services and APIs.
- SDKs, CLIs and developer tools.
- AI/ML systems, agents, model-serving systems and data pipelines.
- SaaS products and multi-tenant platforms.
- Monorepos, modular systems and distributed services.
- Infrastructure, deployment and automation projects.
- Significant refactors, migrations or feature programmes.

For a small isolated task, do not force a full programme. Use Lite mode (§6.5): 3–5 phases, short phase files, and state why the full anatomy is unnecessary for that job.

---

## 2. Operating modes

At kickoff, identify the project mode:

### Mode A — Existing repository
The repository is the primary evidence source. Inspect it before proposing architecture or phases. Existing code may be incomplete, inconsistent or misleading; verify claims.

### Mode B — Greenfield project
There is no implementation baseline. Audit the product brief, requirements, constraints, integrations and environment. Mark all architecture choices not approved by the user as proposals or decisions required.

### Mode C — Existing system plus new product / major feature
Audit the existing system and the intended change. Map extension points, compatibility constraints, data migration, rollout and regression impact.

### Mode D — Research / architecture-only
Produce the architecture and implementation blueprint without claiming code was inspected or tests were run. Mark repository-dependent details as pending audit.

### Mode E — Recovery / continuation
Read trackers and project documentation first. Reconstruct the actual state from disk, Git and test evidence. Do not trust chat summaries over repository state.

---

## 3. Step 0 — Intake and scope lock

Before deep audit, collect or extract the information available. Ask only for information that is essential and genuinely missing. Do not interrogate the user for facts already in the brief or repository.

Record:

1. Product / project name and one-sentence purpose.
2. Target users and primary user journeys.
3. Problem statement and measurable outcomes.
4. Platforms and supported environments.
5. Functional requirements.
6. Non-functional requirements: security, privacy, availability, latency, scale, accessibility, maintainability and cost.
7. Explicit exclusions and non-goals.
8. Known integrations and external dependencies.
9. Preferred / mandated technology and constraints.
10. Data sensitivity, regulatory or contractual requirements.
11. Deployment target and operational ownership.
12. Hardware, device, network and offline requirements.
13. Delivery constraints: deadline, budget, team, available credentials and access.
14. Acceptance authority: who approves product, architecture, security and release decisions.

### 3.1 Requirements register

Create `REQUIREMENTS.md` or a project-equivalent register. Assign stable IDs:

- `FR-001` — functional requirement.
- `NFR-001` — non-functional requirement.
- `SEC-001` — security/privacy requirement.
- `OPS-001` — operations/reliability requirement.
- `DATA-001` — data requirement.
- `UX-001` — UX/accessibility requirement.
- `CON-001` — constraint.
- `OUT-001` — out-of-scope item.

Each requirement must include description, source, priority, acceptance criteria, phase mapping and status. Avoid requirements such as “make it fast” without a measurable target or an explicit pending decision.

### 3.2 Scope lock

Create a scope baseline containing:

- In-scope capabilities.
- Out-of-scope capabilities.
- Assumptions and open decisions.
- Known risks.
- Approved platforms and integrations.
- Definition of success.
- Change-control procedure.

Do not let an implementation agent add features merely because they seem useful.

---

## 4. Step 1 — Deep audit first

**USER-MANDATED:** For an existing codebase, inspect the codebase, documentation, blueprint files and constraints before mapping implementation phases.

Do not produce a detailed implementation plan based only on the README or a few top-level files.

### 4.1 Repository inventory

Inspect and record:

- Repository root, workspace layout and package boundaries.
- All applications, services, packages, libraries and shared modules.
- Entry points, bootstrapping and runtime lifecycle.
- Build system, package manager, lockfiles and scripts.
- Language versions, frameworks and dependency versions.
- Environment configuration and secret handling (never print secret values).
- Every repository outside this one that the work relies on: URL, branch, commit and read/write permission. The default branch may not hold the code you need.
- Database schemas, migrations, seeds and data ownership.
- API definitions, routes, contracts, events and webhooks.
- Authentication, authorization, tenancy and identity boundaries.
- Frontend routes, screens, state management and design system.
- Background jobs, queues, schedulers and workers.
- File storage, cache, search and external integrations.
- Infrastructure, containers, CI/CD and deployment manifests.
- Logging, metrics, tracing, alerts and health checks.
- Unit, integration, end-to-end, contract, security and load tests.
- Linting, formatting, type checking and static analysis.
- Existing architecture documents, ADRs, product specs and plans.
- Generated files, vendored code and code-generation workflows.

Use the repository's actual tooling. Do not assume npm, pnpm, yarn, poetry, uv, Gradle, Xcode, Docker or any other tool without evidence.

### 4.2 Baseline commands and evidence

Run safe baseline commands where available:

- Git status and current branch.
- Repository tree / package inventory.
- Dependency installation status (do not modify lockfiles casually).
- Existing lint, typecheck, build and test commands.
- Existing structural / boundary checks.
- Local service and environment availability.

Record exact commands, exit codes, relevant output, date/time and commit hash. If a command cannot be run, state why. Never fabricate a passing baseline.

### 4.3 Architecture map

Produce `ARCHITECTURE.md` or an equivalent document with:

- System context diagram.
- Container / service diagram.
- Module and package dependency map.
- Runtime and deployment topology.
- Data flow and ownership.
- Trust boundaries and threat surfaces.
- Integration contracts.
- State transitions for critical workflows.
- Failure modes and recovery paths.

Use Mermaid diagrams where useful. Keep diagrams consistent with inspected code, not aspirational architecture.

### 4.4 Baseline findings

Create `AUDIT_REPORT.md` containing:

- What exists and where.
- What works and evidence.
- What is incomplete or broken.
- Existing test coverage and gaps.
- Dependency and version concerns.
- Security/privacy observations.
- Architecture and boundary violations.
- Technical debt that affects planned work.
- Environment and hardware constraints.
- Unknowns and decisions required.
- Recommended remediation order.

Classify findings as `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, or `INFO`, with rationale. Do not overstate unverified vulnerabilities.

### 4.5 Audit exit gate

Do not begin detailed phase authoring until:

- Repository scope and major modules are mapped.
- Baseline build/test status is recorded, or limitations are explicit.
- Existing architecture and data flow are understood sufficiently.
- Major risks, blockers and unknowns are listed.
- Requirements can be traced to implementation areas.
- The user has approved material architecture decisions.

For greenfield work, replace repository inspection with a documented brief / constraints audit and label architecture as proposed until approved.

---

## 5. Step 2 — Architecture and engineering design baseline

Before splitting work into phases, define the system's intended architecture to the level necessary to sequence implementation safely.

### 5.1 Required design areas (where applicable)

- System boundaries and module responsibilities.
- Technology stack, supported versions and rationale.
- Runtime topology and deployment environments.
- API style and versioning policy.
- Data model, ownership, constraints and lifecycle.
- Authentication and authorization model.
- Tenant isolation and permission matrix.
- Error model and retry/idempotency strategy.
- Caching, queues, concurrency and consistency.
- File/object storage and retention.
- Observability and audit logging.
- Configuration and secret management.
- Offline / sync / conflict strategy.
- AI model, prompt, evaluation and fallback strategy.
- Performance, scale and capacity assumptions.
- Backup, restore and disaster recovery.
- Migration and backward compatibility.
- Accessibility, internationalization and localization.
- Release, feature flags and rollback.

Only include areas relevant to the project, but explicitly mark important non-applicable areas and explain why.

### 5.2 Architecture Decision Records

For material decisions, create `docs/adr/ADR-NNN-short-title.md` (or the agreed equivalent), containing:

- Status: proposed / accepted / rejected / superseded.
- Context and problem.
- Options considered.
- Decision and rationale.
- Consequences and trade-offs.
- Security, operational and migration implications.
- Decision owner and date.

Do not bury significant architectural choices in a phase file or chat.

### 5.3 Technology and dependency policy

For every significant dependency:

- Name and exact version or permitted version range.
- Purpose and owning module.
- License / maintenance / security considerations when relevant.
- Runtime vs development dependency.
- Compatibility constraints.
- Installation and lockfile command.
- Replacement / upgrade considerations.

Do not invent package versions. Verify compatibility from project files or authoritative package documentation when needed. Pin versions according to project policy.

---

## 6. Step 3 — Decompose into granular phases

The plan must be granular and executable, not a list of broad milestones. How many phases is a judgement call about the job, not a fixed number.

### 6.0 Phase count follows the job

- **Small job (one endpoint, one fix, one feature): 3–5 phases.** Use Lite mode (§6.5).
- **Medium job (a module, a service, a feature set): 8–15 phases.**
- **Large job (a product, a monorepo, a migration): 15 or more phases, no upper cap.** Use rolling batches (§6.6).

Pick the count from coupling, risk, team size, and how much you can verify in one focused cycle. If the count changes as you learn more, that is normal — record it in `CHANGELOG.md` and `DECISION_LOG.md`, do not rewrite the whole plan.

### 6.1 Phase design rules

Each phase must:

- Have a stable ID: `PHASE_01`, `PHASE_02`, etc.
- Have a concise, unique slug and title.
- State one primary outcome.
- Be small enough for one focused implementation / verification cycle.
- Identify prerequisites and downstream consumers.
- Define exact file/module targets.
- Specify implementation tasks in execution order.
- Define test scripts and expected assertions.
- Include structural and boundary checks where relevant.
- Include human intervention gates where needed.
- Define acceptance criteria and exit conditions.
- Be independently auditable.
- Avoid hidden work delegated to “later” without a named phase.
- Avoid circular dependencies; resolve sequencing before approval.

### 6.2 Phase count is not a quota to game

Do not create trivial phases to hit a number. Do not compress meaningful changes into vague phases to stay under one. A phase earns its place by having one verifiable outcome, exact file targets, and exact tests. If a phase has none of those, merge it or split it — do not keep it because the count looks neat.

### 6.5 Lite mode — small jobs

Lite mode is for jobs with 3–5 phases. The rules that stay are the ones that stop real failures: deep audit first, disk-first trackers, human gates, and no `VERIFIED` without evidence.

Phase anatomy in Lite mode — every phase still has all 15 sections, but most can be short:

- **Full, no shortcuts:** objective and scope, ordered implementation tasks, exact test script specifications, acceptance criteria and exit gate.
- **One line is fine, with a reason:** preflight, tech stack, hardware/environment, security audit, rollback, documentation/handoff, phase closure report. Write the line. Do not leave the section blank.
- **Short, not skipped:** core logic, architectural deep dive, ambiguity flags. A paragraph each, with exact file paths and the one decision that matters.

If a Lite phase starts growing — new unknowns, new dependencies, a second outcome hiding inside it — split it. That is the signal Lite has run out, not a reason to stretch it.

The worked example in `examples/worked-example/` is a Lite plan: 3 phases, one requirement, full traceability.

### 6.6 Rolling batches — large jobs

A large job does not get its whole plan written up front. It gets planned in batches.

1. **Batch 1: plan the first 8–10 phases in full detail.** Audit, requirements, architecture and ADRs come first, as always. Only the first batch gets full phase files.
2. **Build batch 1, one phase at a time.** Verify, audit, update both trackers, advance — same loop as always.
3. **Plan the next batch from the real repo, not from the first guess.** Read the trackers, the test evidence, the decisions made, and the code as it actually is. Write the next 8–10 phase files. Name the batch in each phase file (`Batch: 2`, `Batch: 3`).
4. **Repeat.** A job that needs 80 phases gets 8 batches of 10. It never gets 80 phase files written on day one and then rewritten when reality changes.

What carries forward between batches, untouched:
- `EXECUTION_TRACKER.md` and `TEST_TRACKER.md` — append, never rewrite. Verified phases stay verified.
- `REQUIREMENTS.md`, `ARCHITECTURE.md`, `DECISION_LOG.md`, `RISK_REGISTER.md` — update in place, with a dated entry for what changed and why.
- `CHANGELOG.md` — one entry per batch: batch number, phases added, decisions that changed the plan, phases reopened or deferred.

What never happens without approval and a log entry:
- Rewriting the whole plan because a batch changed your mind.
- Renumbering verified phases.
- Dropping a phase that is `IN_PROGRESS` or `VERIFIED` without a recorded decision.

Re-plan a batch early if: a verified phase gets reopened, a human gate changes the architecture, or the dependency map turns out wrong. That is the point of rolling — the plan learns from the build instead of fighting it. It also saves tokens and time: you only ever write the next 10 phases in detail, not 80.

### 6.3 Typical phase families (not a fixed template)

Depending on project type, phases may cover:

1. Repository / requirements baseline.
2. Architecture and ADR approval.
3. Workspace / environment setup.
4. Shared configuration and tooling.
5. Core domain models and validation.
6. Database foundation and migrations.
7. Identity and access control.
8. Core service / business logic.
9. API contracts and endpoints.
10. Frontend shell and navigation.
11. Design system and reusable components.
12. Primary user workflows.
13. Integrations and webhooks.
14. Background processing.
15. AI / ML pipeline and evaluation.
16. Offline / synchronization.
17. Observability and operational controls.
18. Security hardening.
19. Performance and scale.
20. Accessibility and localization.
21. Data migration and compatibility.
22. End-to-end testing.
23. Deployment automation.
24. Staging / production readiness.
25. Release, rollback and handover.

These are examples only. The actual project plan must reflect its architecture and requirements.

**Library / SDK / ML profile.** When the deliverable is a package or model rather than an app, routes, UI state and migrations may not apply. Cover instead: a conformance corpus shared by every implementation, public API and versioning rules, package size and RAM budgets, and the device or runtime matrix.

### 6.4 Dependency graph and critical path

Create a phase dependency map (Mermaid or table). Identify:
- Hard prerequisites.
- Parallelizable work.
- Critical path.
- External dependencies.
- Human approval gates.
- Migration and release ordering.

Do not allow parallel agents to modify the same files or shared contracts without explicit coordination.

---

## 7. Step 4 — Mandatory phase anatomy

Every `PHASE_NN_<slug>.md` must include every section below. If a section does not apply, write `Not applicable` with a reason. Do not silently omit it. In Lite mode (§6.5) the short sections may be one line, with a reason — that still counts as present.

### 7.1 Header and control metadata

- Phase ID and title.
- Status.
- Plan version.
- Owner / executing agent.
- Created / last updated date.
- Target commit / branch when applicable.
- Prerequisite phases.
- Blocking phases / decisions.
- Requirements covered.
- Risk level.
- Sessions (optional): estimated working sessions for this phase.
- Estimated effort only if requested or useful; do not fabricate precision.

### 7.2 Objective and scope

- One-sentence outcome.
- Business / technical reason.
- In-scope work.
- Explicit exclusions.
- User-visible behaviour or system capability delivered.
- Success definition.

### 7.3 Preflight and baseline

- Required prior phase statuses.
- Required files / modules.
- Expected branch and clean/dirty working-tree policy.
- Environment prerequisites.
- Existing behaviour that must remain unchanged.
- Baseline commands and expected starting state.
- Backup / snapshot requirements before destructive operations.

### 7.4 Core logic and implementation details

**USER-MANDATED.** Be concrete.

Specify, as relevant:
- Exact files to create, edit or delete.
- Module / class / function names and signatures.
- Data models, schemas, constraints and indexes.
- API routes, methods, request/response shapes and status codes.
- Events, queue payloads and webhook contracts.
- UI components, routes, state and interaction behaviour.
- State transitions and validation rules.
- Error handling, retries, idempotency and timeouts.
- Permissions and authorization checks.
- Logging / metrics / tracing expectations.
- Edge cases and failure behaviour.
- Migration and compatibility details.
- Pseudocode only where exact code is not yet appropriate; label it clearly.

Avoid instructions such as “implement backend,” “connect API,” “make UI responsive,” or “add proper validation” without concrete decomposition.

### 7.5 Defined tech stack and dependencies

**USER-MANDATED.**

List:
- Language and version.
- Framework and version.
- Runtime / package manager.
- Packages and exact versions or approved ranges.
- Internal workspace packages.
- Database / cache / queue / external services.
- Platform SDKs and native requirements.
- Build tools and code generators.
- Compatibility notes.
- Installation / update commands.

If a version is unknown, mark it `UNCONFIRMED` and add a resolution task. Never fabricate.

### 7.6 Architectural deep dive

**USER-MANDATED.**

Explain:
- Where this phase sits in the system.
- Upstream inputs and downstream consumers.
- Data flow.
- Control flow and state transitions.
- Module ownership and boundaries.
- Contracts relied upon and produced.
- Dependency direction.
- Concurrency / consistency implications.
- Failure propagation and recovery.
- Compatibility with existing modules.
- Why the chosen implementation respects the architecture.

Include a diagram or sequence flow where complexity warrants it.

### 7.7 Hardware and environment requirements

**USER-MANDATED.**

Specify applicable requirements:
- OS and supported version.
- CPU / RAM / disk / GPU.
- Mobile devices, browser versions or physical peripherals.
- Docker / local services and versions.
- Ports and service dependencies.
- Environment variables (names and purpose; never secret values).
- Required credentials / dashboard setup.
- Network, VPN, firewall or callback requirements.
- Simulator / emulator / device requirements.
- Local setup and teardown commands.

For cloud or hardware assumptions, distinguish verified requirements from estimates.

### 7.8 Ambiguity flags and human intervention

**USER-MANDATED.**

List every unresolved item:
- Unknown API behaviour.
- Unconfirmed product behaviour.
- Conflicting requirements.
- Unapproved architecture.
- Missing credentials or third-party account access.
- Manual dashboard configuration.
- Hardware or physical-device test.
- Data deletion / migration / irreversible operation.
- Legal, privacy or compliance decision.
- Cost-bearing action.
- Release approval.

Each item must include:
- Stable ID, e.g. `HI-003` or `DEC-008`.
- Exact question / action required.
- Why it matters.
- Choices and consequences where known.
- Who must decide / perform it.
- Estimated human minutes and latest useful date.
- What work is blocked.
- Evidence required to unblock.

Set the phase to `BLOCKED_HUMAN` when a required human gate is unresolved. Do not invent a workaround, dummy secret, fabricated test result or silent default.

### 7.9 Ordered implementation tasks

Use task IDs such as `P07-T01`. Each task must state:
- Action.
- Exact target paths.
- Required inputs.
- Implementation constraints.
- Expected output.
- Dependencies.
- Completion evidence.

Keep tasks atomic and ordered. Include boilerplate, configuration, exports, error paths, accessibility, loading/empty/error states, migrations, docs and cleanup where relevant.

### 7.10 Test script specifications

**USER-MANDATED.**

Every phase must identify exact verification scripts, paths, commands and expected assertions.

Specify applicable tests:
- Unit tests.
- Integration tests.
- API / contract tests.
- Component / UI tests.
- End-to-end tests.
- Database migration / rollback tests.
- Security tests.
- Performance / load tests.
- Accessibility tests.
- Snapshot / visual regression tests.
- Structural / monorepo boundary tests.
- Build, lint, typecheck and static analysis.

For each test:
- Test ID.
- Script path.
- Command.
- Fixture / setup.
- Assertions / expected behaviour.
- Expected exit code / output.
- Cleanup.
- Whether it is mandatory for phase verification.

Do not claim tests exist until the scripts are created and inspected. If a test harness must be introduced, make it an explicit task.

### 7.11 Security, privacy and quality audit

Add a risk-based review covering:
- Authentication and authorization.
- Input validation and output encoding.
- Injection and deserialization.
- Secrets and sensitive data exposure.
- Tenant isolation / IDOR.
- Rate limiting and abuse.
- Cryptography and transport.
- Dependency vulnerabilities and provenance.
- Data retention / deletion / consent.
- Logging of personal or secret data.
- Secure defaults and error leakage.
- Threat model changes.

Record findings and remediation. A checklist is not a substitute for actual testing.

### 7.12 Acceptance criteria and exit gate

Use observable, binary criteria. Each criterion must map to a requirement or task and evidence.

A phase can become `VERIFIED` only when:
- All in-scope tasks are complete.
- Required tests pass.
- Required build / lint / typecheck checks pass.
- Structural and boundary audits pass where relevant.
- Security review is completed at the specified depth.
- No unresolved blocker remains for this phase.
- Documentation is updated.
- Trackers are updated with evidence.
- Required human sign-off is recorded.
- No unrelated files or scope were changed without approval.

### 7.13 Rollback and recovery

State:
- How to revert the code change.
- How to reverse / recover data changes.
- Whether rollback is safe and tested.
- Feature flag or staged rollout controls.
- Backup / restore requirements.
- Known irreversible operations.
- Recovery owner and escalation path.

### 7.14 Documentation and handoff

List exact docs to update, decisions to record, operational notes, known limitations and next phase handoff.

### 7.15 Phase closure report

At closure, record:
- Implemented changes.
- Files changed.
- Tests and commands run.
- Pass/fail results.
- Audit findings and fixes.
- Human decisions / sign-offs.
- Deviations from plan.
- Remaining risks / follow-ups.
- Commit hash or PR reference.
- Next eligible phase.

---

## 8. Step 5 — Plan directory and required artefacts

Create a dedicated plan directory at repository root unless the user specifies otherwise.

Recommended structure:

```text
project-root/
├── .cursor/
│   └── rules/
│       └── system-test-orchestrator.mdc
├── docs/
│   ├── adr/
│   │   └── ADR-001-<decision>.md
│   └── architecture/
├── project_plan/
│   ├── README.md
│   ├── REQUIREMENTS.md
│   ├── AUDIT_REPORT.md
│   ├── ARCHITECTURE.md
│   ├── RISK_REGISTER.md
│   ├── DECISION_LOG.md
│   ├── DEPENDENCY_MAP.md
│   ├── EXECUTION_TRACKER.md
│   ├── TEST_TRACKER.md
│   ├── CHANGELOG.md
│   ├── phases/
│   │   ├── PHASE_01_<slug>.md
│   │   ├── PHASE_02_<slug>.md
│   │   └── ...
│   ├── scripts/
│   │   ├── audit/
│   │   ├── verify/
│   │   └── utilities/
│   └── evidence/
│       ├── phase_01/
│       └── ...
└── ...
```

Adjust placement to repository conventions, but preserve required tracker filenames and discoverability. Do not create duplicate competing trackers.

### 8.1 Required `README.md`

Explain:
- What the plan governs.
- How to read it.
- Phase order and dependency graph.
- Status vocabulary.
- How to run tests.
- How to record decisions and human interventions.
- How to resume after context reset.
- Who may approve scope / architecture / release.
- Where evidence is stored.
- Commit and authorship rule (§11.5).
- Token / session budget for the plan, and the cut order: what is dropped first if it runs out.

### 8.2 `EXECUTION_TRACKER.md`

This is the **single source of truth for phase execution state**.

Required fields per phase:
- Phase ID and title.
- Status.
- Prerequisites.
- Requirements covered.
- Current task.
- Implementation owner / agent.
- Human intervention IDs and state.
- Blockers.
- Test tracker reference.
- Audit status.
- Evidence links / paths.
- Last updated timestamp.
- Commit / PR reference.
- Sign-off checkbox and approver.

Recommended summary:

```markdown
# Execution Tracker

Plan version: 1.0
Current branch:
Current commit:
Last reconciled:
Current phase:
Overall status:

## Phase status

| Phase | Title | Status | Prerequisites | Requirements covered | Tests | Audit | Human gate | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| PHASE_01 | ... | PENDING | — | FR-001 | Not run | Not run | None | — |

## Active human interventions

| ID | Required action | Owner | Blocks | Status | Evidence |
|---|---|---|---|---|---|

## Decisions / approvals

| ID | Decision | Approver | Date | Reference |
|---|---|---|---|---|

## Sign-off

- [ ] Phase plan approved
- [ ] Architecture baseline approved
- [ ] All phase closures recorded
```

Never mark a phase verified based on an agent's narrative alone. Link to test logs, audit output, commit or other inspectable evidence.

### 8.3 `TEST_TRACKER.md`

This maps every phase to its exact verification scripts and results.

Required fields:
- Phase and test IDs.
- Test category.
- Script path.
- Exact command.
- Prerequisites / fixtures.
- Expected assertions.
- Mandatory / optional classification.
- Last run timestamp.
- Commit tested.
- Exit code and result.
- Evidence / log path.
- Failure summary and linked issue.
- Re-run requirement after relevant code changes.

Recommended structure:

```markdown
# Test Tracker

## PHASE_01 — <title>

| Test ID | Category | Script | Command | Expected assertions | Required |
|---|---|---|---|---|---|
| P01-UNIT-001 | Unit | path/to/test | command | ... | Yes |

Latest run (record one per test, not one per phase — a single failing test inside a passing phase needs somewhere to live):
- Test ID:
- Timestamp:
- Commit:
- Result:
- Exit code:
- Evidence:

Failures / remediation:
- None
```

A passing result is valid only for the commit and environment recorded. Relevant changes invalidate stale evidence — re-run the impacted tests and record the new run per test.

Run the section 10 commands with `scripts/run_phase_tests.py <plan-dir> --run` (`.agent-governance/scripts/` in an installed project) and cite its `TEST_RUNS.md` as evidence, rather than typing results by hand. Before marking a phase `VERIFIED`, `--check` must pass, or the phase record must say which failures or later changes remain and why they do not affect it.

### 8.4 Additional registers

Maintain where relevant:
- `RISK_REGISTER.md` — risk, likelihood, impact, mitigation, owner, trigger.
- `DECISION_LOG.md` — decisions and pending approvals.
- `CHANGELOG.md` — approved plan changes and phase deviations.
- `REQUIREMENTS.md` — traceability.
- `DEPENDENCY_MAP.md` — phase and module dependencies.
- `evidence/` — test logs, screenshots, audit reports and sign-off evidence.

---

## 9. Step 6 — Test strategy and verification design

Testing is designed during planning, not bolted on at the end.

### 9.1 Test pyramid and coverage

Use a balanced test strategy:
- Many focused unit tests for deterministic logic.
- Integration tests for database, services and boundaries.
- Contract tests for APIs, events and third-party interfaces.
- End-to-end tests for critical user journeys.
- Security and abuse tests based on threat model.
- Performance tests for critical paths and stated budgets.
- Accessibility tests for user-facing interfaces.
- Structural checks for architecture and monorepo boundaries.

Do not chase an arbitrary coverage percentage without context. Define coverage targets for critical modules and meaningful behaviour.

### 9.2 Exact testability

For each requirement, identify at least one verification method. For each phase, specify:
- What is tested.
- At which layer.
- With what fixture.
- Under which environment.
- What constitutes pass/fail.
- What evidence is retained.

### 9.3 Structural and monorepo enforcement

Where applicable, create automated checks for:
- Allowed package dependencies.
- No forbidden cross-boundary imports.
- Public API / export stability.
- Workspace package ownership.
- Circular dependencies.
- Generated file consistency.
- Schema / OpenAPI drift.
- Formatting, lint and type safety.
- Migration ordering and compatibility.
- Duplicate or orphaned modules.

Do not merely write “check monorepo boundaries”; name the rule and implement a runnable check.

### 9.4 Test failure protocol

On failure:
1. Stop phase advancement.
2. Preserve complete logs and reproduction steps.
3. Determine whether the failure is product code, test code, environment, flaky infrastructure or an external service.
4. Fix root cause; do not weaken assertions merely to pass.
5. Add regression coverage where appropriate.
6. Re-run the failing test and all impacted suites.
7. Update `TEST_TRACKER.md`.
8. Re-audit impacted boundaries and security.
9. Keep the phase open until acceptance criteria pass.

After repeated failures, pause and surface a blocker rather than looping indefinitely or making broad speculative changes.

---

## 10. Step 7 — Human-in-the-loop gates

Human intervention is an explicit workflow state, not an informal note.

### 10.1 Trigger conditions

Create a human gate for:
- API keys, secrets, certificates or account access.
- Third-party dashboard configuration.
- DNS, domain, billing or cloud account actions.
- Physical hardware, real-device or sensor testing.
- App Store / Play Store / production release.
- Destructive database changes or irreversible migration.
- Legal, compliance, privacy or policy decisions.
- Paid services or actions with financial impact.
- Product / UX ambiguity that changes user behaviour.
- Architecture choices with material long-term consequences.
- Production data access or customer communication.

### 10.2 Human intervention block format

```markdown
### HI-001 — <short title>
Status: BLOCKED_HUMAN
Required from: <person / role>
Estimated human minutes:
Latest useful date:
Exact action:
Why this is required:
Options / trade-offs:
What is blocked:
Safe work that may continue:
Evidence needed to unblock:
Approval recorded by:
Approval date:
```

The agent may continue independent work only if it does not depend on the unresolved decision and does not create rework or risk. The blocked phase must not be marked `VERIFIED`.

### 10.3 Secret handling

Never request secrets in source code, tracker files, chat transcripts or logs. Specify the required secret name, storage mechanism and validation procedure. The human supplies the secret through the approved secure channel. Never print or commit secret values.

---

## 11. Step 8 — Cursor autonomous orchestrator

**USER-MANDATED when targeting Cursor / autonomous IDE workflows:** include `.cursor/rules/system-test-orchestrator.mdc`.

The orchestrator must make disk the source of truth and survive context resets.

### 11.1 Required behaviour

On startup, new task, context reset or resume:
1. Read `project_plan/README.md`.
2. Read `EXECUTION_TRACKER.md`.
3. Read `TEST_TRACKER.md`.
4. Read the current phase file.
5. Read relevant architecture, requirements, decisions and audit findings.
6. Inspect Git status and current commit.
7. Reconcile tracker claims against repository and test evidence.
8. Identify the earliest eligible incomplete phase.
9. Check all prerequisites and human gates.
10. Continue only within the approved phase scope.

If plan paths differ, discover the actual path from the plan README or user-approved configuration. Do not assume the example path blindly.

### 11.2 Strict execution loop

**Implement → Verify → Audit → Update Trackers → Advance**

For each phase:

1. Confirm prerequisites and scope.
2. Set phase `IN_PROGRESS` and record current task.
3. Implement only approved tasks.
4. Run exact phase test commands.
5. Run relevant build, lint, typecheck and structural checks.
6. Audit security, privacy, architecture boundaries and unintended changes.
7. Fix failures and rerun affected checks.
8. Record logs, commit and evidence.
9. Update `TEST_TRACKER.md`.
10. Update `EXECUTION_TRACKER.md`.
11. Record deviations, decisions and remaining risks.
12. Set `VERIFIED` only when all exit conditions pass.
13. Advance to the next eligible phase.

### 11.3 Stop conditions

Stop and request human input when:
- A `BLOCKED_HUMAN` item is encountered.
- Required credentials / external setup are missing.
- A requirement is ambiguous and implementation would make a material product decision.
- The actual codebase materially differs from the audited baseline.
- A destructive or irreversible action is required.
- Required tests cannot be run and no approved alternative exists.
- Repeated test failures indicate unresolved root cause.
- Scope expansion or architecture change is needed.
- Security-sensitive behaviour is unclear.
- The agent cannot prove a claimed result.

### 11.4 Context-reset resilience

At every handoff / context reset:
- Trackers must be current before yielding.
- Record the exact next action and current task.
- Record modified files and uncommitted state.
- Preserve failing test output and reproduction.
- Never rely on chat-only instructions for critical project state.
- Re-read disk state before acting after reset.
- If tracker and repository disagree, stop and reconcile; do not guess.

### 11.5 Agent boundaries

- Do not refactor unrelated modules.
- Do not alter public contracts without approval and migration plan.
- Do not update dependencies opportunistically.
- Do not suppress tests, lint rules or type errors to force a green build.
- Do not remove tests because implementation fails them.
- Do not generate fake data that could be mistaken for production data.
- Do not commit secrets or sensitive customer data.
- Do not mark external tasks complete without evidence.
- Do not overwrite user changes or discard uncommitted work.
- Do not create parallel trackers or duplicate phase plans.
- Do not silently change the plan.

**Commit and authorship policy.** Each project states, in its plan README, who commits are authored as, whether co-author or tool-attribution lines are allowed, and the commit message convention. Agents follow it exactly. If it is blank, ask before the first commit.

---

## 12. Step 9 — Change control

A phase plan is a controlled baseline, not an immutable document. Changes are allowed but must be traceable.

For each proposed change, record:
- Change ID.
- Request / discovery source.
- Reason.
- Requirements affected.
- Phases affected.
- Architecture / data / security impact.
- Test impact.
- Schedule / cost / risk impact if known.
- Decision owner.
- Approval status.
- Plan version and date.

If a change invalidates completed work or test evidence:
- Mark impacted phases `REOPENED`.
- Invalidate stale test results.
- Update dependencies and acceptance criteria.
- Re-run impacted tests and audits.
- Record the change in `CHANGELOG.md`.

No scope creep by implication.

---

## 13. Step 10 — Production-readiness standards

These are **industry-standard additions**. Apply proportionately and mark N/A with rationale where irrelevant.

### 13.1 Security and privacy
- Threat model and trust boundaries.
- Least privilege and role / permission matrix.
- Secure secret storage and rotation.
- Dependency / container scanning and patch policy.
- Data classification, minimization and retention.
- Encryption in transit and at rest where appropriate.
- Audit logs without leaking sensitive payloads.
- Abuse controls, rate limits and quotas.
- Secure headers, CORS and CSRF controls where applicable.
- Incident response and vulnerability reporting path.

### 13.2 Reliability and operations
- Health, readiness and liveness checks.
- Structured logs, metrics and distributed tracing where useful.
- Alert thresholds and escalation ownership.
- Retry, timeout, circuit breaker and idempotency design.
- Queue dead-letter and replay strategy.
- Backup / restore verification.
- RPO / RTO targets where relevant.
- Runbooks and operational ownership.
- Capacity and cost monitoring.

### 13.3 Data and migrations
- Schema migration plan and ordering.
- Backward-compatible rollout where possible.
- Data validation and reconciliation.
- Backup before destructive changes.
- Rollback or forward-fix strategy.
- Retention and deletion behaviour.
- Migration rehearsal on representative data.

### 13.4 UX and accessibility
- Loading, empty, error, offline and success states.
- Keyboard navigation and focus management.
- Screen-reader semantics and labels.
- Contrast and scalable text.
- Responsive layouts and supported viewport matrix.
- Localization, time zones, currency, number formats and RTL where relevant.
- Usability checks for critical journeys.

### 13.5 Performance and scale
- Explicit budgets for latency, throughput, memory, bundle size or startup time.
- Load / stress / soak tests where justified.
- Database query and index review.
- Caching policy and invalidation.
- Resource limits and backpressure.
- Degradation strategy under dependency failure.

### 13.6 Delivery and release
- Reproducible build.
- CI checks and protected branch policy.
- Environment separation.
- Feature flags / staged rollout where useful.
- Deployment verification.
- Rollback rehearsal.
- Release notes and user-facing change communication.
- Post-release monitoring and ownership.

### 13.7 AI / ML-specific controls (when applicable)
- Dataset provenance, consent and licensing.
- Data quality, leakage and split strategy.
- Reproducible training / evaluation.
- Model and prompt versioning.
- Evaluation set and acceptance thresholds.
- Hallucination / unsafe-output handling.
- Human review and fallback paths.
- Inference latency, cost and rate limits.
- Drift, feedback and monitoring.
- Privacy and sensitive-data handling.
- Model rollback and reproducibility.

---

## 14. Step 11 — Final verification and handover

A project is not complete merely because features compile.

### 14.1 Final audit

Verify:
- Requirements traceability: every in-scope requirement is implemented and verified or formally deferred.
- All phases have valid statuses and evidence.
- No unresolved blocking human intervention.
- Full test suite passes on the release candidate.
- Security and dependency audits are reviewed.
- Build is reproducible.
- Migrations and rollback are validated.
- Observability and operational controls exist.
- Documentation matches the shipped implementation.
- No secrets, test artefacts or unintended files are included.
- Release / deployment process has been rehearsed.
- Known limitations are documented.

### 14.2 Handover package

Include:
- Product and architecture overview.
- Repository setup and local run commands.
- Environment variable reference (names only, no secret values).
- Build / test / lint / typecheck commands.
- Deployment and rollback runbook.
- Database migration / backup / restore instructions.
- Operational dashboards and alerts.
- Known issues and limitations.
- Dependency and license summary where relevant.
- Final tracker and test evidence.
- Release notes and next roadmap.

### 14.3 Project closure

Record final state:
- Release / commit / tag.
- Deployment environment and date.
- Test summary with evidence.
- Security / operational sign-off.
- Known risks accepted.
- Deferred work.
- Owners and maintenance expectations.

---

## 15. Quality bar — reject and rewrite weak plans

A blueprint is not acceptable if it:

- Is only a list of generic milestones.
- Has a phase count that is not justified by the job — phases invented to hit a number, or real work squeezed into vague phases to stay under one.
- Uses vague tasks such as “build backend” or “add authentication.”
- Omits exact paths, contracts or test commands when they can be determined.
- Assumes a tech stack without inspecting constraints.
- Invents versions, APIs, hardware or environment requirements.
- Omits edge cases and error states.
- Omits test scripts or expected assertions.
- Has no dependency graph or phase prerequisites.
- Has no human intervention gates.
- Has no execution / test trackers.
- Has no Cursor orchestrator when Cursor autonomy is requested.
- Allows the agent to mark work complete without test evidence.
- Treats chat history as the persistent source of truth.
- Has no change-control or context-reset procedure.
- Confuses planned features with implemented features.
- Fails to document what is unknown.

### 15.1 Blueprint review scorecard

Before presenting the plan, check:

- [ ] Deep audit completed or limitations explicitly stated.
- [ ] Requirements register and scope baseline exist.
- [ ] Architecture and ADRs are documented.
- [ ] Phase count justified and granular.
- [ ] Every phase includes all mandatory anatomy sections.
- [ ] Exact file targets and implementation order are present.
- [ ] Dependencies and critical path are mapped.
- [ ] Test scripts, commands and assertions are specified.
- [ ] Structural / boundary checks are included where relevant.
- [ ] Human interventions are explicit and gated.
- [ ] Trackers are complete and consistent.
- [ ] Cursor rule is included when requested.
- [ ] Security, privacy, operations and rollback are addressed.
- [ ] Requirements trace to phases and tests.
- [ ] No invented facts or silent assumptions remain.
- [ ] Handover and production readiness are covered.

---

## 16. Standard deliverable checklist

For a full blueprint, deliver at minimum:

1. `README.md`
2. `REQUIREMENTS.md`
3. `AUDIT_REPORT.md` (existing repo) or `BRIEF_AUDIT.md` (greenfield)
4. `ARCHITECTURE.md`
5. `RISK_REGISTER.md`
6. `DECISION_LOG.md`
7. `DEPENDENCY_MAP.md`
8. `EXECUTION_TRACKER.md`
9. `TEST_TRACKER.md`
10. `CHANGELOG.md`
11. `phases/PHASE_01_<slug>.md` through the final phase
12. Verification scripts or exact planned script paths and commands
13. `.cursor/rules/system-test-orchestrator.mdc` when targeting Cursor
14. Evidence directory and phase closure records

If a deliverable cannot yet be generated because audit evidence, a decision or repository access is missing, create an explicit placeholder with status and owner. Never fill the gap with invented content.

---

## 17. The governing execution contract

> Audit what exists. Define what must exist. Make unknowns visible. Break the work into granular, dependency-aware phases. Specify exact implementation targets and runnable tests. Gate human decisions. Execute one phase at a time. Verify and audit before advancing. Persist every state change to disk. Resume from disk, not memory. Never claim completion without evidence.

This contract governs the plan, the agent, the trackers and every handoff.
