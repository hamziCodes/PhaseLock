# PHASE_XX — <Phase Title>

> Status: `PENDING`  
> Plan version: `0.1.0`  
> Owner / agent: `<owner>`  
> Last updated: `YYYY-MM-DD`  
> Risk: `LOW | MEDIUM | HIGH | CRITICAL`  
> Batch: `<1 for a small/medium job, or the rolling batch number for a large job>`  
> Mode: `Full | Lite` — in Lite mode the short sections may be one line, with a reason (workflow §6.5).

## 1. Control metadata
- Phase ID:
- Prerequisites:
- Downstream dependencies:
- Requirements covered:
- Blocking decisions / human gates:
- Target branch / baseline commit:
- Sessions (optional):

## 2. Objective and scope
### Outcome
### Rationale
### In scope
### Out of scope
### Success definition

## 3. Preflight and prerequisites
- [ ] Prerequisite phases verified
- [ ] Baseline inspected
- [ ] Working tree reviewed; user changes preserved
- [ ] Required environment available
- [ ] Backup / snapshot completed if needed

Commands and expected starting state:

## 4. Core logic and implementation details
### Exact files and modules
| Action | Path | Details |
|---|---|---|
| CREATE / MODIFY / DELETE | `path/to/file` | Exact responsibility |

### Contracts, schemas and signatures
### Data and state transitions
### Validation and edge cases
### Error handling, retries and idempotency
### UI / API / event behaviour
### Logging and observability

## 5. Defined tech stack and dependencies
| Dependency | Version/range | Purpose | Evidence/status |
|---|---|---|---|

Installation / generation commands:

## 6. Architectural deep dive
- Upstream inputs:
- Downstream consumers:
- Data flow:
- Control flow:
- Module boundaries:
- Contracts produced/consumed:
- Failure propagation and recovery:
- Compatibility implications:

Diagram / sequence:

## 7. Hardware and environment requirements
- OS / runtime:
- CPU / RAM / GPU:
- Device / browser / simulator:
- Local services:
- Ports:
- Environment variable names (never values):
- Credentials / dashboard setup:
- Network / firewall:

## 8. Ambiguity flags and human intervention
| ID | Unknown / decision / action | Impact | Owner | Blocks | Evidence to unblock | Status |
|---|---|---|---|---|---|---|

### Human intervention blocks
```markdown
### HI-XX — <title>
Status: BLOCKED_HUMAN
Required from:
Estimated human minutes:
Latest useful date:
Exact action:
Why required:
Options / trade-offs:
What is blocked:
Safe independent work:
Evidence required to unblock:
Approval / date:
```

## 9. Ordered implementation tasks
| Task ID | Action | Exact paths | Dependencies | Expected output | Evidence |
|---|---|---|---|---|---|
| PXX-T01 | | | | | |

## 10. Test script specifications
| Test ID | Category | Script path | Exact command | Fixtures | Assertions | Required |
|---|---|---|---|---|---|---|

Include applicable unit, integration, contract, E2E, migration, security, performance, accessibility, build, lint, typecheck and structural tests.

## 11. Security, privacy and quality audit
- Threat / trust-boundary changes:
- Authentication / authorization:
- Input validation / output encoding:
- Secrets / sensitive data:
- Tenant isolation:
- Dependency / supply-chain:
- Logging / privacy:
- Structural / monorepo boundaries:
- Findings and remediation:

## 12. Acceptance criteria and exit gate
- [ ] All approved tasks complete
- [ ] Required tests pass on the target commit
- [ ] Build / lint / typecheck pass where applicable
- [ ] Structural / boundary checks pass where applicable
- [ ] Security / privacy audit complete
- [ ] No unresolved blocker for this phase
- [ ] Documentation updated
- [ ] Trackers updated with evidence
- [ ] Human sign-offs recorded

Binary acceptance criteria:
1.
2.

## 13. Rollback and recovery
- Code rollback:
- Data rollback / forward fix:
- Backup:
- Feature flag / staged rollout:
- Irreversible operations:
- Recovery owner:

## 14. Documentation and handoff
- Documents to update:
- Operational notes:
- Known limitations:
- Next phase inputs:

## 15. Phase closure report
- Implemented:
- Files changed:
- Commands run:
- Test results and evidence:
- Audit findings / fixes:
- Human decisions / sign-offs:
- Deviations:
- Remaining risks:
- Commit / PR:
- Next eligible phase:
