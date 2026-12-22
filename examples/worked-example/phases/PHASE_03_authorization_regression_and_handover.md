# PHASE_03 — Authorization regression and handover

> Status: `PENDING`
> Plan version: `0.1.0`
> Owner / agent: Example agent (example)
> Last updated: `2026-12-10` (example)
> Risk: `LOW`

## 1. Control metadata

- Phase ID: PHASE_03
- Prerequisites: PHASE_02 `VERIFIED`.
- Downstream dependencies: none — last phase; hands over to the
  normal release process.
- Requirements covered: FR-001 (criteria 3, 4), SEC-001, NFR-001.
- Blocking decisions / human gates: release approval (HI-003,
  see §8 — a decision, not a code task).
- Sessions: 1 (example).
- Target branch / baseline commit: example branch
  `example/profile-display-name`, baseline = Phase 02 commit
  (example, not yet made).

## 2. Objective and scope

### Outcome

Proof that no one can change anyone else's display name, plus a
handover a stranger could release from.

### Rationale

SEC-001 is the requirement most likely to regress silently. It
gets its own phase so it is tested last, on the finished route,
not as an afterthought inside Phase 02.

### In scope

Authorization regression tests, the full-journey test, final
docs + changelog, handover notes.

### Out of scope

New features, rate limiting, performance testing (NFR-001 is
recorded unmeasured, not faked), release itself.

### Success definition

P03-SEC-001 and P03-E2E-001 pass, the handover is complete, and
the release owner has signed off — or the phase stays open.

## 3. Preflight and prerequisites

- [ ] Prerequisite phases verified — PHASE_02 must be `VERIFIED`
  first; do not start this phase on an unverified route.
- [ ] Baseline inspected — route, service and tests from Phases
  01–02 present and passing.
- [ ] Working tree reviewed; user changes preserved.
- [ ] Required environment available — same as Phase 01.
- [ ] Backup / snapshot — not needed; no schema change.

```bash
git status
python -m pytest tests/unit tests/integration -q   # Phases 01–02 still green
```

## 4. Core logic and implementation details

### Exact files and modules

| Action | Path | Details |
|---|---|---|
| CREATE | `tests/security/test_profile_authorization.py` | P03-SEC-001 + P03-E2E-001 |
| MODIFY | `docs/api/profile.md` | Add the authorization section: token-only identity, extra fields rejected |
| CREATE | `CHANGELOG.md` (example project) | One entry: display-name update, scope, decisions DEC-001/002 |
| MODIFY | `EXECUTION_TRACKER.md`, `TEST_TRACKER.md` | Close the plan (see §14) |

### Contracts, schemas and signatures

No new contracts. The tests assert the existing ones: the route
accepts no user ID anywhere (path, query, body), and identity
comes only from the bearer token.

### Data and state transitions

None — tests only read and write through the public route; no
new state machine.

### Validation and edge cases

Tested cases: no token; expired token; token for `user-1` with
body `{"user_id": "user-2", "display_name": "X"}` → 400;
token for `user-1` updating, then a GET as `user-2` shows
`user-2`'s name unchanged.

### Error handling, retries and idempotency

As Phase 02. No retry logic is added or tested here.

### UI / API / event behaviour

Not applicable — no UI or event change.

### Logging and observability

No new logging. The regression tests assert that no token and
no display name appear in log output for the tested requests
(setup: caplog fixture, example).

## 5. Defined tech stack and dependencies

| Dependency | Version/range | Purpose | Evidence/status |
|---|---|---|---|
| pytest + TestClient | 8 | Security + journey tests | As Phase 02 |
| All other layers | As Phases 01–02 | Unchanged | As Phases 01–02 |

Installation / generation commands: none — no new dependency.

## 6. Architectural deep dive

- Upstream inputs: the finished route from Phase 02.
- Downstream consumers: the release process (handover only).
- Data flow: unchanged from `ARCHITECTURE.md`.
- Control flow: tests drive the route exactly as a client would.
- Module boundaries: tests live in `tests/security/` and import
  only the public app; they do not import service internals.
- Contracts produced/consumed: none new.
- Failure propagation and recovery: a failing regression test
  reopens Phase 02 (`REOPENED`), it does not get deleted or
  weakened to pass.
- Compatibility implications: none.

## 7. Hardware and environment requirements

As Phase 01: example dev machine, PostgreSQL 16 on
`localhost:5432`, ports `5432` / `8000`. No device, GPU,
browser, credentials or dashboard setup. Environment variable:
`DATABASE_URL` (name only).

## 8. Ambiguity flags and human intervention

