# Migration guide — v1.0.0 → v2.0.0

**2.0.0 → 2.1.0:** no plan conversion needed; the new fields are optional for existing plans. `validate_plan.py --strict` is stricter (see `CHANGELOG.md`), so run it before adopting the new validator in CI. If evidence logs are gitignored, CI will report them as missing: commit them, or cite something other than a local file path.

> **Version:** 2.0.0
> **From:** 1.0.0 (fixed 15–40 phases, planned up front)
> **To:** 2.0.0 (the job decides the count, rolling batches for large jobs)
> **Read with:** `framework/PHASE_BLUEPRINT_WORKFLOW.md` §§6.0, 6.5, 6.6, 8.2, 8.3 and `CHANGELOG.md`

Nothing you already built breaks. The count rule changed, not the work.

## What changed

The fixed 15–40 phase count is gone. The job decides how many phases there are now.

- Small job, one endpoint or one fix: 3–5 phases, Lite mode (§6.5).
- Medium job, a module or a feature set: 8–15 phases.
- Large job, a product or a migration: 15 or more, no cap. Large jobs plan in rolling batches of 8–10 (§6.6).

Lite mode (§6.5) keeps all 15 phase sections. The short ones may be one line, with a reason. Preflight, tech stack, hardware/environment, security audit, rollback, documentation/handoff, phase closure report — write the line, don't leave the section blank. Objective and scope, tasks, test specs, and acceptance criteria stay full.

Rolling batches (§6.6) work like this. Plan batch 1 in full — the first 8–10 phases. Build batch 1 one phase at a time, same loop as always. Then plan batch 2 from the real repo, the trackers, the test evidence, and the decisions made. Name the batch in each phase file (`Batch: 2`, `Batch: 3`). A job that needs 80 phases gets 8 batches of 10. It never gets 80 phase files written on day one and rewritten when reality changes.

The templates changed to match. `templates/plan/EXECUTION_TRACKER_TEMPLATE.md` gains a Requirements covered column — workflow §8.2 already required it, the template just didn't have it. `templates/plan/TEST_TRACKER_TEMPLATE.md` records one run per test, not one per phase, so a single failing test inside a passing phase has somewhere to live. `templates/plan/phases/PHASE_TEMPLATE.md` gains two header fields: Batch and Mode (`Full | Lite`). The worked example in `examples/worked-example/` is already a Lite plan — 3 phases, one requirement, full traceability — and didn't change.

## What breaks

Nothing in an existing v1 plan breaks. A v1 plan with 15–40 phases planned up front stays valid as-is. You don't have to convert it, and you don't have to rewrite it.

The only break is conceptual. The validator and the docs no longer treat 15–40 as the rule. A new plan must not invent phases to hit 15, and it must not squeeze real work into vague phases to stay under a cap that no longer exists. If your tooling still enforces a 15–40 check, update it — the rule is gone.

## What stays valid

All of it. Your v1 phase files, trackers, statuses, and evidence carry over untouched. Same status vocabulary (§0.2), same execution loop — implement, verify, audit, update trackers, advance (§11.2). Human gates still gate, the governing contract in §17 still governs, and `VERIFIED` still means the required tests passed on the recorded commit, with evidence.

## Checklist: convert a v1 plan to rolling batches

Only do this if a v1 plan is still mid-build and you want the rolling-batch shape. Don't rewrite a finished plan.

1. Read the trackers. Note which phases are `VERIFIED`, which are `IN_PROGRESS`, and which are still `PENDING`. That's your real state.
2. Keep every `VERIFIED` phase exactly as it is. Same ID, same number, same file. Do not renumber them. Renumbering breaks the evidence trail.
3. Finish the phase that's `IN_PROGRESS` before you touch the plan shape. Don't restructure around moving work.
4. Look at the remaining `PENDING` phases. Group the next 8–10 into Batch 1 (or the next batch number if you've already batched). Write `Batch: N` in each of those phase files. Leave the later phases alone — they'll get planned from real repo state when their batch comes.
5. If a remaining phase is vague because it was written to fill the old 15–40 count, split it or merge it now. A phase earns its place with one verifiable outcome, exact file targets, and exact tests (§6.2). If it has none of those, it doesn't stay.
6. Add the Requirements covered column to your `EXECUTION_TRACKER.md` if it's missing, and switch your `TEST_TRACKER.md` to one run per test for the phases you're about to build. Old rows and old per-phase run notes stay as they are — don't reformat history.
7. Log it. One entry in the plan's `CHANGELOG.md` (batch number, phases added or regrouped, what changed and why) and one entry in `DECISION_LOG.md` (who approved the switch, when). That's the audit trail.
8. Rule, not a judgement call: set the plan version to 2.0.0 only in the trackers and in the phase files you touched. Leave untouched files at their old version — a file that still says 1.0.0 means it was written under the old count rule and has not been re-checked against v2. Do not bump the whole plan in one go.

## Your plan is mid-build — what do you do?

Finish the current batch first. Don't stop a batch halfway to reorganise. Plan the next batch only after the current one is verified and the trackers are current.

Plan the next batch from the real repo — trackers, test evidence, decisions, and the code as it actually is — then write the next 8–10 phase files.

If a verified phase reopens mid-migration, stop and handle that first. Mark it `REOPENED` in the execution tracker, invalidate the stale test evidence in the test tracker, and record the change in `CHANGELOG.md` (§12). Re-plan the affected batch early — §6.6 lists a reopened phase, a human gate that changes the architecture, or a wrong dependency map as the exact triggers. That's the point of rolling. The plan learns from the build instead of fighting it.
