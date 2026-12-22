# PHASE_02 — HTTP endpoint and documented response

> Status: `IN_PROGRESS`
> Plan version: `0.1.0`
> Owner / agent: Example agent (example)
> Last updated: `2026-12-10` (example)
> Risk: `LOW`

## 1. Control metadata

- Phase ID: PHASE_02
- Prerequisites: PHASE_01 `VERIFIED`.
- Downstream dependencies: PHASE_03 (regression tests hit this route).
- Requirements covered: FR-001 (criteria 1–3, 5), SEC-001, UX-001.
- Blocking decisions / human gates: None.
- Sessions: 1 (example).
- Target branch / baseline commit: example branch
  `example/profile-display-name`, baseline `ex7a1b2c` (example).

## 2. Objective and scope

### Outcome

`PATCH /api/v1/users/me/profile` works end to end: auth, update,
documented responses.

### Rationale

The service is proven; now it needs exactly one thin, tested way
in. One route, no extra endpoints.

### In scope

Route, auth wiring, error mapping, response schema, integration
tests, OpenAPI description.

### Out of scope

UI, other profile fields, rate limiting, audit trail (OUT-001).

### Success definition

A valid PATCH returns 200 with the updated name; a fresh read
returns it; invalid / unauthenticated requests return the
documented errors.

## 3. Preflight and prerequisites

- [x] Prerequisite phases verified — PHASE_01 `VERIFIED`.
- [x] Baseline inspected — service + schema exist and pass.
- [x] Working tree reviewed; user changes preserved.
- [x] Required environment available — same as Phase 01.
- [ ] Backup / snapshot — not needed; no schema change.

```bash
git status          # clean tree expected
python -m pytest tests/unit/ -q   # Phase 01 tests still pass
```

## 4. Core logic and implementation details

### Exact files and modules

| Action | Path | Details |
|---|---|---|
| CREATE | `app/routers/profile.py` | `PATCH /api/v1/users/me/profile`; `get_current_user` dependency; calls `update_display_name` |
| MODIFY | `app/schemas/profile.py` | Add `ProfileResponse`: `user_id: UUID`, `display_name: str \| None`, `updated_at: datetime` |
| MODIFY | `app/main.py` | `include_router(profile.router, prefix="/api/v1")`; register the 400 handler (P02-T02) |
| CREATE | `tests/integration/test_profile_update.py` | Integration tests P02-INT-001/002 |
| CREATE | `docs/api/profile.md` | One page: route, request, responses, errors |

### Contracts, schemas and signatures

Request: `PATCH /api/v1/users/me/profile`, header
`Authorization: Bearer <token>`, body `UpdateDisplayNameRequest`.
Response 200: `ProfileResponse`. Error body for every 4xx:
`{error: {code, field, message}}` — `field` is `display_name`
for validation errors, `null` otherwise.

| Case | Status | `code` |
|---|---|---|
| Valid update | 200 | — |
| Invalid name | 400 | `VALIDATION_ERROR` |
| No / expired token | 401 | `UNAUTHORIZED` |
| User row deleted | 404 | `NOT_FOUND` |
| Body contains `user_id` or any extra field | 400 | `VALIDATION_ERROR` |

### Data and state transitions

Same as Phase 01, plus: request → auth → service → 200, or
request → auth failure → 401 with no service call.

### Validation and edge cases

Validation rules are Phase 01's, unchanged. Edge cases handled
here: missing body (400), body not an object (400), extra fields
(400, via `extra="forbid"`), token present but user deleted
(404).

### Error handling, retries and idempotency

Service errors map: `ValidationError` → 400,
`NotFound` → 404. No retry. Repeating a PATCH is safe (same
value written again). The custom 400 handler replaces FastAPI's
default 422 for this route — see DEC-002.

### UI / API / event behaviour

No UI, no events. OpenAPI is generated from the route; the
`docs/api/profile.md` page must match it exactly.

### Logging and observability

Log user ID, status code and timestamp per request. Never log
the token, the submitted name, or a rejected value.

## 5. Defined tech stack and dependencies

| Dependency | Version/range | Purpose | Evidence/status |
|---|---|---|---|
| FastAPI | 0.115 | Route, auth dependency, OpenAPI | Example choice |
| Pydantic | 2.x | Request / response schemas | As Phase 01 |
| SQLAlchemy / PostgreSQL | As Phase 01 | Persistence | As Phase 01 |
| pytest + TestClient | 8 | Integration tests | Example choice |

Installation / generation commands: none — no new dependency.

## 6. Architectural deep dive

- Upstream inputs: HTTP request + bearer token.
- Downstream consumers: the Phase 01 service; Phase 03 tests.
- Data flow: route → `get_current_user` → service → row →
  `ProfileResponse`. See `ARCHITECTURE.md`.
- Control flow: auth first, then validation, then write. A 401
  never reaches the service; a 400 never reaches the database.
- Module boundaries: the route knows HTTP and auth; it knows
  nothing about SQL. The service knows nothing about HTTP.
- Contracts produced/consumed: `ProfileResponse`; the error
  body shape above.
- Failure propagation and recovery: service exceptions map to
  HTTP codes (table above); database failure → 500, transaction
  rolled back.
- Compatibility implications: new route only; no existing route
  changes.

## 7. Hardware and environment requirements

