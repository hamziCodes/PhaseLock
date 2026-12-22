# Agent context installation

Install the framework into a target repository so the agent working there
follows it. This only installs pointers and copies — it does not change
the framework rules. Keep the canonical files versioned and linked, and
check the target tool's current instruction-file convention before
installing, because conventions change.

The fastest route is the installer from the PhaseLock repo root:

```bash
python scripts/install.py <your-project> --adapter <name>
```

That copies the three core files into `<your-project>/.agent-governance/`
and creates the adapter pointer for that tool. If the installer doesn't
have your tool yet (Antigravity and Muse are not in it as of v2.0.0),
install by hand using the adapter file's steps instead.

## What to install

At minimum, the target project needs access to these three files:

- `framework/PHASE_BLUEPRINT_WORKFLOW.md` — the full workflow
- `agents/UNIVERSAL_AGENT_RULE.md` — the execution contract
- `agents/SKILL.md` — the reusable skill

Copy them into the project (for example under `.agent-governance/`), or
vendor this whole repository as a submodule, and point the tool's
instruction file at them. Do not copy a shortened version that drops
requirements.

## Per tool

### Cursor

- Adapter file: `agents/adapters/CURSOR.md`
- Install file: `.cursor/rules/phase-lock.mdc` (frontmatter `alwaysApply: true`)
- Installer: `python scripts/install.py <project> --adapter cursor`
- Copy the adapter into the project's `.cursor/rules/` folder. Cursor
  picks up `.mdc` rules automatically. It is only an entry point — it
  points back to the universal rule and the master workflow.

### Claude Code

- Adapter file: `agents/adapters/CLAUDE_CODE.md`
- Install file: `CLAUDE.md` at the repo root (pointer section appended)
- Installer: `python scripts/install.py <project> --adapter claude`
- Paste the pointer from the adapter into the project's `CLAUDE.md`.
  Claude Code loads it on startup. Do not paste a shortened copy of
  the rules there.

### Codex

- Adapter file: `agents/adapters/CODEX.md`
- Install file: `AGENTS.md` at the repo root (pointer section appended)
- Installer: `python scripts/install.py <project> --adapter codex`
- Paste the pointer from the adapter into the project's `AGENTS.md`.
  Codex reads it automatically.

### Gemini CLI / Gemini agents

- Adapter file: `agents/adapters/GEMINI.md`
- Install file: `GEMINI.md` at the repo root (pointer section appended)
- Installer: `python scripts/install.py <project> --adapter gemini`
- Paste the pointer from the adapter into the project's `GEMINI.md`.
  Confirm the tool's current convention first rather than assuming it.

### Google Antigravity

- Adapter file: `agents/adapters/ANTIGRAVITY.md`
- Install file: `.agents/rules/phase-lock.md` (frontmatter
  `trigger: always_on`), or `GEMINI.md` at the repo root as the simpler
  alternative — pick one, not both
- Installer: not supported yet — install by hand using the steps in the
  adapter file
- Antigravity reads `AGENTS.md` / `GEMINI.md` at the workspace root and
  modular rules from `.agents/rules/*.md` (each needs a `trigger`
  frontmatter). Verified against Google's Antigravity docs 2026-12-11;
  re-check the docs if your version behaves differently. Keep the rule
  file under 24 KB.

### Muse

- Adapter file: `agents/adapters/MUSE.md`
- Install file: `MUSE.md` at the repo root
- Installer: not supported yet — install by hand using the steps in the
  adapter file
- Muse has no verified always-on project rule file, so the install is
  manual and per session: copy this adapter to the project root as
  `MUSE.md`, copy the three core files into `.agent-governance/`, and
  tell Muse in the first message of each session to read `MUSE.md` and
  run the startup checklist.

### Any other agent

Include `agents/UNIVERSAL_AGENT_RULE.md` in the closest supported
project-level instruction file, and make the master workflow
discoverable from the project. Adapt the mechanism to the tool —
never drop a requirement because the tool lacks a feature. If the
tool cannot run a step, mark that step pending or blocked, as the
universal rule describes.

## After installing

The agent must read the project's plan directory, `EXECUTION_TRACKER.md`,
`TEST_TRACKER.md`, and the current phase file before acting, and resume
from disk after any context reset. See `agents/UNIVERSAL_AGENT_RULE.md`.
