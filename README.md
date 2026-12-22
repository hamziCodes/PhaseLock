# PhaseLock

**A model-agnostic framework for planning, governing and executing complex software projects with AI coding agents.**

[![Framework](https://img.shields.io/badge/framework-model--agnostic-2563eb)](https://github.com/hamziCodes/PhaseLock)
[![Workflow](https://img.shields.io/badge/workflow-phase--gated-16a34a)](https://github.com/hamziCodes/PhaseLock/blob/main/framework/PHASE_BLUEPRINT_WORKFLOW.md)
[![State](https://img.shields.io/badge/state-disk--first-7c3aed)](https://github.com/hamziCodes/PhaseLock/blob/main/agents/UNIVERSAL_AGENT_RULE.md)
[![Version](https://img.shields.io/badge/version-2.1.1-64748b)](CHANGELOG.md)

PhaseLock turns product briefs, existing repositories and system architectures into granular, auditable, context-reset-resilient implementation programmes.

It is designed for applications, SaaS products, SDKs, APIs, AI/ML systems, monorepos, developer tools, infrastructure and substantial refactors.

The framework is **not tied to a particular AI model or IDE**. GPT, Claude, Gemini, Cursor, Codex, other agents and human engineering teams can use the same core requirements. Native adapters only translate the standard into each environment's instruction mechanism.

---

## Why this exists

AI coding workflows often fail for reasons that have little to do with code generation:

- The agent starts coding before understanding the repository.
- A roadmap contains broad milestones instead of executable work.
- Important setup and integration boilerplate is skipped.
- Requirements, assumptions and decisions become mixed together.
- Tests are described vaguely or postponed until the end.
- An agent marks work complete without running verification.
- Context resets cause the agent to repeat work or forget decisions.
- Human actions such as credentials, dashboard setup or hardware testing are guessed or bypassed.
- Scope expands without approval.
- A plan exists only in chat and cannot reliably govern a long-running build.

PhaseLock addresses these failure modes through deep audit, granular phases, mandatory phase specifications, disk-first trackers, explicit human gates, evidence-based verification and a universal agent execution contract.

## The core idea

A project is governed by four connected layers:

1. **Master workflow** — defines how the project is audited, planned, decomposed and brought to production.
2. **Agent skill** — teaches a capable agent when and how to apply the framework.
3. **Kickoff prompt** — starts a new project using the standard.
4. **Universal agent rule** — governs execution across models and tools, including context resets.

The project itself then contains its own plan directory, phase specifications, trackers, tests and evidence.

```mermaid
flowchart TD
    A[Product brief or existing repository] --> B[Deep audit and baseline]
    B --> C[Requirements and architecture]
    C --> D[Granular phases — count follows the job]
    D --> E[Phase specifications and dependency map]
    E --> F[Execution and test trackers]
    F --> G[Implement current phase]
    G --> H[Run exact verification]
    H --> I[Security, architecture and boundary audit]
    I --> J[Update trackers and evidence]
    J --> K{Exit criteria passed?}
    K -- No --> G
    K -- Human decision required --> L[Human intervention gate]
    L --> G
    K -- Yes --> M[Advance to next eligible phase]
    M --> G
```

---

## Repository contents

```text
PhaseLock/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── CHANGELOG.md
├── VERSION
├── framework/
│   └── PHASE_BLUEPRINT_WORKFLOW.md
├── agents/
│   ├── UNIVERSAL_AGENT_RULE.md
│   ├── SKILL.md
│   ├── NEW_PROJECT_KICKOFF_PROMPT.md
│   └── adapters/
│       ├── CURSOR.md
│       ├── CLAUDE_CODE.md
│       ├── CODEX.md
│       ├── GEMINI.md
│       ├── ANTIGRAVITY.md
│       └── MUSE.md
├── docs/
│   └── MIGRATION.md
├── templates/
│   ├── agent-context/
│   └── plan/
│       ├── README.md
│       ├── REQUIREMENTS_TEMPLATE.md
│       ├── ARCHITECTURE_TEMPLATE.md
│       ├── AUDIT_REPORT_TEMPLATE.md
│       ├── RISK_REGISTER_TEMPLATE.md
│       ├── DECISION_LOG_TEMPLATE.md
│       ├── DEPENDENCY_MAP_TEMPLATE.md
│       ├── EXECUTION_TRACKER_TEMPLATE.md
│       ├── TEST_TRACKER_TEMPLATE.md
│       ├── METRICS_TRACKER_TEMPLATE.md
│       ├── ADR_TEMPLATE.md
│       └── phases/
│           └── PHASE_TEMPLATE.md
├── examples/
│   ├── TRACEABILITY_EXAMPLE.md
│   ├── case-study-server-phase.md
│   └── worked-example/
├── scripts/
│   ├── install.py
│   ├── validate_framework.py
│   ├── validate_plan.py
│   └── run_phase_tests.py
└── .github/
    ├── ISSUE_TEMPLATE/
    └── workflows/
```

### The four core artefacts

| Artefact | Purpose |
|---|---|
| `framework/PHASE_BLUEPRINT_WORKFLOW.md` | Full engineering methodology and mandatory planning standard |
| `agents/SKILL.md` | Reusable skill definition for capable AI agents |
| `agents/NEW_PROJECT_KICKOFF_PROMPT.md` | Copy/paste instructions for a new project |
| `agents/UNIVERSAL_AGENT_RULE.md` | Model- and tool-agnostic execution contract |

### Native adapters

Each adapter is a real, usable file: exact install file, copy-paste contents, startup checklist, what the tool can and cannot do. They point to the universal contract and translate its requirements into a platform's project instruction mechanism. They are not separate, weaker versions of the framework.

- Cursor: `agents/adapters/CURSOR.md` → `.cursor/rules/phase-lock.mdc`
- Claude Code: `agents/adapters/CLAUDE_CODE.md` → `CLAUDE.md`
- Codex: `agents/adapters/CODEX.md` → `AGENTS.md`
- Gemini CLI / agents: `agents/adapters/GEMINI.md` → `GEMINI.md`
- Google Antigravity: `agents/adapters/ANTIGRAVITY.md` → `.agents/rules/phase-lock.md`
- Muse: `agents/adapters/MUSE.md` → `MUSE.md`

Always verify the target tool's current instruction-file convention before installing an adapter. Tool conventions change; the universal standard should not.

---

## Quick start

### 1. Add the framework to your repository

You can use this repository as a reference, copy it as a submodule, or vendor the required files into your project.

The installer does it for you (you need Git and Python 3):

```bash
git clone https://github.com/hamziCodes/PhaseLock.git
cd PhaseLock
python scripts/install.py <your-project> --adapter claude
```

Adapters: `cursor`, `claude`, `codex`, `gemini`, `antigravity`, `muse`, `none`. Add `--dry-run` to preview.

Or vendor by hand:

```text
your-project/
├── .agent-governance/
│   ├── framework/
│   │   └── PHASE_BLUEPRINT_WORKFLOW.md
│   ├── agents/
│   │   ├── UNIVERSAL_AGENT_RULE.md
│   │   ├── SKILL.md
│   │   └── NEW_PROJECT_KICKOFF_PROMPT.md
│   ├── templates/plan/
│   └── scripts/              # validate_plan.py, run_phase_tests.py
├── AGENTS.md                  # or the native instruction file for your tool
└── ...
```

You may choose another location. Keep the master workflow and universal rule discoverable, versioned and available to every agent working on the project.

### 2. Give the agent the kickoff prompt

Open `agents/NEW_PROJECT_KICKOFF_PROMPT.md`, fill in the project intake fields and provide it to the agent together with the repository or project brief.

Do not ask the agent to begin feature coding immediately. The first deliverable is the audit and planning baseline.

### 3. Approve the architecture and phase plan

Review:
- Audit report.
- Requirements register.
- Architecture and ADRs.
- Phase count and titles.
- Dependency graph.
- Human intervention gates.
- Acceptance and test strategy.

The agent should not treat proposed decisions as approved decisions.

### 4. Create the project plan directory

The agent should create a dedicated directory, normally `project_plan/`, using the supplied templates.

At minimum it must contain:
- `EXECUTION_TRACKER.md`
- `TEST_TRACKER.md`
- One file per phase.
- Requirements, architecture, risk, decision and dependency records.
- Evidence and verification scripts where appropriate.

Then check the plan, from your project root:

```bash
python .agent-governance/scripts/validate_plan.py project_plan --strict
```

It catches structural gaps (missing tests or evidence, unknown IDs, tracker drift). It cannot tell whether the plan is a good one or whether a recorded result is true.

### 5. Execute one phase at a time

The universal execution loop is:

**Implement → Verify → Audit → Update Trackers → Advance**

Do not move to the next phase until the current phase is verified or explicitly blocked/deferred under an approved decision.

### 6. Resume after context reset

The agent must read the project plan and both trackers from disk before acting. The repository state and evidence outrank chat summaries or model memory.

---

## The non-negotiable standard

The full rules live in `framework/PHASE_BLUEPRINT_WORKFLOW.md` — that file is the canonical source, this README is a summary. In short:

- **Deep audit first.** Inspect the real code before planning. No invented facts.
- **Phase count follows the job.** Small 3–5 (Lite mode), medium 8–15, large 15+ with no cap, in rolling batches of 8–10. Never invent phases to hit a number. Old 15–40 plans stay valid.
- **Every phase has all 15 anatomy sections** (workflow §7). In Lite mode the short ones may be one line, with a reason.
- **Disk-first trackers.** `EXECUTION_TRACKER.md` is the single source of truth for phase state. `TEST_TRACKER.md` maps phases to exact test scripts, commands, assertions and evidence.
- **Human gates.** Credentials, dashboard setup, hardware tests, destructive actions and release decisions are gated. No fake workarounds.
- **Evidence-based completion.** A phase is not `VERIFIED` because an agent says so. It needs actual test results, audits, acceptance evidence and tracker updates.

---

## Status vocabulary

| Status | Meaning |
|---|---|
| `PENDING` | Not started |
| `IN_PROGRESS` | Currently being implemented |
| `BLOCKED_HUMAN` | Requires human action, decision, access or approval |
| `BLOCKED_TECHNICAL` | Blocked by unresolved technical dependency/failure |
| `READY_FOR_VERIFICATION` | Implementation claimed complete; checks not yet passed |
| `VERIFIED` | Required tests, audits and acceptance criteria passed with evidence |
| `REOPENED` | Previously verified work invalidated by regression or change |
| `DEFERRED` | Removed from current scope through an approved decision |

Do not substitute `DONE` or a checked box for `VERIFIED`.

---

## Model-agnostic design

The framework defines **what must happen**, not which vendor tool must be used.

An agent adapts its mechanism while preserving the requirement — no terminal means commands stay pending, no hardware means a human gate, no persistent memory means disk-first trackers. The full adaptation rules are in `agents/UNIVERSAL_AGENT_RULE.md` §2.

**Adapt the mechanism, never silently discard the requirement.**

---

## Industry-standard engineering extensions

The master workflow ( §13) adds proportionate controls for security, privacy, migrations, CI/CD, observability, performance, accessibility, release and AI/ML — apply them where relevant, mark N/A with a reason where not. They are labelled as industry-standard additions in the workflow, separate from the mandatory rules.

---

## Validation

There are two scripts. To check this repository itself:

```bash
python scripts/validate_framework.py
```

It checks that the core documents exist and that the workflow, skill, universal rule, phase template and trackers contain required sections. It validates framework structure, not the correctness of a specific project's implementation.

To check a project's plan:

```bash
python scripts/validate_plan.py <plan-dir-or-project-root> --strict
```

It flags missing sections, test commands and acceptance criteria; `VERIFIED` phases with no test or evidence entry, failing tests, a missing evidence file or an unverified prerequisite; unknown, duplicate or circular IDs; bad statuses, tracker drift and broken `.md` links.

To run the tests the plan declares, and record what happened:

```bash
python scripts/run_phase_tests.py <plan-dir>          # list, runs nothing
python scripts/run_phase_tests.py <plan-dir> --run    # executes the plan's commands: read them first
python scripts/run_phase_tests.py <plan-dir> --check  # fails if code changed since the run
```

`--run` writes `TEST_RUNS.md` with the commit, the time and each result. A command that runs zero tests fails. Command output is not copied into the record.

`validate_plan.py` reads text only. It does not run your tests, open commits or URLs, check the v2.1 metadata fields, or judge whether the plan is a good one. A clean pass is not proof the work was done.

---

## Customization and extension

Projects may add:
- Domain-specific phase anatomy.
- Regulatory or compliance controls.
- Language/framework-specific test requirements.
- Additional status fields.
- CI policy and security scanning.
- Team-specific review and approval rules.
- Native agent adapters.

Projects must not remove the core audit, phase anatomy, human gates, tracker, evidence or context-reset requirements without an explicit, documented framework fork or approved exception.

### Framework vs project plan

Do not commit project-specific secrets, private customer data or confidential implementation details into this public framework repository. Instantiate the templates inside the relevant private or public project repository as appropriate.

---

## Versioning policy

This repository uses semantic versioning:

- **MAJOR** — incompatible changes to mandatory workflow, phase anatomy, tracker schema or universal agent contract.
- **MINOR** — backward-compatible additions, new templates, adapters or optional controls.
- **PATCH** — clarifications, typo fixes and non-breaking corrections.

See `CHANGELOG.md`. Record any project adopting a new major version and review tracker/template migrations.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions should improve clarity, testability, portability and safety without weakening the mandatory execution contract.

## Security

See [SECURITY.md](SECURITY.md). Do not submit secrets, customer data or private repository contents in issues.

## License

MIT — see [LICENSE](LICENSE). Use it, change it, ship it, even in commercial work. Keep the copyright notice in any copy. That is the whole deal.

---

## Guiding contract

The governing contract lives in the workflow (§17) and the universal rule (§15) — one place to read it, not three. In one line: audit what exists, plan granularly, verify with evidence before advancing, and never claim work you did not do.
