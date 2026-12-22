# Project Plan

This directory is the disk-first source of truth for this project's planning and execution.

## Read first
1. `EXECUTION_TRACKER.md`
2. `TEST_TRACKER.md`
3. `REQUIREMENTS.md`
4. `ARCHITECTURE.md`
5. Current phase in `phases/`

## Plan structure
- `phases/` — atomic implementation specifications.
- `EXECUTION_TRACKER.md` — authoritative phase state and approvals.
- `TEST_TRACKER.md` — test commands and evidence.
- `REQUIREMENTS.md` — requirement IDs and traceability.
- `ARCHITECTURE.md` — current approved system architecture.
- `DECISION_LOG.md` — unresolved and accepted decisions.
- `RISK_REGISTER.md` — risks, owners and mitigations.
- `DEPENDENCY_MAP.md` — phase and module dependencies.
- `CHANGELOG.md` — plan changes.

## Plan metadata
- Commit author:
- Co-author / tool-attribution lines: allowed / not allowed
- Commit message convention:
- Token / session budget:
- Cut order if the budget runs out (first dropped first):

## Execution contract
Implement → Verify → Audit → Update both trackers → Advance.

No phase becomes `VERIFIED` without passing required tests, audits, acceptance criteria and human gates with evidence.

## Resumption
After any context reset, read this file and both trackers before acting. Reconcile them with actual repository and test evidence.
