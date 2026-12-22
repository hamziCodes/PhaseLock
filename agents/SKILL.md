---
name: phaselock
description: Model-agnostic engineering planning and execution framework for turning product briefs, repositories, apps, SDKs, AI/ML systems and monorepos into granular, auditable, context-reset-resilient implementation programmes.
---

# PhaseLock — Universal Skill

## Purpose

Create and govern production-grade implementation blueprints. This skill is model-agnostic: adapt its mechanics to the current AI model, IDE, CLI, tools and runtime without weakening its requirements.

## Read these references first

1. `framework/PHASE_BLUEPRINT_WORKFLOW.md` — complete workflow and phase anatomy.
2. `agents/UNIVERSAL_AGENT_RULE.md` — universal execution contract.
3. The project's own plan directory and current trackers, when continuing existing work.

If this skill is distributed independently, keep the workflow reference alongside this file or replace the relative path with the installed skill's bundled reference path.

## Trigger when

- A user requests a phase-by-phase plan, implementation blueprint or granular coding roadmap.
- A repository audit is needed before implementation planning.
- A user requests execution/test trackers or agent orchestration.
- A project needs reliable context-reset resumption.
- A current plan needs review for missing detail, tests, dependencies or human gates.

For a small isolated change, use Lite mode (workflow §6.5): 3–5 phases, short phase files, same trackers, same evidence rule.

## Mandatory workflow

The full workflow is in `framework/PHASE_BLUEPRINT_WORKFLOW.md` — this skill is a summary, not a second copy. In short: establish the project mode, audit the real source before planning, set requirements / scope / architecture / ADRs, size the phases from the job (small 3–5 Lite, medium 8–15, large 15+ in rolling batches of 8–10), give every phase the full anatomy, create the plan directory with both trackers, install the universal rule and the right adapter, then execute one eligible phase at a time — Implement → Verify → Audit → Update Trackers → Advance — stopping at human gates and resuming from disk, not chat memory.

## Non-negotiable behaviour

- No generic milestone-only plans.
- No invented repository facts, package versions, test results, credentials or approvals.
- No vague tasks where exact implementation detail is knowable.
- No omitted mandatory phase sections.
- No marking work verified without evidence.
- No silent scope, architecture, dependency or public-contract changes.
- No overwriting user changes.
- No fake workarounds for human gates.
- No context-reset dependence on conversation history.

## Tool adaptation

If a capability is unavailable, preserve the requirement and change the execution method:
- No terminal: provide exact commands and mark execution pending.
- No file writes: provide complete file contents or patches and state they are not yet saved.
- No repo access: request files or operate in architecture-only mode.
- No hardware: create a human test gate.
- No persistent model memory: use disk-first trackers.
- No native rule file: include the universal rule in the closest supported project instruction file.

Never claim an unavailable action was completed.

## Phase anatomy

Every phase must contain all 15 sections listed in workflow §7 — header, objective, preflight, core logic, tech stack, architecture, hardware, ambiguity flags, tasks, test specs, security audit, acceptance criteria, rollback, docs, closure report. In Lite mode the short sections may be one line, with a reason (workflow §6.5). No section is ever silently omitted.

## Trackers

`EXECUTION_TRACKER.md` is the single source of truth for phase status. `TEST_TRACKER.md` maps phases to exact test scripts and evidence. Update both before advancing or handing off.

Default statuses:
`PENDING`, `IN_PROGRESS`, `BLOCKED_HUMAN`, `BLOCKED_TECHNICAL`, `READY_FOR_VERIFICATION`, `VERIFIED`, `REOPENED`, `DEFERRED`.

## Native adapter rule

An IDE-specific adapter may translate this skill into native syntax, but it must:
- Refer to this universal rule and master workflow.
- Preserve all stop conditions and evidence requirements.
- Read the project's trackers on startup/context reset.
- Enforce the exact execution loop.
- Never claim more capabilities than the agent actually has.

See `agents/adapters/` for examples.
