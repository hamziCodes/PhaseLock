# Requirements — display-name update (example)

> Example data only. Requirement IDs, priorities and acceptance
> criteria are illustrative, following workflow §3.1.

## FR-001 — A signed-in user can update their display name

- **Description:** An authenticated user submits a new display name
  and the updated value is returned and persisted.
- **Source:** Example product brief, "Profile settings", §2.
- **Priority:** Must.
- **Status:** `IN_PROGRESS` (Phase 01 verified, Phases 02–03 open).
- **Phase mapping:** PHASE_01, PHASE_02, PHASE_03.
- **Acceptance criteria:**
  1. A valid display name (1–50 characters after trimming, allowed
     characters only) is accepted, persisted, and returned in the
     response. — PHASE_01, PHASE_02.
  2. An invalid display name returns a documented validation error
     naming the field and the rule broken. — PHASE_01, PHASE_02.
  3. An unauthenticated request is rejected with 401.
     — PHASE_02, PHASE_03.
  4. Another user's profile cannot be modified through identifier
     substitution: there is no user ID in the path or body, and a
     `user_id` field in the body is rejected. — PHASE_03.
  5. The updated value survives a fresh read of the profile.
     — PHASE_02.

## NFR-001 — Update completes quickly on the normal path

- **Description:** A valid update returns in under 500 ms at the
  95th percentile on the example developer machine, excluding
  network time.
- **Source:** Example performance budget, stated here so it is
  measurable; no measurement has been run yet.
- **Priority:** Should. **Status:** `UNCONFIRMED` (no load test in
  this mini-plan; Phase 03 records it as a known limitation, not
  as a passed check).
- **Phase mapping:** PHASE_03.

## SEC-001 — Only the signed-in user can change their own display name

- **Description:** The endpoint derives the user from the bearer
  token. It never trusts a user ID from the client.
- **Source:** Example threat model, trust boundary "client →
  API".
- **Priority:** Must. **Status:** `IN_PROGRESS`.
- **Phase mapping:** PHASE_01 (service receives the authenticated
  user ID only), PHASE_02 (route enforces authentication),
  PHASE_03 (regression tests).

## SEC-002 — Invalid input is rejected before it reaches the database

- **Description:** Validation runs in the schema and the service
  before any write. Rejected values are never persisted or logged.
- **Source:** Example threat model. **Priority:** Must.
- **Status:** `VERIFIED` (Phase 01 tests P01-UNIT-001/002).
- **Phase mapping:** PHASE_01.

## DATA-001 — Display names are stored trimmed, with single spaces

- **Description:** Stored value is stripped of leading/trailing
  whitespace with consecutive internal spaces collapsed to one.
  Case is preserved. Display names are not unique.
- **Source:** Example product decision DEC-001.
- **Priority:** Must. **Status:** `VERIFIED` (Phase 01).
- **Phase mapping:** PHASE_01.

## UX-001 — A validation error tells the user what to fix

- **Description:** Error responses name the field
  (`display_name`) and the rule broken, in plain language.
- **Source:** Example product brief. **Priority:** Should.
- **Status:** `IN_PROGRESS`.
- **Phase mapping:** PHASE_02.

## CON-001 — No database migration in this change

- **Description:** Column `users.display_name VARCHAR(50) NULL`
  already exists in the example baseline. No schema change is
  in scope.
- **Source:** Example baseline audit (stated, not verified
  against a real repo). **Priority:** Must.
- **Status:** `ASSUMPTION` — the first task of Phase 01 is to
  confirm the column exists; if it does not, Phase 01 stops and
  the plan is re-opened.
- **Phase mapping:** PHASE_01.

## OUT-001 — Out of scope: avatars, usernames, and display-name history

- **Description:** Profile pictures, the unique `username` used
  for login, and any history/audit trail of past display names
  are explicitly excluded.
- **Priority:** Must not do. **Status:** `OUT_OF_SCOPE`.
- **Phase mapping:** — (no phase may add these without a recorded
  decision).
