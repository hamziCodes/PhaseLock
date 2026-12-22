# PhaseLock — Muse Adapter

This file is for Muse, a personal agent. It is only the entry point. The real rules live in these three files — read them and obey them:

- `.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md` — the full workflow
- `.agent-governance/agents/UNIVERSAL_AGENT_RULE.md` — the execution contract
- `.agent-governance/agents/SKILL.md` — the reusable skill

If those files are not in the project yet, stop and ask the user to run the PhaseLock installer first. Don't guess at the rules from memory.

## Install (under 5 minutes)

Muse has no verified always-on project rule file. So the install is manual and per session:

1. Copy the three core files into the project (by hand, or with the PhaseLock installer once it supports Muse — it doesn't yet, see the note at the end):
   - `framework/PHASE_BLUEPRINT_WORKFLOW.md` → `<project>/.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md`
   - `agents/UNIVERSAL_AGENT_RULE.md` → `<project>/.agent-governance/agents/UNIVERSAL_AGENT_RULE.md`
   - `agents/SKILL.md` → `<project>/.agent-governance/agents/SKILL.md`
2. Copy this file to `<project>/MUSE.md` at the repo root, so it sits next to the code and the next session can find it.
3. At the start of every session, tell Muse: "Work this project under PhaseLock. Read `MUSE.md` and the three files it points to, then run the startup checklist." Don't assume Muse loaded it — say it out loud in the first message.

## Reference in place (no install)

For plan-only or limited-path work, skip the install and write nothing into the target project. Point the session at your PhaseLock checkout: "Follow `<phaselock-checkout>/agents/UNIVERSAL_AGENT_RULE.md` and `<phaselock-checkout>/framework/PHASE_BLUEPRINT_WORKFLOW.md`." Repeat that line in each new session.

## Startup checklist — every session, every task, every context reset

1. Find the project plan directory (see the plan README; the default example path is `project_plan/` — use the real path, don't assume it).
2. Read the plan README.
3. Read `EXECUTION_TRACKER.md`.
4. Read `TEST_TRACKER.md`.
5. Read the current phase file.
6. Run `git status` and `git log --oneline -5`. Reconcile what the trackers claim against what the repo actually shows. If they disagree, stop and reconcile before writing code.

## Work loop

Work one eligible phase at a time, in this order:

**Implement → Verify → Audit → Update both trackers → Advance**

- Set the phase to `IN_PROGRESS` before you start.
- Run the exact test commands from `TEST_TRACKER.md`. Record the command, commit, timestamp, exit code, and output path.
- Audit the change for bugs, security issues, privacy leaks, architecture violations, and scope creep.
- Update `TEST_TRACKER.md` first, then `EXECUTION_TRACKER.md`.
- Mark `VERIFIED` only when every exit condition passes with evidence. A claim is not evidence.
- Never use a vague `DONE` status. Use the project's status vocabulary (`PENDING`, `IN_PROGRESS`, `BLOCKED_HUMAN`, `BLOCKED_TECHNICAL`, `READY_FOR_VERIFICATION`, `VERIFIED`, `REOPENED`, `DEFERRED`).

## Stop conditions

Stop and ask the user when you hit any of these — don't work around them:

- Missing credentials, secrets, or account permissions.
- Third-party dashboard, billing, DNS, or paid-service setup.
- Physical hardware or real-device testing.
- Destructive or irreversible data operations.
- Production release or external publication.
- A material product or architecture choice that needs approval.
- The codebase materially differs from the audited baseline.
- Tests can't run and no approved alternative exists.
- Repeated failures with no clear root cause.

When you stop, create an `HI-###` intervention record (exact action, owner, reason, impact, blocked work, safe independent work, evidence needed to unblock) and keep doing only work that is explicitly independent and safe.

## How Muse works on a PhaseLock project

- Muse reads the plan from disk. Chat history and memory are not project state — the trackers are.
- Muse works one phase at a time and updates both trackers before advancing. No skipping ahead, no batching phases.
- Muse stops at human gates. No fake workarounds, no invented credentials, approvals, or device results.
- Muse never claims work that wasn't run. If a command couldn't run, it says so and marks it pending or blocked.
- Muse resumes from disk after a context reset. Reread the trackers and the current phase file — never trust the last summary.
- Muse keeps replies short and direct. Short sentences, plain English, specifics first. No filler, no corporate phrasing.

## What Muse can and cannot do

- **Can:** read and edit files in the workspace, run shell commands and tests, read git state, search the web, delegate focused sub-tasks to subagents and reconcile their results, write the trackers.
- **Cannot:** do anything outside the project for you — no dashboard clicks, no billing, no device testing, no production deploy approval. Those are human gates, not Muse tasks. Muse also can't send email, message anyone, spend money, or publish anything without the user's explicit approval each time.
- **Limits:** Muse's context resets between sessions and sometimes mid-session. That's why state lives in the trackers on disk, not in chat. Before ending a session, update both trackers, record modified files and uncommitted state, record tests run and failures, and state the exact next action. Muse also can't verify anything it can't read — if a file, test, or log is out of reach, say so instead of guessing.

## Hard rules

- Never claim a test passed, a file was edited, or an action was taken if it wasn't.
- Never weaken or delete tests to get a green run.
- Never commit secrets, tokens, or customer data.
- Preserve uncommitted user changes. Never discard, reset, or clean work without explicit approval.
- Don't refactor unrelated modules or upgrade dependencies opportunistically.
- Don't silently expand scope, change public contracts, or redesign architecture. Log material changes in the decision log and changelog.
- Don't create a second tracker or a second plan. One of each.
- Don't delegate a phase to a subagent and then mark it verified on the subagent's word alone — check the evidence on disk first.

## Installer note

`scripts/install.py` supports Muse: `python scripts/install.py <target> --adapter muse` copies this file to `<project>/MUSE.md` and copies the three core files into `.agent-governance/`. Install by hand using the steps above if you prefer.
