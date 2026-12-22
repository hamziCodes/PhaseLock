# ARCHITECTURE

Plan version: `0.1.0`  
Project:  
Status: `PROPOSED | ACCEPTED`  
Last updated:

## Rules
- This document describes the intended architecture to the level needed to sequence implementation safely.
- For greenfield work, mark all architecture choices not approved by the user as proposed until approved.
- Keep diagrams consistent with inspected code, not aspirational architecture. Mark repository-dependent details as pending audit where the audit has not happened.
- Do not bury significant architectural choices in a phase file or chat — record them as ADRs.

## Architecture map
Produce one diagram per item below where it applies. Use Mermaid diagrams where useful.

### System context diagram
```mermaid
flowchart TD
```

### Container / service diagram
```mermaid
flowchart TD
```

### Module and package dependency map
- 

### Runtime and deployment topology
- 

### Data flow and ownership
- 

### Trust boundaries and threat surfaces
- 

### Integration contracts
- 

### State transitions for critical workflows
- 

### Failure modes and recovery paths
- 

## Required design areas
Include only areas relevant to the project. Mark an important non-applicable area `N/A` with a reason — do not silently omit it.

| Design area | Decision / detail | Status | ADR |
|---|---|---|---|
| System boundaries and module responsibilities | | | |
| Technology stack, supported versions and rationale | | | |
| Runtime topology and deployment environments | | | |
| API style and versioning policy | | | |
| Data model, ownership, constraints and lifecycle | | | |
| Authentication and authorization model | | | |
| Tenant isolation and permission matrix | | | |
| Error model and retry/idempotency strategy | | | |
| Caching, queues, concurrency and consistency | | | |
| File/object storage and retention | | | |
| Observability and audit logging | | | |
| Configuration and secret management | | | |
| Offline / sync / conflict strategy | | | |
| AI model, prompt, evaluation and fallback strategy | | | |
| Performance, scale and capacity assumptions | | | |
| Backup, restore and disaster recovery | | | |
| Migration and backward compatibility | | | |
| Accessibility, internationalization and localization | | | |
| Release, feature flags and rollback | | | |

## Technology and dependency policy
One row per significant dependency. Do not invent package versions — verify them from project files or authoritative package documentation, and mark an unknown version `UNCONFIRMED` with a resolution task.

| Dependency | Version / range | Purpose | Owning module | Runtime / dev | License / maintenance / security | Compatibility constraints | Installation / lockfile command | Replacement / upgrade considerations |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