| ID | Unknown / decision / action | Impact | Owner | Blocks | Evidence to unblock | Status |
|---|---|---|---|---|---|---|
| HI-003 | Release approval: may this ship with the normal release? | Without it the work stays unreleased, however green the tests are | Example release owner | Release (not Phase 03's tests) | Written sign-off in the tracker | Open |

### Human intervention blocks

```markdown
### HI-003 — Release approval
Status: BLOCKED_HUMAN
Required from: Example release owner
Exact action: Approve release of the display-name update with the normal release process.
Why required: No agent approves its own release.
Options / trade-offs: Ship now / hold for the next release window.
What is blocked: Release only. Testing and documentation continue.
Safe independent work: All Phase 03 tasks.
Evidence required to unblock: Sign-off recorded in EXECUTION_TRACKER.md.
Approval / date: —
```

## 9. Ordered implementation tasks

| Task ID | Action | Exact paths | Dependencies | Expected output | Evidence |
|---|---|---|---|---|---|
| P03-T01 | Write authorization regression tests | `tests/security/test_profile_authorization.py` | PHASE_02 | P03-SEC-001 | Test run log |
| P03-T02 | Write the full-journey test | Same file | P03-T01 | P03-E2E-001 | Test run log |
| P03-T03 | Update API docs (authorization section) + changelog | `docs/api/profile.md`, `CHANGELOG.md` | P02 | Accurate docs | Files |
| P03-T04 | Re-run all suites, run lint, close both trackers | `tests/`, trackers | P03-T01–T03 | All green, trackers current | Command output |
| P03-T05 | Record HI-003 sign-off (or leave the phase open) | `EXECUTION_TRACKER.md` | P03-T04 | Sign-off or open gate | Tracker |

## 10. Test script specifications

| Test ID | Category | Script path | Exact command | Fixtures | Assertions | Required |
|---|---|---|---|---|---|---|
| P03-SEC-001 | Security | `tests/security/test_profile_authorization.py` | `python -m pytest tests/security/test_profile_authorization.py -v` | Users `user-1`/`user-2`, tokens for each, no-token and expired-token cases | No token → 401; expired → 401; body `user_id` → 400; `user-2`'s name unchanged after `user-1`'s update | Yes |
| P03-E2E-001 | End-to-end | Same file | `python -m pytest tests/security/test_profile_authorization.py -v` | Full app via `TestClient`, test DB | Login → PATCH → GET: name changed, username / other fields unchanged | Yes |
| P03-LINT-001 | Lint | — | `ruff check app/ tests/` | — | Exit 0 | Yes |

## 11. Security, privacy and quality audit

- Threat / trust-boundary changes: none new; this phase
  *tests* the boundary from Phases 01–02.
- Authentication / authorization: fully covered by P03-SEC-001.
- Input validation / output encoding: re-asserted by the
  journey test; no new input surface.
- Secrets / sensitive data: tokens and names asserted absent
  from logs (caplog check in P03-SEC-001).
- Tenant isolation: not applicable.
- Dependency / supply-chain: no new dependency.
- Logging / privacy: as Phases 01–02.
- Structural / monorepo boundaries: tests do not import
  service internals.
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

1. P03-SEC-001 passes: unauthenticated and cross-user updates
   are impossible through this route.
2. P03-E2E-001 passes: the full journey changes only the display
   name.
3. HI-003 is signed off, or the phase stays open — a green test
   suite is not a release approval.

## 13. Rollback and recovery

- Code rollback: revert the Phase 03 commit (tests + docs
  only); reverting Phase 02 removes the route if needed.
- Data rollback / forward fix: no migration; re-submit the
  previous name to correct a bad one.
- Backup: not applicable.
- Feature flag / staged rollout: not applicable — see
  `ARCHITECTURE.md`.
- Irreversible operations: none.
- Recovery owner: example tech lead.

## 14. Documentation and handoff

- Documents to update: `EXECUTION_TRACKER.md`
  (all phases closed or explicitly open), `TEST_TRACKER.md`
  (final runs), `docs/api/profile.md`, `CHANGELOG.md`.
- Operational notes: deploy with the normal release; no
  migration, no flag, no new env vars, no new alerts.
- Known limitations: NFR-001 (500 ms p95) unmeasured; no rate
  limiting; no display-name history (OUT-001).
- Next phase inputs: none — last phase. Handover is the
  release owner's HI-003 sign-off.

## 15. Phase closure report

- Implemented: — (phase `PENDING`; nothing implemented yet).
- Files changed: — (none yet).
- Commands run: — (none yet).
- Test results and evidence: P03-SEC-001 / P03-E2E-001 `NOT_RUN`.
- Audit findings / fixes: none yet.
- Human decisions / sign-offs: HI-003 open.
- Deviations: none.
- Remaining risks: none known.
- Commit / PR: — (none yet).
- Next eligible phase: none — plan closes when this phase is
  `VERIFIED` and HI-003 is signed off.
