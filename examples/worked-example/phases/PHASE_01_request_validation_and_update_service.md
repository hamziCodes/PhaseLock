# PHASE_01 — Request validation and update service

> Status: `VERIFIED`
> Plan version: `0.1.0`
> Owner / agent: Example agent (example)
> Last updated: `2026-12-10` (example)
> Risk: `LOW`

## 1. Control metadata

- Phase ID: PHASE_01
- Prerequisites: None. First phase.
- Downstream dependencies: PHASE_02 (route calls the service),
  PHASE_03 (regression tests exercise the service).
- Requirements covered: FR-001 (criteria 1, 2), SEC-002,
  DATA-001, CON-001.
- Blocking decisions / human gates: None.
- Sessions: 1 (example).
- Target branch / baseline commit: example branch
  `example/profile-display-name`, baseline `ex7a1b2c` (example).

## 2. Objective and scope

### Outcome

A validated, tested service function updates a user's display name
in the database, with no HTTP layer yet.

### Rationale

Validation and persistence are the risky core; the route is thin
wiring. Building the core first means Phase 02 cannot ship an
endpoint that writes unvalidated data.

### In scope

Request schema, validation rules, the update service, unit tests,
lint and typecheck.

### Out of scope

HTTP route, OpenAPI docs, UI, migration, rate limiting, audit
trail (see OUT-001).

### Success definition

`update_display_name` accepts only valid names, persists the
normalised value, and every required test passes on the recorded
commit.

## 3. Preflight and prerequisites

- [x] Prerequisite phases verified — none; first phase.
- [x] Baseline inspected — example baseline: `users.display_name
  VARCHAR(50) NULL` exists (CON-001). First task re-confirms it.
- [x] Working tree reviewed; user changes preserved.
- [x] Required environment available — Python 3.12, PostgreSQL 16
  local (example).
- [ ] Backup / snapshot completed if needed — not needed; no
  schema change and no production data in this example.

Commands and expected starting state:

```bash
git status          # clean tree expected
python -m pytest tests/unit/ -q   # baseline: no profile tests yet, 0 collected for this feature
```

## 4. Core logic and implementation details

### Exact files and modules

| Action | Path | Details |
|---|---|---|
| CREATE | `app/schemas/profile.py` | `UpdateDisplayNameRequest`: Pydantic model, one field `display_name: str`, `extra="forbid"` |
| CREATE | `app/services/profile_service.py` | `update_display_name(db: Session, user_id: UUID, display_name: str) -> User` |
| CREATE | `tests/unit/test_display_name_validation.py` | Schema tests, 9 cases |
| CREATE | `tests/unit/test_profile_service.py` | Service tests, 5 cases |
| MODIFY | — (none) | No model change: the column already exists |

### Contracts, schemas and signatures

```python
class UpdateDisplayNameRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    display_name: str = Field(min_length=1, max_length=50)
```

Normalisation, applied in the schema validator and re-applied in
the service: strip leading/trailing whitespace, collapse
consecutive internal spaces to one, then re-check length 1–50.

### Data and state transitions

`pending` (no row change) → validated → row updated
(`display_name`, `updated_at`) → committed → `User` returned.
On any validation failure: no write, `ValidationError` raised.

### Validation and edge cases

Allowed characters: letters, digits, space, hyphen, underscore,
full stop, apostrophe. Rejected: empty string, whitespace-only,
longer than 50 characters after trimming, control characters,
`<`, `>`, `&`, `"`, backslash. Names are not unique — two users
may share one. Case is preserved.

### Error handling, retries and idempotency

`ValidationError` for invalid input; `NotFound` when the user row
does not exist. No retry: a single-row write either commits or
rolls back. Repeating the same update is safe — it writes the
same value again.

### UI / API / event behaviour

Not applicable — no HTTP or UI in this phase. The service is
called directly by tests.

### Logging and observability

Log one line per successful update: user ID and timestamp only.
Never log the submitted or stored display name, and never log a
rejected value.

## 5. Defined tech stack and dependencies

