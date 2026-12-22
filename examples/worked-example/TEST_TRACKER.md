# Test Tracker — display-name update (example)

> Example data only. Commands are exact; the recorded run is
> illustrative, not a real run.

Plan version: `0.1.0`
Last reconciled: `2026-12-10T16:40:00+05:00` (example)
Test environment baseline: Python 3.12, PostgreSQL 16 (local),
pytest 8 (example).

## Rules

- A result is valid only for the recorded commit and environment.
- Relevant code changes invalidate affected evidence.
- Never report a test as passed unless it was actually executed.
- Record exact commands, exit codes and evidence paths.

## PHASE_01 — Request validation and update service

| Test ID | Category | Script path | Exact command | Fixtures / setup | Expected assertions | Required |
|---|---|---|---|---|---|---|
| P01-UNIT-001 | Unit | `tests/unit/test_display_name_validation.py` | `python -m pytest tests/unit/test_display_name_validation.py -v` | None; pure validation | Valid names pass; empty, whitespace-only, 51-char, and control-character names fail with the named rule | Yes |
| P01-UNIT-002 | Unit | `tests/unit/test_profile_service.py` | `python -m pytest tests/unit/test_profile_service.py -v` | Seeded user `user-1`, display name `Old Name` | Service trims/collapses spaces, persists, returns updated user; missing user raises NotFound; no write on invalid input | Yes |
| P01-LINT-001 | Lint | — | `ruff check app/ tests/` | — | Exit 0, no findings | Yes |
| P01-TYPE-001 | Typecheck | — | `mypy app/` | — | Exit 0, no errors in `app/` | Yes |

Latest run (example):
- Timestamp: `2026-12-10T14:32:00+05:00`
- Commit: `ex7a1b2c`
- Environment: Python 3.12, PostgreSQL 16 local
- Command: `python -m pytest tests/unit/ -v && ruff check app/ tests/ && mypy app/`
- Exit code: `0`
- Result: `PASSED` — P01-UNIT-001: 9 passed; P01-UNIT-002: 5 passed;
  P01-LINT-001: passed; P01-TYPE-001: passed.
- Evidence: `evidence/phase_01/pytest-unit.log` (example path)
- Failures / remediation: None.

## PHASE_02 — HTTP endpoint and documented response

| Test ID | Category | Script path | Exact command | Fixtures / setup | Expected assertions | Required |
|---|---|---|---|---|---|---|
| P02-INT-001 | Integration | `tests/integration/test_profile_update.py` | `python -m pytest tests/integration/test_profile_update.py -v` | Test DB, seeded users `user-1` / `user-2`, valid bearer token for `user-1` | Valid PATCH returns 200 with updated name; fresh GET returns it; invalid name returns 400 with field + rule; no token returns 401 | Yes |
| P02-INT-002 | Integration | `tests/integration/test_profile_update.py` | Same command as P02-INT-001 | Same fixtures | Response body matches `ProfileResponse` shape exactly; no extra fields | Yes |
| P02-LINT-001 | Lint | — | `ruff check app/ tests/` | — | Exit 0 | Yes |
| P02-TYPE-001 | Typecheck | — | `mypy app/` | — | Exit 0 | Yes |

Latest run:
- Timestamp: — (not run yet; Phase 02 is `IN_PROGRESS`)
- Commit: —
- Result: `NOT_RUN`
- Evidence: —
- Failures / remediation: —

## PHASE_03 — Authorization regression and handover

| Test ID | Category | Script path | Exact command | Fixtures / setup | Expected assertions | Required |
|---|---|---|---|---|---|---|
| P03-SEC-001 | Security | `tests/security/test_profile_authorization.py` | `python -m pytest tests/security/test_profile_authorization.py -v` | Seeded users `user-1` / `user-2`, tokens for each, plus no-token case | No token → 401; expired token → 401; body containing `user_id: user-2` → 400 (extra field rejected); `user-1` cannot change `user-2`'s name because no ID is accepted | Yes |
| P03-E2E-001 | End-to-end | `tests/security/test_profile_authorization.py` | Same command as P03-SEC-001 | Full app via `TestClient`, test DB | Full journey: login → PATCH → GET profile → name changed, nothing else changed | Yes |
| P03-LINT-001 | Lint | — | `ruff check app/ tests/` | — | Exit 0 | Yes |

Latest run:
- Timestamp: — (not run yet; Phase 03 is `PENDING`)
- Commit: —
- Result: `NOT_RUN`
- Evidence: —
- Failures / remediation: —

## Re-run rule

A change to `app/schemas/profile.py`, `app/services/profile_service.py`
or `app/routers/profile.py` invalidates the recorded run for every
phase that covers that file, and that phase's tests must be re-run
before it can stay `VERIFIED`.
