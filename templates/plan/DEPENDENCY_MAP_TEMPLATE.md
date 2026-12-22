# DEPENDENCY_MAP

Plan version: `0.1.0`  
Project:  
Last updated:

## Rules
- Resolve sequencing before approval. Do not allow circular dependencies.
- Do not allow parallel agents to modify the same files or shared contracts without explicit coordination.
- A change that invalidates completed work must update this map and mark impacted phases `REOPENED`.

## Phase dependencies
One row per phase. Hard prerequisites first; a phase must not start until its prerequisites are `VERIFIED` or explicitly deferred by an approved decision.

| Phase | Title | Prerequisites | Downstream consumers | Parallelizable with | File / contract ownership | Human gate |
|---|---|---|---|---|---|---|
| PHASE_01 | | — | | | | None |

## Module dependencies
One row per module or package. Record the direction of each dependency — what it depends on, and what depends on it.

| Module / package | Depends on | Used by | Boundary / allowed imports |
|---|---|---|---|
| | | | |

## Dependency graph
Draw the phase dependency map as a Mermaid diagram or a table. The diagram and the table above must agree.

```mermaid
flowchart TD
```

## Critical path
- 

## Parallelizable work
- Work that may run in parallel, with its file and contract ownership stated above. Work that shares files or shared contracts is not parallelizable without explicit coordination.

## External dependencies
Dependencies outside the repository: third-party services, accounts, hardware, approvals.

| Dependency | Type | Required by | Owner | Status |
|---|---|---|---|---|
| | | | | |

## Human approval gates
Gates that order the work, with the phase each one blocks. Detail each gate as an `HI-###` record in the phase file and in `EXECUTION_TRACKER.md`.

| Gate | Required action | Blocks | Owner | Status |
|---|---|---|---|---|
| | | | | |

## Migration and release ordering
- 
