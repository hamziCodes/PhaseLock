# TEST_TRACKER

Plan version: `0.1.0`  
Last reconciled:  
Test environment baseline:

## Rules
- A result is valid only for the recorded commit and environment.
- Relevant code changes invalidate affected evidence.
- Never report a test as passed unless it was actually executed.
- Record exact commands, exit codes and evidence paths.

## PHASE_01 — <title>

| Test ID | Category | Script path | Exact command | Fixtures / setup | Expected assertions | Required |
|---|---|---|---|---|---|---|
| P01-UNIT-001 | Unit | | | | | Yes |

Latest run — record one per test, not one per phase:
- Test ID:
- Timestamp:
- Commit:
- Environment:
- Command:
- Exit code:
- Result: `NOT_RUN`
- Evidence / log:
- Failure summary:
- Remediation / issue:

Repeat this section for every phase. A test that passes for one commit is not proof for a later one — re-run after relevant changes and record the new run.