| Dependency | Version/range | Purpose | Evidence/status |
|---|---|---|---|
| Python | 3.12 | Runtime | Example choice |
| Pydantic | 2.x | Schema validation | Example choice |
| SQLAlchemy | 2.0 | ORM, `Session` | Example choice |
| PostgreSQL | 16 | `users` table | Example choice |
| pytest | 8 | Unit tests | Example choice |

Installation / generation commands: none — all dependencies
already exist in the example baseline. If a version is missing in
a real project, mark it `UNCONFIRMED` and add a resolution task;
do not invent it.

## 6. Architectural deep dive

- Upstream inputs: a raw display-name string and an authenticated
  `user_id` (from the future route; in this phase, from tests).
- Downstream consumers: PHASE_02 route, PHASE_03 regression tests.
- Data flow: string → schema validation → normalised string →
  service re-validation → `users` row by primary key → commit.
- Control flow: validate → load user → set fields → commit →
  return. Any failure before commit leaves the row untouched.
- Module boundaries: schema knows validation rules; service
  knows persistence; neither knows HTTP.
- Contracts produced/consumed: `UpdateDisplayNameRequest`,
  `User` model. No new contract.
- Failure propagation and recovery: `ValidationError` /
  `NotFound` propagate to the caller; the transaction rolls back.
- Compatibility implications: none — no existing behaviour
  changes; no other code writes `display_name` yet.

Diagram / sequence: see `ARCHITECTURE.md`, "Data flow".

## 7. Hardware and environment requirements

- OS / runtime: any OS running Python 3.12 and PostgreSQL 16
  (example). No GPU, no device, no browser.
- CPU / RAM / GPU: not applicable — a single-row write; no
  requirement beyond the example dev machine.
- Device / browser / simulator: not applicable.
- Local services: PostgreSQL 16 on `localhost:5432` (example).
- Ports: `5432` (database only).
- Environment variable names (never values): `DATABASE_URL`
  (connection string, name only).
- Credentials / dashboard setup: not applicable — local dev
  database only; no third-party account.
- Network / firewall: not applicable — localhost only.

## 8. Ambiguity flags and human intervention

| ID | Unknown / decision / action | Impact | Owner | Blocks | Evidence to unblock | Status |
|---|---|---|---|---|---|---|
| DEC-001 | Are display names unique? | Decides whether a uniqueness check is needed | Example product owner | P01-T03 | Written decision | Resolved: not unique |
| HI-001 | Confirm `users.display_name` exists before writing code | If the column is missing, CON-001 is false and the plan re-opens | Example tech lead | P01-T02 | `\d users` output (example) | Resolved in P01-T01 (example) |

### Human intervention blocks

None open. Both items above were resolved before implementation
in this example; they are kept here so a reader can see what a
resolved gate looks like.

## 9. Ordered implementation tasks

| Task ID | Action | Exact paths | Dependencies | Expected output | Evidence |
|---|---|---|---|---|---|
| P01-T01 | Confirm `users.display_name VARCHAR(50) NULL` exists; stop and re-open the plan if it does not | Database (read-only check) | — | Confirmation note in the closure report | `\d users` output |
| P01-T02 | Create the request schema with validation + normalisation | `app/schemas/profile.py` | P01-T01 | `UpdateDisplayNameRequest` | File + P01-UNIT-001 |
| P01-T03 | Create the update service (load, re-validate, set, commit) | `app/services/profile_service.py` | P01-T02 | `update_display_name` | File + P01-UNIT-002 |
| P01-T04 | Write unit tests for schema and service | `tests/unit/test_display_name_validation.py`, `tests/unit/test_profile_service.py` | P01-T02, P01-T03 | 14 tests | Test run log |
| P01-T05 | Run lint + typecheck, fix findings, update trackers | `app/`, `tests/` | P01-T04 | Exit 0 for both | Command output |

## 10. Test script specifications

