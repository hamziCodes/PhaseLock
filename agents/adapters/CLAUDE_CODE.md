# PhaseLock — Claude Code Adapter

This file is only the entry point. The real rules live in these three files — read them and obey them:

- `.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md` — the full workflow
- `.agent-governance/agents/UNIVERSAL_AGENT_RULE.md` — the execution contract
- `.agent-governance/agents/SKILL.md` — the reusable skill

If those files are not in the project yet, stop and ask the user to run the PhaseLock installer first. Don't guess at the rules from memory.

## Install (under 5 minutes)

1. Run the installer from the PhaseLock repo:
   `python scripts/install.py <your-project> --adapter claude`
   That copies the workflow, agent rules, kickoff prompt, templates and plan validator into `<your-project>/.agent-governance/` and appends the pointer below to `<your-project>/CLAUDE.md` (creating it if needed).
2. If you installed by hand, paste this into the project's `CLAUDE.md` (create it at the repo root if it doesn't exist):

```markdown
# PhaseLock

This project follows PhaseLock. Before acting, read:
- `.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md`
- `.agent-governance/agents/UNIVERSAL_AGENT_RULE.md`
- `.agent-governance/agents/SKILL.md`

Follow: Implement -> Verify -> Audit -> Update both trackers -> Advance.
Stop at human gates and never claim work you did not do.
```

3. Start a Claude Code session in the project and confirm it reads `CLAUDE.md` on startup — it loads automatically from the repo root.

## Reference in place (no install)

For plan-only or limited-path work, skip the install and write nothing into the target project. Point the session at your PhaseLock checkout: "Follow `<phaselock-checkout>/agents/UNIVERSAL_AGENT_RULE.md` and `<phaselock-checkout>/framework/PHASE_BLUEPRINT_WORKFLOW.md`." Repeat that line in each new session.

## Startup checklist — every session, every task, every context compaction/resume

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

## What Claude Code can and cannot do

- **Can:** edit files, run terminal commands and tests, read the repo and git state, use subagents for parallel work where the dependency graph allows it — with one coordinator reconciling trackers.
- **Cannot:** do anything outside the project for you — no dashboard clicks, no billing, no device testing, no production deploy approval. Those are human gates, not Claude Code tasks.
- **Limits:** context compacts and sessions end. That's why state lives in the trackers on disk, not in chat. Before you end a session, update both trackers, record modified files and uncommitted state, record tests run and failures, and state the exact next action. On resume, reread disk — never trust the last summary.

## Hard rules

- Never claim a test passed, a file was edited, or an action was taken if it wasn't.
- Never weaken or delete tests to get a green run.
- Never commit secrets, tokens, or customer data.
- Preserve uncommitted user changes. Never discard, reset, or clean work without explicit approval.
- Don't refactor unrelated modules or upgrade dependencies opportunistically.
- Don't silently expand scope, change public contracts, or redesign architecture. Log material changes in the decision log and changelog.
- Don't create a second tracker or a second plan. One of each.
- Don't let parallel subagents edit the same tracker or shared contract without an agreed ownership protocol.
