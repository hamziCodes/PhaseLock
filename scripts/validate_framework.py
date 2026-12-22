#!/usr/bin/env python3
"""Validate the structure and mandatory sections of PhaseLock."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

# Gap 2: the last four entries land in Gaps 3 and 5. This commit must land
# AFTER those two, or this check fails on the missing files. Do not trim
# the list to make it pass early.
REQUIRED_FILES = [
    "README.md",
    "framework/PHASE_BLUEPRINT_WORKFLOW.md",
    "agents/UNIVERSAL_AGENT_RULE.md",
    "agents/SKILL.md",
    "agents/NEW_PROJECT_KICKOFF_PROMPT.md",
    "agents/adapters/CURSOR.md",
    "agents/adapters/CLAUDE_CODE.md",
    "agents/adapters/CODEX.md",
    "agents/adapters/GEMINI.md",
    "agents/adapters/ANTIGRAVITY.md",
    "agents/adapters/MUSE.md",
    "templates/plan/phases/PHASE_TEMPLATE.md",
    "templates/plan/EXECUTION_TRACKER_TEMPLATE.md",
    "templates/plan/TEST_TRACKER_TEMPLATE.md",
    "templates/plan/METRICS_TRACKER_TEMPLATE.md",
    "templates/plan/ADR_TEMPLATE.md",
    "CHANGELOG.md",
    "VERSION",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "docs/MIGRATION.md",
    "scripts/validate_plan.py",
    "scripts/run_phase_tests.py",
]

REQUIRED_PHASE_SECTIONS = [
    "Control metadata",
    "Objective and scope",
    "Preflight",
    "Core logic",
    "tech stack",
    "Architectural deep dive",
    "Hardware and environment",
    "Ambiguity flags",
    "Ordered implementation tasks",
    "Test script specifications",
    "Security",
    "Acceptance criteria",
    "Rollback",
    "Documentation",
    "Phase closure report",
]

# Files whose 15-40 mentions are history, not live rules: the changelog is a
# record of past versions, the case study looks back at a v1 plan, and the
# migration guide only ever describes the retired v1 rule.
PHASE_COUNT_HISTORY_FILES = {
    "CHANGELOG.md",
    "examples/case-study-server-phase.md",
    "docs/MIGRATION.md",
}

# A 15-40 mention is fine when the line itself frames the rule as gone,
# old, or grandfathered. Anything else states it as a live rule. The
# markers are deliberately about past-tense framing — a live rule reads
# like "plans must have 15-40 phases", which matches none of them.
PHASE_COUNT_PATTERN = re.compile(r"15\s*[–—-]\s*40|15\s+to\s+40\s+phases?", re.IGNORECASE)
PHASE_COUNT_GRANDFATHERED = (
    "is gone",
    "stay valid",
    "stays valid",
    "there was no",
    "no longer",
    "old ",
    "was ",
    "were ",
    "v1",
    "used to",
    "previously",
    "retrospective",
    "historical",
)

# Docs that must agree with the workflow on phase count: they need to say
# the count rolls and that small jobs use Lite mode.
PHASE_COUNT_DOCS = [
    "README.md",
    "agents/SKILL.md",
    "agents/UNIVERSAL_AGENT_RULE.md",
    "agents/NEW_PROJECT_KICKOFF_PROMPT.md",
]

# Files that only exist once Gaps 3 and 5 land. Named in the failure note
# so the commit order is obvious when this check runs too early.
GAP_3_AND_5_FILES = [
    "agents/adapters/ANTIGRAVITY.md",
    "agents/adapters/MUSE.md",
    "docs/MIGRATION.md",
    "scripts/validate_plan.py",
]


def check_phase_count_rule(warnings):
    """Warn if the old hard 15-40 rule survives anywhere it shouldn't."""
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel in PHASE_COUNT_HISTORY_FILES:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        for lineno, line in enumerate(lines, 1):
            if not PHASE_COUNT_PATTERN.search(line):
                continue
            lowered = line.lower()
            if any(marker in lowered for marker in PHASE_COUNT_GRANDFATHERED):
                continue
            warnings.append(
                f"{rel}:{lineno}: still states the old 15-40 phase count as a rule. "
                "The job decides the count now (workflow §6.0)."
            )


def check_phase_count_consistency(warnings):
    """Warn if a core doc contradicts the workflow on phase count."""
    for rel in PHASE_COUNT_DOCS:
        path = ROOT / rel
        if not path.is_file():
            continue  # Already reported as a missing required file.
        text = path.read_text(encoding="utf-8").lower()
        for word in ("rolling", "lite"):
            if word not in text:
                warnings.append(
                    f"{rel}: doesn't mention '{word}' — it can read like the old "
                    "fixed phase count still applies. Match the workflow (§6.0, §6.5)."
                )


def main() -> int:
    errors = []
    warnings = []
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    phase_template = ROOT / "templates/plan/phases/PHASE_TEMPLATE.md"
    if phase_template.exists():
        content = phase_template.read_text(encoding="utf-8").lower()
        for section in REQUIRED_PHASE_SECTIONS:
            if section.lower() not in content:
                errors.append(f"Phase template missing section: {section}")

    universal = ROOT / "agents/UNIVERSAL_AGENT_RULE.md"
    if universal.exists():
        content = universal.read_text(encoding="utf-8").lower()
        for phrase in ["implement", "verify", "audit", "update trackers", "advance"]:
            if phrase not in content:
                errors.append(f"Universal rule missing execution-loop concept: {phrase}")

    workflow = ROOT / "framework/PHASE_BLUEPRINT_WORKFLOW.md"
    if workflow.exists():
        content = workflow.read_text(encoding="utf-8")
        if len(content) < 10000:
            errors.append("Master workflow appears unexpectedly short; review for accidental truncation.")

    check_phase_count_rule(warnings)
    check_phase_count_consistency(warnings)

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        missing_gap_files = [rel for rel in GAP_3_AND_5_FILES if not (ROOT / rel).is_file()]
        if missing_gap_files:
            print(
                "Note: these files land in Gaps 3 and 5 — this check fails until "
                f"those land, so land this commit after them: {', '.join(missing_gap_files)}."
            )
        if warnings:
            print(f"Also {len(warnings)} warning(s):")
            for warning in warnings:
                print(f"- {warning}")
        return 1

    if warnings:
        print(f"VALIDATION PASSED with {len(warnings)} warning(s) — fix them, don't ignore them.")
        for warning in warnings:
            print(f"- {warning}")
    else:
        print(f"VALIDATION PASSED — {len(REQUIRED_FILES)} required files and core sections present.")
    print("Note: this validates framework structure, not the quality of an individual project plan.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
