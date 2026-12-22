# Worked example — update a display name (3-phase mini-plan)

> **Everything in this directory is example data.** The project, the
> code paths, the test results, the timestamps, the commit hashes and
> the log paths are illustrative. Nothing here is a claim about a real
> repository, a real test run, or a real deployment. Copy the *shape*,
> not the facts.

## What this proves

One requirement, `FR-001` — a signed-in user can update their display
name — traced all the way from requirement, to phase, to task, to
test, to evidence, to a `VERIFIED` status. That trace is the whole
point of PhaseLock. If you can follow it here, starting with Phase 01,
you can follow it in a 30-phase plan. The full directory is a
reference read, about 40 minutes — Phase 01 alone is about 9 minutes.

It extends `examples/TRACEABILITY_EXAMPLE.md`, which states the same
requirement in one page. This directory shows the full plan that
requirement would actually live in.

## Why only 3 phases

The job decides the phase count (workflow §6.0). This is a small job,
so it uses Lite mode (§6.5): 3–5 phases, short phase files, same
trackers, same evidence rule. The reason is written here: one endpoint, one
table column that already exists, no migration, no new service, no
UI. Three phases is the honest count.

- **PHASE_01** — Request validation and update service. `VERIFIED`.
- **PHASE_02** — HTTP endpoint and documented response. `IN_PROGRESS`.
- **PHASE_03** — Authorization regression and handover. `PENDING`.

## Plan metadata (example values)

- Commit author: the project owner only.
- Co-author / tool-attribution lines: not allowed.
- Commit message convention: Conventional Commits, lowercase.
- Token / session budget: 3 sessions, one per phase.
- Cut order if the budget runs out: none of the three can be dropped; PHASE_03 would move to a later session.
- Outside-repo reliance: none, so no branch or commit to record.

## How to read it

1. `REQUIREMENTS.md` — the requirement, its acceptance criteria, and
   which phase owns each one.
2. `ARCHITECTURE.md` — the example system, kept small on purpose.
3. `phases/PHASE_01_*.md` — one phase, all 15 mandatory sections,
   filled concretely. Start here if you only read one file.
4. `EXECUTION_TRACKER.md` — the single source of truth for phase
   state. Notice `PHASE_01` is `VERIFIED` with evidence, not because
   an agent said so.
5. `TEST_TRACKER.md` — exact commands, assertions, and the one
   recorded passing run.
6. `docs/adr/ADR-001-*.md` — the one material decision, recorded
   where it belongs instead of buried in a phase file.

## Status vocabulary

`PENDING` · `IN_PROGRESS` · `BLOCKED_HUMAN` · `BLOCKED_TECHNICAL` ·
`READY_FOR_VERIFICATION` · `VERIFIED` · `REOPENED` · `DEFERRED`.
`VERIFIED` means the required tests passed on the recorded commit,
the audit is done, and the trackers are updated. `DONE` is never
used as a substitute.

## How to run the tests (example commands)

```bash
python -m pytest tests/unit/test_display_name_validation.py -v
python -m pytest tests/integration/test_profile_update.py -v
ruff check app/ tests/
mypy app/
```

A result is valid only for the recorded commit and environment, as
`TEST_TRACKER.md` records. Relevant code changes invalidate it.

## Who approves what (example)

- Product / acceptance: example product owner.
- Architecture: example tech lead, via `docs/adr/`.
- Release: example release owner. No release step exists in this
  mini-plan — Phase 03 hands over to the normal release process
  and says so instead of inventing one.

## Template gaps found while writing this — all fixed in v2.0.0

Writing a complete plan exposed three places where the framework's
own templates were thinner than the workflow that cites them. All
three are fixed now, kept here as the record of what was wrong:

1. There was no `REQUIREMENTS.md` or `ARCHITECTURE.md` template.
   Both files here were structured from workflow §§3.1, 4.3 and 5.1.
   Those templates have since landed in `templates/plan/`.
2. The execution-tracker template had no "Requirements covered"
   column, although workflow §8.2 requires that field. It has one now.
3. The test-tracker template recorded one "Latest run" per phase,
   not per test. It records one per test now.
