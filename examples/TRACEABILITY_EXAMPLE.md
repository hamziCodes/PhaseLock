# Example — How a requirement becomes verified work

This example is illustrative only. It is not a reusable product architecture.

## Requirement
`FR-001`: A signed-in user can update their display name.

Acceptance criteria:
- An authenticated user can submit a valid display name.
- Invalid input returns a documented validation error.
- An unauthenticated request is rejected.
- The updated value is returned and persisted.
- Another user's profile cannot be modified through identifier substitution.

## Phase mapping
`PHASE_08_PROFILE_UPDATE` owns the feature.

## Example task mapping
- `P08-T01`: Add request schema and validation.
- `P08-T02`: Implement authorization and ownership check.
- `P08-T03`: Implement update service and persistence.
- `P08-T04`: Add endpoint and documented response.
- `P08-T05`: Add unit, integration and authorization regression tests.

## Example test mapping
- `P08-UNIT-001`: Valid / invalid display-name schema.
- `P08-INT-001`: Persist and retrieve updated profile.
- `P08-SEC-001`: Reject unauthenticated update.
- `P08-SEC-002`: Reject cross-user profile update.

## Verification evidence
The phase may become `VERIFIED` only when the required tests pass on the recorded commit, the security audit is complete, acceptance criteria are evidenced, and both trackers are updated.