- OS / runtime, CPU / RAM / GPU, device / browser: as Phase 01 —
  not applicable beyond the example dev machine.
- Local services: PostgreSQL 16 on `localhost:5432` (example).
- Ports: `5432` (database); `8000` (example dev server, `uvicorn`).
- Environment variable names (never values): `DATABASE_URL`.
- Credentials / dashboard setup: not applicable.
- Network / firewall: localhost only.

## 8. Ambiguity flags and human intervention

| ID | Unknown / decision / action | Impact | Owner | Blocks | Evidence to unblock | Status |
|---|---|---|---|---|---|---|
| DEC-002 | 400 or FastAPI's default 422 for validation errors? | Decides the error contract clients code against | Example tech lead | P02-T02 | Written decision | Resolved: 400, documented |
| HI-002 | None open | — | — | — | — | — |

### Human intervention blocks

None open.

## 9. Ordered implementation tasks

| Task ID | Action | Exact paths | Dependencies | Expected output | Evidence |
|---|---|---|---|---|---|
| P02-T01 | Add `ProfileResponse`; create the route calling the Phase 01 service | `app/schemas/profile.py`, `app/routers/profile.py` | PHASE_01 | Working route (untested) | File |
| P02-T02 | Register the custom 400 handler; wire the router in `main.py` | `app/main.py` | P02-T01 | 400s in the documented shape, no 422s | Manual curl (example) |
| P02-T03 | Write integration tests | `tests/integration/test_profile_update.py` | P02-T01 | P02-INT-001/002 | Test run log |
| P02-T04 | Write `docs/api/profile.md` to match the route exactly | `docs/api/profile.md` | P02-T02 | One accurate page | File |
| P02-T05 | Run lint + typecheck; update trackers | `app/`, `tests/` | P02-T03 | Exit 0 for both | Command output |

## 10. Test script specifications

| Test ID | Category | Script path | Exact command | Fixtures | Assertions | Required |
|---|---|---|---|---|---|---|
| P02-INT-001 | Integration | `tests/integration/test_profile_update.py` | `python -m pytest tests/integration/test_profile_update.py -v` | Test DB, users `user-1`/`user-2`, token for `user-1` | Valid PATCH → 200 + updated name; fresh GET → same name; invalid name → 400 with field + rule; no token → 401 | Yes |
| P02-INT-002 | Integration | Same file | `python -m pytest tests/integration/test_profile_update.py -v` | Same fixtures | Response body matches `ProfileResponse` exactly; no extra fields | Yes |
| P02-LINT-001 | Lint | — | `ruff check app/ tests/` | — | Exit 0 | Yes |
| P02-TYPE-001 | Typecheck | — | `mypy app/` | — | Exit 0 | Yes |

## 11. Security, privacy and quality audit

- Threat / trust-boundary changes: the client → API boundary is
  now live for this route; the service was already inside it.
- Authentication / authorization: `get_current_user` runs before
  any validation or write; the user ID comes from the token only.
- Input validation / output encoding: schema validation at the
  boundary; response is a typed model, not a raw dict.
- Secrets / sensitive data: token is never logged; names are
  never logged.
- Tenant isolation: not applicable — single-tenant example.
- Dependency / supply-chain: no new dependency.
- Logging / privacy: user ID + status + timestamp only.
- Structural / monorepo boundaries: router imports the service,
  never SQLAlchemy models directly for writes.
- Findings and remediation: none yet — audit runs at phase end.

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

1. Valid PATCH returns 200 and a fresh read returns the new name.
2. Invalid name returns 400 with field + rule; no token returns 401.
3. `ruff check` and `mypy` exit 0.

## 13. Rollback and recovery

- Code rollback: revert the Phase 02 commit; the Phase 01
  service stays (it is unreachable over HTTP without the route).
- Data rollback / forward fix: no migration; a wrong name is
  corrected by re-submitting the previous name.
- Backup: not applicable.
- Feature flag / staged rollout: not applicable — see
  `ARCHITECTURE.md` (no flag by decision).
- Irreversible operations: none.
- Recovery owner: example tech lead.

## 14. Documentation and handoff

- Documents to update: `EXECUTION_TRACKER.md`,
  `TEST_TRACKER.md`; new: `docs/api/profile.md`.
- Operational notes: none — no deployment step in this phase.
- Known limitations: no rate limiting (see `ARCHITECTURE.md`);
  NFR-001 unmeasured.
- Next phase inputs: the live route, `ProfileResponse`, and the
  integration tests.

## 15. Phase closure report

- Implemented: — (phase in progress; example state at
  `2026-12-10T16:40:00+05:00`: P02-T01 and P02-T02 done,
  P02-T03 in progress).
- Files changed: `app/routers/profile.py`, `app/main.py`
  (example, uncommitted).
- Commands run: `python -m pytest tests/unit/ -q` (baseline,
  passed — example).
- Test results and evidence: P02-INT-001/002 not run yet.
- Audit findings / fixes: none yet.
- Human decisions / sign-offs: DEC-002 (400, not 422).
- Deviations: none.
- Remaining risks: none known; error-shape drift between route
  and `docs/api/profile.md` — caught by P02-INT-002.
- Commit / PR: — (no Phase 02 commit yet in this example).
- Next eligible phase: PHASE_03, once this phase is `VERIFIED`.
