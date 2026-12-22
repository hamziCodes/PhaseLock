# Architecture — display-name update (example)

> Example data only. This describes a small fictional service so the
> phases have something concrete to point at. It is not a claim
> about any real system.

## System in one paragraph

A single FastAPI service (`profile-service`, example) serves a
`PATCH /api/v1/users/me/profile` endpoint. The route authenticates
the bearer token, the service validates and persists the change in
PostgreSQL, and the route returns the updated profile. No queue,
no cache, no second service, no frontend change.

## Stack (example choices)

| Layer | Choice | Status |
|---|---|---|
| Language | Python 3.12 | Example choice |
| Framework | FastAPI 0.115 | Example choice |
| ORM | SQLAlchemy 2.0 | Example choice |
| Database | PostgreSQL 16, local dev instance | Example choice |
| Tests | pytest 8, FastAPI `TestClient` | Example choice |
| Lint / types | ruff, mypy (strict for `app/`) | Example choice |

Versions are example pins, not verified against a real repo. If a
real project used this plan, its first audit task would be to
replace this table with the versions in its lockfile and mark any
difference `UNCONFIRMED` until checked.

## Data model

```text
users
  id            UUID, primary key
  username      VARCHAR(50), unique, login name — NOT changed here
  display_name  VARCHAR(50), NULL — the only column this plan writes
  updated_at    TIMESTAMPTZ, set on every update
```

No migration is in scope (see CON-001). No new table, no new index:
a single-row update by primary key needs none.

## Data flow

```text
Client -- PATCH /api/v1/users/me/profile --> Route (auth)
  Route --> get_current_user(token) --> authenticated user_id
  Route --> profile_service.update_display_name(db, user_id, name)
  Service --> validate (schema already validated; service re-checks)
  Service --> users row by id --> set display_name, updated_at
  Service --> commit --> return User
  Route --> 200 {user_id, display_name, updated_at}
```

## Trust boundary

The only trust boundary is client → API. The client is untrusted:
it supplies the display name and the token, never the user ID.
Everything past the route trusts only the authenticated `user_id`
and the validated schema. The database is inside the boundary.

## What this architecture deliberately does not include

- **Caching:** none. A single-row read-after-write must show the
  new value immediately; a cache would only add a staleness bug.
- **Events / webhooks:** none. No other system consumes display
  names in this example.
- **Feature flag:** none. The change is one endpoint on an
  existing table; it ships with the normal release (Phase 03
  records this as a decision, not an oversight).
- **Rate limiting:** none in this mini-plan. The example service
  has no rate limiter, and inventing one would be scope creep.
  Phase 03 records it as a known limitation.
- **Audit trail:** none. OUT-001 excludes display-name history.

## Failure modes

| Failure | Behaviour |
|---|---|
| Invalid display name | 400, no write, no log of the rejected value |
| No / expired token | 401, no write |
| User row deleted between auth and write | 404, no write |
| Database unavailable | 500, transaction rolled back, no partial write |
| Two concurrent updates by the same user | Last write wins; both are the same user's own value, so no conflict rule is needed |
