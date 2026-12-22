#!/usr/bin/env python3
"""Install PhaseLock into a target project (one command, no network).

Usage:
    python scripts/install.py <target-dir> [--adapter cursor|claude|codex|gemini|antigravity|muse|none]
                                  [--dry-run] [--force]

Copies into <target-dir>/.agent-governance/ (relative paths preserved):
    framework/PHASE_BLUEPRINT_WORKFLOW.md
    agents/UNIVERSAL_AGENT_RULE.md, agents/SKILL.md,
    agents/NEW_PROJECT_KICKOFF_PROMPT.md
    scripts/validate_plan.py, scripts/run_phase_tests.py
    templates/plan/ (README, trackers, ADR and phase templates)

With --adapter, also creates the adapter pointer for that tool only:
    cursor      .cursor/rules/phase-lock.mdc
    claude      CLAUDE.md   (created, or pointer section appended)
    codex       AGENTS.md   (created, or pointer section appended)
    gemini      GEMINI.md   (created, or pointer section appended)
    antigravity .agents/rules/phase-lock.md (full adapter, always_on frontmatter)
    muse        MUSE.md     (full adapter, copy of agents/adapters/MUSE.md)

Safety: never overwrites an existing file unless --force is given. If
anything would be overwritten, nothing is copied and the conflicting
files are listed. Appending a pointer to an existing CLAUDE.md /
AGENTS.md / GEMINI.md is additive, not an overwrite, and is skipped
if the pointer is already there. Nothing is copied if any destination
resolves outside the target through a link, even with --force.
--dry-run prints the plan and writes nothing. Python 3 stdlib only.
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = "PhaseLock"
CORE_FILES = [
    "framework/PHASE_BLUEPRINT_WORKFLOW.md",
    "agents/UNIVERSAL_AGENT_RULE.md",
    "agents/SKILL.md",
    "agents/NEW_PROJECT_KICKOFF_PROMPT.md",
    "scripts/validate_plan.py",
    "scripts/run_phase_tests.py",
]
POINTER = """# PhaseLock

This project follows PhaseLock. Before acting, read:
- `.agent-governance/framework/PHASE_BLUEPRINT_WORKFLOW.md`
- `.agent-governance/agents/UNIVERSAL_AGENT_RULE.md`
- `.agent-governance/agents/SKILL.md`

Follow: Implement -> Verify -> Audit -> Update both trackers -> Advance.
Stop at human gates and never claim work you did not do.
"""
CURSOR_POINTER = "---\ndescription: PhaseLock universal execution contract.\nalwaysApply: true\n---\n\n" + POINTER
# (rel path in target, mode, content or None). Mode: copy / create / append.
ADAPTERS = {
    "cursor": (".cursor/rules/phase-lock.mdc", "create", CURSOR_POINTER),
    "claude": ("CLAUDE.md", "append", POINTER),
    "codex": ("AGENTS.md", "append", POINTER),
    "gemini": ("GEMINI.md", "append", POINTER),
}


def plan(target, adapter):
    """Return [(source Path|None, dest Path, mode, content|None)]."""
    gov = target / ".agent-governance"
    actions = [(ROOT / f, gov / f, "copy", None) for f in CORE_FILES]
    plan_dir = ROOT / "templates" / "plan"
    for src in sorted(plan_dir.rglob("*")):
        if src.is_file():
            actions.append((src, gov / "templates" / "plan" / src.relative_to(plan_dir), "copy", None))
    if adapter == "antigravity":
        text = (ROOT / "agents" / "adapters" / "ANTIGRAVITY.md").read_text(encoding="utf-8")
        frontmatter = '---\ntrigger: always_on\ndescription: "PhaseLock universal execution contract."\n---\n\n'
        actions.append((None, target / ".agents" / "rules" / "phase-lock.md", "create", frontmatter + text))
    elif adapter == "muse":
        text = (ROOT / "agents" / "adapters" / "MUSE.md").read_text(encoding="utf-8")
        actions.append((None, target / "MUSE.md", "create", text))
    elif adapter != "none":
        rel, mode, content = ADAPTERS[adapter]
        actions.append((None, target / rel, mode, content))
    return actions


def main():
    parser = argparse.ArgumentParser(description="Install PhaseLock into a project.")
    parser.add_argument("target", type=Path, help="Target project directory")
    parser.add_argument("--adapter", choices=["cursor", "claude", "codex", "gemini", "antigravity", "muse", "none"], default="none")
    parser.add_argument("--dry-run", action="store_true", help="Print what would happen, write nothing")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    target = args.target.resolve()
    missing = [f for f in CORE_FILES if not (ROOT / f).is_file()]
    if missing:
        print(f"error: PhaseLock source files missing: {', '.join(missing)}", file=sys.stderr)
        return 1
    if not (ROOT / "templates" / "plan").is_dir():
        print("error: templates/plan/ not found in PhaseLock repo", file=sys.stderr)
        return 1
    actions, skipped = [], []
    planned = plan(target, args.adapter)
    # A symlink or junction in the target must not carry a write outside it.
    escaping = [d for _, d, _, _ in planned if target not in d.resolve().parents]
    if escaping:
        print("error: these paths resolve outside the target (check for links):", file=sys.stderr)
        for dest in escaping:
            print(f"  {dest.relative_to(target)}", file=sys.stderr)
        return 1
    for src, dest, mode, content in planned:
        if mode == "append" and dest.is_file() and MARKER in dest.read_text(encoding="utf-8", errors="ignore"):
            skipped.append(dest)
        else:
            actions.append((src, dest, mode, content))
    conflicts = [d for _, d, m, _ in actions if m in ("copy", "create") and os.path.lexists(d) and not args.force]
    if conflicts:
        print("error: refusing to overwrite existing files (use --force):", file=sys.stderr)
        for dest in conflicts:
            print(f"  {dest.relative_to(target)}", file=sys.stderr)
        return 1
    for src, dest, mode, content in actions:
        verb = {"copy": "copy", "create": "create", "append": "append to"}[mode]
        print(f"{'would ' if args.dry_run else ''}{verb} {dest.relative_to(target)}")
    if skipped:
        for dest in skipped:
            print(f"already installed, skipped: {dest.relative_to(target)}")
    if args.dry_run:
        return 0
    for src, dest, mode, content in actions:
        dest.parent.mkdir(parents=True, exist_ok=True)
        if mode == "copy":
            shutil.copy2(src, dest)
        elif mode == "create":
            dest.write_text(content, encoding="utf-8")
        else:  # append
            with dest.open("a", encoding="utf-8") as fh:
                if dest.stat().st_size:
                    fh.write("\n")
                fh.write(content)
    print("\nNext step: fill in .agent-governance/agents/NEW_PROJECT_KICKOFF_PROMPT.md")
    print("and give it to your agent with the project brief. Do not start feature")
    print("coding first — the first deliverable is the audit and planning baseline.")
    print("Check the plan with: python .agent-governance/scripts/validate_plan.py project_plan --strict")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
