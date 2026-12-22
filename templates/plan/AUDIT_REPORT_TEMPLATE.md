# AUDIT_REPORT

Plan version: `0.1.0`  
Project:  
Mode: `A — Existing repository | B — Greenfield | C — Existing system plus new product / major feature | D — Research / architecture-only | E — Recovery / continuation`  
Repository:  
Branch / commit audited:  
Date:  
Auditor:

## Rules
- Inspect the actual codebase, documentation, blueprint files and constraints before mapping implementation phases. Do not plan from the README or a few top-level files alone.
- Record exact commands, exit codes, relevant output, date/time and commit hash. If a command cannot be run, state why. Never fabricate a passing baseline.
- Never print secret values.
- For greenfield work, replace repository inspection with a documented brief / constraints audit, label architecture as proposed until approved, and use `BRIEF_AUDIT.md` instead of this report where the plan calls for it.

## Repository inventory
Inspect and record each item. Use the repository's actual tooling — do not assume a package manager, build tool or runtime without evidence.

| Area | What exists and where | Evidence |
|---|---|---|
| Repository root, workspace layout and package boundaries | | |
| Applications, services, packages, libraries and shared modules | | |
| Entry points, bootstrapping and runtime lifecycle | | |
| Build system, package manager, lockfiles and scripts | | |
| Language versions, frameworks and dependency versions | | |
| Environment configuration and secret handling | | |
| Database schemas, migrations, seeds and data ownership | | |
| API definitions, routes, contracts, events and webhooks | | |
| Authentication, authorization, tenancy and identity boundaries | | |
| Frontend routes, screens, state management and design system | | |
| Background jobs, queues, schedulers and workers | | |
| File storage, cache, search and external integrations | | |
| Infrastructure, containers, CI/CD and deployment manifests | | |
| Logging, metrics, tracing, alerts and health checks | | |
| Unit, integration, end-to-end, contract, security and load tests | | |
| Linting, formatting, type checking and static analysis | | |
| Existing architecture documents, ADRs, product specs and plans | | |
| Generated files, vendored code and code-generation workflows | | |

## Outside-repo reliance

Every other repository this work depends on. Write `None` if there is none.

| Repository | Branch | Commit | Permission (read/write) | What is relied on |
|---|---|---|---|---|
| | | | | |

## Baseline commands and evidence

| Command | Purpose | Exit code | Result / relevant output | Date / time | Commit |
|---|---|---|---|---|---|
| `git status` | Current branch and working-tree state | | | | |
| | Repository tree / package inventory | | | | |
| | Dependency installation status (do not modify lockfiles casually) | | | | |
| | Existing lint, typecheck, build and test commands | | | | |
| | Existing structural / boundary checks | | | | |
| | Local service and environment availability | | | | |

## Architecture map
Summarise here and keep the full map in `ARCHITECTURE.md`: system context, container/service diagram, module and package dependency map, runtime and deployment topology, data flow and ownership, trust boundaries and threat surfaces, integration contracts, state transitions for critical workflows, and failure modes and recovery paths.

## Baseline findings
Classify each finding as `CRITICAL`, `HIGH`, `MEDIUM`, `LOW` or `INFO`, with rationale. Do not overstate unverified vulnerabilities.

| ID | Finding | Area | Severity | Evidence | Closing phase |
|---|---|---|---|---|---|
| F-001 | | | | | |

### What exists and where
- 

### What works and evidence
- 

### What is incomplete or broken
- 

### Existing test coverage and gaps
- 

### Dependency and version concerns
- 

### Security / privacy observations
- 

### Architecture and boundary violations
- 

### Technical debt that affects planned work
- 

### Environment and hardware constraints
- 

### Unknowns and decisions required
- 

### Recommended remediation order
1. 

## Audit exit gate
Do not begin detailed phase authoring until every item below is met or its limitation is explicitly recorded.

- [ ] Repository scope and major modules are mapped.
- [ ] Baseline build/test status is recorded, or limitations are explicit.
- [ ] Existing architecture and data flow are understood sufficiently.
- [ ] Major risks, blockers and unknowns are listed.
- [ ] Requirements can be traced to implementation areas.
- [ ] The user has approved material architecture decisions.
