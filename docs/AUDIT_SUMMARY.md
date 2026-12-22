# Audit summary (PhaseLock 2.1.0)

## What was audited

The plan validator, templates, workflow, adapters and installer, using:
findings from applying PhaseLock to a real project, deliberately broken
plans, and a fresh install into an empty project.

## Classes of holes found and fixed

- **Unproven completion:** `VERIFIED` without evidence, with failing tests,
  with missing evidence files, or ahead of an unverified prerequisite.
- **Broken structure:** circular prerequisites, duplicate requirement IDs,
  misnamed phase files, missing test tracker, empty sections.
- **Parsing:** non-UTF-8 files, escaped table pipes, fenced command blocks,
  command column naming.
- **Install and docs:** the installer did not ship the validator, and the
  README did not explain either.
- **Missing fields:** human gate time and latest date, outside-repo reliance,
  authorship rule, session budget.

Reproductions are in `tests/`.

## Known limits

- A missing `REQUIREMENTS.md` passes, as does a comment-only section.
- Evidence paths are checked only for some path forms, on `VERIFIED` rows.
- A phase set `IN_PROGRESS` ahead of an unverified prerequisite is not flagged.
- Very large plans are slow (about 35 s for 1,000 phases).
- A passing run does not show that the work or the evidence is real.

## Last test run (2026-12-16)

- `python tests/test_validator_gaps.py`: exit 0
- `python tests/test_adversarial.py`: exit 0
- `python scripts/validate_framework.py`: exit 0
- `python scripts/validate_plan.py examples/worked-example --strict`: exit 0
