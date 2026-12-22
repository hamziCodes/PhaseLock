# PhaseLock — Google Antigravity Adapter

This file is only the entry point. The real rules live in these three files — read them and obey them:

- `.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md` — the full workflow
- `.agent-governance/agents/UNIVERSAL_AGENT_RULE.md` — the execution contract
- `.agent-governance/agents/SKILL.md` — the reusable skill

If those files are not in the project yet, stop and ask the user to run the PhaseLock installer first. Don't guess at the rules from memory.

## Convention (verified against Google's Antigravity docs, 2026-12-11)

Antigravity discovers rules from the filesystem and injects them into the agent's context. The locations that matter here:

- `<project>/AGENTS.md` or `<project>/GEMINI.md` — always-on, no frontmatter needed. Antigravity reads them from the workspace folder and each parent folder up to the repo root.
- `<project>/.agents/rules/*.md` — modular rules. Each file **must** start with YAML frontmatter declaring a `trigger`: `always_on`, `model_decision`, `glob`, or `manual`.
- `GEMINI.md` takes precedence over `AGENTS.md` when both exist.
- One rule file is truncated past 24,000 bytes. All always-on rules share a 20,000-token budget — if the total goes over, Antigravity demotes the biggest files to pointers the agent reads on demand.
- The old folder name `.agent/rules/` still loads, but `.agents/rules/` is current. Use `.agents/rules/`.

Google changes this tool fast. If something in this adapter doesn't match your installed version, confirm the tool's current convention at <https://antigravity.google/docs/rules-workflows> before installing.

## Install (under 5 minutes)

1. Copy the three core files into the project (by hand, or with the PhaseLock installer once it supports Antigravity — it doesn't yet, see the note at the end):
   - `framework/PHASE_BLUEPRINT_WORKFLOW.md` → `<project>/.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md`
   - `agents/UNIVERSAL_AGENT_RULE.md` → `<project>/.agent-governance/agents/UNIVERSAL_AGENT_RULE.md`
   - `agents/SKILL.md` → `<project>/.agent-governance/agents/SKILL.md`
2. Create this file at `<project>/.agents/rules/phase-lock.md`, with this exact frontmatter at the top:

```yaml
---
trigger: always_on
description: "PhaseLock universal execution contract: one phase at a time, Implement -> Verify -> Audit -> Update both trackers -> Advance, stop at human gates, never claim unrun work."
---
```

Then paste the rest of this adapter below the frontmatter.
3. Open the project in Antigravity, go to **Settings → Projects → your project → Customizations** and check the rule shows up as loaded. If it doesn't, the file is in the wrong folder or the frontmatter is wrong — fix that first.
4. Optional, simpler alternative: paste the short pointer below into `<project>/GEMINI.md` instead of using a rules file. It loads on every turn with no frontmatter. Don't do both — one install, one source.

```markdown
# PhaseLock

This project follows PhaseLock. Before acting, read:
- `.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md`
- `.agent-governance/agents/UNIVERSAL_AGENT_RULE.md`
- `.agent-governance/agents/SKILL.md`

Follow: Implement -> Verify -> Audit -> Update both trackers -> Advance.
Stop at human gates and never claim work you did not do.
```

## Check this adapter before you trust it

This adapter was written from Google's Antigravity docs, checked 2026-12-11. It was **not** verified live in Antigravity itself. Antigravity changes fast, so whoever reads this — person or AI — check these six things before using it, and say which passed and which failed:

1. The rule file is at `<project>/.agents/rules/phase-lock.md`. Not `.agent/rules/`, that folder name is old.
2. The file starts with YAML frontmatter: `trigger: always_on` and a `description`. No frontmatter, no load.
3. Open the project in Antigravity, go to **Settings → Projects → your project → Customizations** and check the rule shows up as loaded. If it doesn't, the file is in the wrong folder or the frontmatter is wrong.
4. The file is under 24,000 bytes. Over that, Antigravity truncates it.
5. All your always-on rules together stay under 20,000 tokens. Over that, Antigravity demotes the biggest files to pointers the agent reads on demand.
6. If both `GEMINI.md` and `AGENTS.md` exist, `GEMINI.md` wins. Don't install both and expect both to load.

If any of those fail, fix that first and re-check. If the docs moved, confirm the current convention at <https://antigravity.google/docs/rules-workflows> and update this file — don't work around a stale adapter.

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

## What Antigravity can and cannot do

- **Can:** edit files, run terminal commands and tests, read the repo and git state, run subagents for parallel work where the dependency graph allows it — with one coordinator reconciling trackers. Rules in `.agents/rules/` load by trigger, so a `model_decision` rule only loads when the task matches its description; `always_on` loads every turn.
- **Cannot:** do anything outside the project for you — no dashboard clicks, no billing, no device testing, no production deploy approval. Those are human gates, not Antigravity tasks.
- **Limits:** every new conversation starts from zero — nothing carries over unless it lives in a file the agent reads. That's why state lives in the trackers on disk, not in chat. Before you end a session, update both trackers, record modified files and uncommitted state, record tests run and failures, and state the exact next action. On resume, reread disk — never trust the last summary. Also: keep this rule file short and under 24 KB, or Antigravity truncates it. The full rules stay in the three core files, not here.

## Hard rules

- Never claim a test passed, a file was edited, or an action was taken if it wasn't.
- Never weaken or delete tests to get a green run.
- Never commit secrets, tokens, or customer data.
- Preserve uncommitted user changes. Never discard, reset, or clean work without explicit approval.
- Don't refactor unrelated modules or upgrade dependencies opportunistically.
- Don't silently expand scope, change public contracts, or redesign architecture. Log material changes in the decision log and changelog.
- Don't create a second tracker or a second plan. One of each.
- Don't let parallel subagents edit the same tracker or shared contract without an agreed ownership protocol.

## Installer note

`scripts/install.py` supports Antigravity: `python scripts/install.py <target> --adapter antigravity` creates `.agents/rules/phase-lock.md` with the `always_on` frontmatter and copies the three core files into `.agent-governance/`. Install by hand using the steps above if you prefer.