| Test ID | Category | Script path | Exact command | Fixtures | Assertions | Required |
|---|---|---|---|---|---|---|
| P01-UNIT-001 | Unit | `tests/unit/test_display_name_validation.py` | `python -m pytest tests/unit/test_display_name_validation.py -v` | None | 9 cases: valid names pass; empty, whitespace-only, 51-char, control-char and `<`-containing names fail with the named rule | Yes |
| P01-UNIT-002 | Unit | `tests/unit/test_profile_service.py` | `python -m pytest tests/unit/test_profile_service.py -v` | Seeded user `user-1`, name `Old Name` | Trim/collapse applied; value persisted and returned; missing user raises NotFound; invalid input writes nothing | Yes |
| P01-LINT-001 | Lint | — | `ruff check app/ tests/` | — | Exit 0 | Yes |
| P01-TYPE-001 | Typecheck | — | `mypy app/` | — | Exit 0 | Yes |

## 11. Security, privacy and quality audit

- Threat / trust-boundary changes: none — no new boundary; the
  service trusts only validated input and an authenticated ID.
- Authentication / authorization: not applicable in this phase —
  the service receives an already-authenticated `user_id`; the
  route enforces it in Phase 02 and Phase 03 tests it.
- Input validation / output encoding: validation in schema and
  service; rejected values never persisted or logged.
- Secrets / sensitive data: none handled; `DATABASE_URL` is a
  name only, never a value.
- Tenant isolation: not applicable — single-tenant example.
- Dependency / supply-chain: no new dependency added.
- Logging / privacy: user ID + timestamp only; no names logged.
- Structural / monorepo boundaries: schema and service do not
  import HTTP code.
- Findings and remediation: none (example).

## 12. Acceptance criteria and exit gate

- [x] All approved tasks complete
- [x] Required tests pass on the target commit
- [x] Build / lint / typecheck pass where applicable
- [x] Structural / boundary checks pass where applicable
- [x] Security / privacy audit complete
- [x] No unresolved blocker for this phase
- [x] Documentation updated
- [x] Trackers updated with evidence
- [x] Human sign-offs recorded

Binary acceptance criteria:

1. `update_display_name` persists a valid normalised name and
   returns it. Evidence: P01-UNIT-002 passed.
2. Every invalid name in P01-UNIT-001 is rejected with no write.
   Evidence: P01-UNIT-001 passed.
3. `ruff check` and `mypy` exit 0. Evidence: command output in
   the closure report.

## 13. Rollback and recovery

- Code rollback: revert commit `ex7a1b2c` (example); no other
  code depends on the service yet.
- Data rollback / forward fix: no migration, so no data rollback
  is needed. A wrongly written name is corrected by submitting
  the previous name again — the service itself is the fix.
- Backup: not applicable — no schema change, no production data.
- Feature flag / staged rollout: not applicable — the service is
  not reachable over HTTP until Phase 02.
- Irreversible operations: none.
- Recovery owner: example tech lead.

## 14. Documentation and handoff

- Documents to update: `EXECUTION_TRACKER.md`,
  `TEST_TRACKER.md` (done); `ARCHITECTURE.md` unchanged.
- Operational notes: none — nothing is deployed in this phase.
- Known limitations: validation rules live in two places
  (schema + service) by design; see ADR-001.
- Next phase inputs: `app/schemas/profile.py`,
  `app/services/profile_service.py`, and the passing tests above.

## 15. Phase closure report

- Implemented: schema, service, 14 unit tests.
- Files changed: `app/schemas/profile.py` (created),
  `app/services/profile_service.py` (created),
  `tests/unit/test_display_name_validation.py` (created),
  `tests/unit/test_profile_service.py` (created).
- Commands run: `python -m pytest tests/unit/ -v`,
  `ruff check app/ tests/`, `mypy app/`.
- Test results and evidence: 14 passed, 0 failed, exit 0;
  `evidence/phase_01/pytest-unit.log` (example).
- Audit findings / fixes: none.
- Human decisions / sign-offs: DEC-001 (names not unique),
  example product owner.
- Deviations: none.
- Remaining risks: schema/service rule drift — mitigated by
  testing the same cases in both layers (ADR-001).
- Commit / PR: `ex7a1b2c` (example).
- Next eligible phase: PHASE_02.
