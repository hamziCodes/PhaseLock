# Changelog

All notable changes to this project are documented here.

The project follows Semantic Versioning.

## [2.1.1] — 2026-12-23

### Fixed
- `run_phase_tests.py` ran nothing on plans that follow the phase template, yet exited 0. It now finds columns by header name. Records made with 2.1.0 should be run again.
- `--run` and `--check` fail when no test passed, and a phase with no readable test table is a failure.
- README layouts and the workflow now show where the test runner is.

## [2.1.0] — 2026-12-22

- Public-release preparation: one product name (PhaseLock), anonymised case study, `docs/AUDIT_SUMMARY.md`, reproduction tests in `tests/`, GitHub-only security contact.

### Validator — stricter, check before upgrading
A plan that passed 2.0.0 can now fail `--strict`. `validate_plan.py` now warns on:
- `VERIFIED` rows with empty Tests or Evidence, failing tests, a missing evidence file, or an unverified prerequisite.
- Unknown prerequisite or requirement IDs, circular prerequisites, duplicate requirement IDs.
- Empty required sections, misnamed files in `phases/`, non-UTF-8 files, a missing `TEST_TRACKER.md`.
- A tracker table row whose cell count differs from its header.
- A `PASS` row in `METRICS_TRACKER.md` without dataset hash, value and commit.

### Fixed
- Test commands with an env-var prefix, inside a fenced block, or in the template's `Exact command` column are accepted.
- Escaped pipes no longer shift tracker columns; UTF-8 output on Windows.
- `install.py` refuses to write through a symlink or junction that leads outside the target project.

### Added
- `scripts/run_phase_tests.py`: runs every command in the phase files' section 10, records commit and result in `TEST_RUNS.md`, fails empty test runs, and reports stale evidence with `--check`. Found necessary on a real 12-phase build where the validator passed a plan naming a missing test module and a zero-test command.
- Human gate minutes and latest useful date; branch and commit for outside repositories; commit and authorship policy; token/session budget and cut order.
- Optional `METRICS_TRACKER_TEMPLATE.md`, a library/SDK/ML profile, a closing-phase column in the audit findings, and a reference-in-place (no install) mode in the adapters.
- `install.py` ships the plan validator.

## [2.0.0] — 2026-12-12

### Changed — this is a breaking change, see `docs/MIGRATION.md`
- The fixed 15–40 phase count is gone. The job decides the count: small 3–5 (Lite mode), medium 8–15, large 15+ with no cap.
- Large jobs plan in rolling batches of 8–10: plan the first batch, build it, then plan the next batch from the real repo state. No more writing 80 phases up front and rewriting them later.
- Lite mode: all 15 phase sections still present, but the short ones may be one line, with a reason.
- Tracker templates: execution tracker gains a Requirements covered column, test tracker records one run per test. Old v1 plans stay valid.
- Validator: `scripts/validate_framework.py` now warns on a surviving hard 15–40 rule and on core docs that contradict the workflow on phase count. New `scripts/validate_plan.py` checks a project plan for vague tasks, missing test commands and acceptance criteria, tracker/phase mismatches, bad statuses, broken links and duplicate phase IDs. Warn by default, `--strict` fails.
- Migration: `docs/MIGRATION.md` — v1.0.0 to v2.0.0, with a conversion checklist for mid-build plans.
- Duplication: the workflow is now the one canonical source for mandatory rules. README, skill, universal rule and kickoff are short summaries that point to it. The governing contract quote lives in the workflow and the universal rule only.
- Adapters: real, usable files for Cursor, Claude Code, Codex, Gemini, Google Antigravity and Muse — exact install file, copy-paste contents, startup checklist, limits. `scripts/install.py` now supports `--adapter antigravity` and `--adapter muse` too.
- License: MIT, copyright line in `LICENSE`. `LICENSE-CHOICE-REQUIRED.md` is gone. The repo can go public now.

## [1.0.0] — 2026-12-12

### Added
- Master phase-by-phase engineering workflow.
- Universal model- and tool-agnostic agent execution contract.
- Reusable Phase Blueprint Architect skill.
- New-project kickoff prompt.
- Cursor, Claude Code, Codex and Gemini adapter guidance.
- Phase, execution tracker, test tracker, ADR and project README templates.
- Traceability example.
- Repository validation script and GitHub contribution/security guidance.

### Design principles
- Deep audit first.
- 15–40 granular phases for substantial projects, with justified exceptions.
- Mandatory phase anatomy and zero skipped boilerplate.
- Disk-first execution and test trackers.
- Explicit human intervention gates.
- Evidence-based verification and context-reset resilience.
