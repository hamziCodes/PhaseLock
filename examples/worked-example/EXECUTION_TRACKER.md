# Execution Tracker — display-name update (example)

> Example data only. Dates, commits and log paths are illustrative.

Plan version: `0.1.0`
Current branch: `example/profile-display-name` (example)
Current commit: `ex9f2c1a` (example — Phase 02 work in progress)
Last reconciled: `2026-12-10T16:40:00+05:00` (example)
Current phase: `PHASE_02`
Overall status: `IN_PROGRESS`

## Status vocabulary

`PENDING` · `IN_PROGRESS` · `BLOCKED_HUMAN` · `BLOCKED_TECHNICAL` ·
`READY_FOR_VERIFICATION` · `VERIFIED` · `REOPENED` · `DEFERRED`

## Phase status

| Phase | Title | Status | Prerequisites | Requirements covered | Current task | Tests | Audit | Human gate | Evidence | Updated |
|---|---|---|---|---|---|---|---|---|---|---|
| PHASE_01 | Request validation and update service | VERIFIED | — | FR-001, SEC-002, DATA-001, CON-001 | — (closed) | 14 passed, 0 failed | Passed, 0 findings | None | `evidence/phase_01/pytest-unit.log`, commit `ex7a1b2c` (example) | 2026-12-10 (example) |
| PHASE_02 | HTTP endpoint and documented response | IN_PROGRESS | PHASE_01 VERIFIED | FR-001, SEC-001, UX-001 | P02-T03 integration tests | Not run | Not run | None | — | 2026-12-10 (example) |
| PHASE_03 | Authorization regression and handover | PENDING | PHASE_02 VERIFIED | FR-001, SEC-001, NFR-001 | — | Not run | Not run | None | — | 2026-12-10 (example) |

Note: the "Requirements covered" column is not in the framework's
tracker template — workflow §8.2 requires the field, so this
example adds it. See `README.md`, "Template gaps".

## Active human interventions

| ID | Required action | Owner | Minutes | Latest useful date | Blocks | Status | Evidence |
|---|---|---|---|---|---|---|---|
| — | None. No credentials, dashboard setup, destructive action or release decision is outstanding in this mini-plan. | — | — | — | — | — | — |

## Blockers

| ID | Description | Owner | Affected phases | Next action | Status |
|---|---|---|---|---|---|
| — | None open. | — | — | — | — |

## Decisions and approvals

| ID | Decision | Approver | Date | Reference |
|---|---|---|---|---|
| DEC-001 | Display names are not unique; stored trimmed with single spaces, case preserved. | Example product owner | 2026-12-09 (example) | `docs/adr/ADR-001-*.md`, `REQUIREMENTS.md` DATA-001 |
| DEC-002 | Validation errors return HTTP 400 with a documented body, not FastAPI's default 422. | Example tech lead | 2026-12-09 (example) | `docs/adr/ADR-001-*.md` |

## Phase sign-off

- [x] Plan baseline approved (example)
- [x] Architecture baseline approved (example)
- [x] Requirements baseline approved (example)
- [ ] Each phase closure independently evidenced (Phase 01 done; 02–03 open)
- [ ] Final release approval recorded (not applicable until Phase 03)

## Handoff / resume point

- Current phase: PHASE_02
- Current task: P02-T03 — write integration tests in
  `tests/integration/test_profile_update.py`.
- Modified files / uncommitted state: `app/routers/profile.py`,
  `app/main.py` (example, uncommitted at the example timestamp).
- Last verified commit: `ex7a1b2c` (example, Phase 01).
- Latest test evidence: `evidence/phase_01/pytest-unit.log`
  (example, 14 passed).
- Blockers: none.
- Exact next action: finish P02-T03, then run the Phase 02
  commands in `TEST_TRACKER.md` and update both trackers before
  advancing.
