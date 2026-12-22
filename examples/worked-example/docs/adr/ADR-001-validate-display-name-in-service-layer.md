# ADR-001 — Validate the display name in the schema and the service, not only in the route

- Status: `ACCEPTED`
- Date: 2026-12-09 (example)
- Decision owner: Example tech lead
- Related requirements: FR-001, SEC-002, DATA-001
- Related phases: PHASE_01, PHASE_02

## Context

`FR-001` lets a signed-in user update their display name. The value
comes from an untrusted client, is stored in PostgreSQL, and is
shown back to the user. The same validation will be needed by the
HTTP route now and by any future caller of the update logic.

## Problem

If validation lives only in the route, a second caller (a future
admin tool, a migration script, a test helper) can bypass it and
write an invalid name. If it lives only in the service, the API
returns a generic 500 instead of a documented 400.

## Options considered

1. Validate in the route only. Simple, but bypassable.
2. Validate in the service only. Safe, but error mapping is awkward.
3. Validate in both: Pydantic schema at the boundary (400s with
   field + rule), service re-checks before writing (defence in
   depth).

## Decision

Option 3. The Pydantic schema `UpdateDisplayNameRequest` enforces
length, allowed characters and trimming at the boundary. The
service `update_display_name` re-validates the normalised value
before any write and raises `ValidationError` on failure.

## Rationale

Two layers cost one extra check and remove a whole class of
bypass. The schema gives the client a useful error; the service
gives the database a guarantee that does not depend on the caller.

## Consequences and trade-offs

- Validation rules exist in two places. Mitigation: the service
  is the authority — its rules are tested directly
  (P01-UNIT-002), and the schema tests (P01-UNIT-001) assert the
  same cases, so drift fails loudly.
- Validation errors return HTTP 400 with a documented body
  (`{error: {code, field, message}}`), not FastAPI's default 422.
  A custom exception handler is required (Phase 02, task P02-T02).

## Security / privacy impact

Invalid values never reach the database and rejected values are
never logged. No new trust boundary is introduced.

## Operational impact

None. No new dependency, no config, no migration.

## Migration / compatibility impact

None. The column and its type are unchanged.

## Review / supersedes

- None. First ADR for this example.
