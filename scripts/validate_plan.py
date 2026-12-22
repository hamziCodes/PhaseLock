#!/usr/bin/env python3
"""Check a PhaseLock project plan for vague tasks, missing tests, tracker drift and broken links.

Usage:
    python scripts/validate_plan.py <plan-dir> [--strict]

<plan-dir> is a project_plan/ directory, or a project root that contains
one. Default mode lists warnings and exits 0. --strict exits 1 if there
is any warning.

Old v1 plans (15-40 phases, planned up front) stay valid: the phase
count never fails this check, in either mode. It shows up as a note only.

Python 3 stdlib only.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

VAGUE_PHRASES = [
    "implement backend",
    "add authentication",
    "test everything",
    "make it work",
    "connect api",
    "add proper validation",
]

# Lines that quote a vague phrase to forbid it, not to use it as a task.
VAGUE_GUARDS = ("do not", "don't", "never ", "avoid ", "no vague")

VALID_STATUSES = {
    "PENDING",
    "IN_PROGRESS",
    "BLOCKED_HUMAN",
    "BLOCKED_TECHNICAL",
    "READY_FOR_VERIFICATION",
    "VERIFIED",
    "REOPENED",
    "DEFERRED",
}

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

PHASE_ID_RE = re.compile(r"PHASE_\d+")
DECLARED_ID_RE = re.compile(r"Phase ID:\s*(PHASE_\d+)")
HEADING_RE = re.compile(r"^##\s+(?:(\d+)\.)?\s*(.+?)\s*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
REF_LINK_RE = re.compile(r"(?m)^\[[^\]]+\]:\s*(\S+)")
NUMBERED_ITEM_RE = re.compile(r"(?m)^\s*\d+\.\s+\S")

# First word of a backticked span that marks it as a runnable command.
COMMAND_RUNNERS = {
    "pytest", "python", "python3", "node", "npm", "npx", "pnpm", "yarn", "bun",
    "cargo", "go", "mvn", "gradle", "dotnet", "make", "bash", "sh", "ruff",
    "mypy", "tsc", "eslint", "jest", "vitest", "playwright", "cypress", "tox",
    "hatch", "uv", "pip", "docker", "kubectl", "terraform", "ansible", "git",
    "curl", "wget", "sqlite3", "psql", "mysql", "redis-cli", "mongo", "mongosh",
    "java", "javac", "ruby", "bundle", "rake", "rails", "php", "composer",
    "swift", "xcodebuild", "flutter", "dart", "deno", "poetry", "pipenv",
    "conda", "nix", "bazel", "buck", "cmake", "ctest",
}

TABLE_PLACEHOLDERS = {"", "—", "-", "none", "n/a", "tbd", "todo", "..."}


def read_text(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def vague_phrase_re(phrase):
    return re.compile(r"\b" + r"\s+".join(map(re.escape, phrase.split())) + r"\b", re.IGNORECASE)


VAGUE_RES = [(phrase, vague_phrase_re(phrase)) for phrase in VAGUE_PHRASES]


def split_sections(text):
    """Return [(number|None, title, text)] for each ## heading in order."""
    sections = []
    current = None
    for line in text.splitlines():
        match = HEADING_RE.match(line)
        if match:
            if current is not None:
                sections.append(current)
            number = int(match.group(1)) if match.group(1) else None
            current = [number, match.group(2), []]
        elif current is not None:
            current[2].append(line)
    if current is not None:
        sections.append(current)
    return [(number, title, "\n".join(lines)) for number, title, lines in sections]


def find_section(sections, number, title_words):
    """Section text by number, falling back to a heading that names it."""
    for num, _title, text in sections:
        if num == number:
            return text
    for _num, title, text in sections:
        if all(word in title.lower() for word in title_words):
            return text
    return ""


# Leading `NAME=value ` or `$env:NAME=value;` before the actual command.
ENV_PREFIX_RE = re.compile(
    r"""^(?:\$env:\w+\s*=\s*(?:'[^']*'|"[^"]*"|[^\s;]+)\s*(?:;\s*|$)"""
    r"""|[A-Za-z_]\w*=(?:'[^']*'|"[^"]*"|\S*)\s+)+"""
)


def has_test_command(section_text):
    """True if the test section names at least one runnable command."""
    if not section_text:
        return False
    spans = re.findall(r"`([^`\n]+)`", section_text)
    for block in re.findall(r"(?ms)^[ \t]*```[\w-]*[ \t]*\n(.*?)^[ \t]*```", section_text):
        spans += [line.strip().removeprefix("$ ") for line in block.splitlines()]
    for span in spans:
        span = ENV_PREFIX_RE.sub("", span.strip())
        if not span:
            continue
        if span.startswith("./") or span.startswith("/"):
            return True
        first = span.split()[0].lower().lstrip("./")
        if first in COMMAND_RUNNERS:
            return True
    lines = section_text.splitlines()
    command_col = None
    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in stripped.strip("|").split("|")]
        lowered = [c.lower() for c in cells]
        if command_col is None and any(c.endswith("command") for c in lowered):
            command_col = next(i for i, c in enumerate(lowered) if c.endswith("command"))
            continue
        if command_col is None:
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue  # Table separator row.
        if command_col < len(cells):
            value = cells[command_col].strip()
            if value.lower() not in TABLE_PLACEHOLDERS and not value.startswith("<"):
                return True
    return False


def has_acceptance_criteria(section_text):
    """True if the exit-gate section has a real criterion, not a blank list."""
    if not section_text:
        return False
    if NUMBERED_ITEM_RE.search(section_text):
        return True
    return "[x]" in section_text.lower()


def check_phase_file(path, warnings):
    """Vague phrases, missing test commands, missing criteria, missing sections."""
    text = read_text(path)
    name = path.name
    sections = split_sections(text)
    titles = [title for _, title, _ in sections]
    has_numbered = any(number is not None for number, _, _ in sections)

    for phrase, pattern in VAGUE_RES:
        for lineno, line in enumerate(text.splitlines(), 1):
            if not pattern.search(line):
                continue
            if any(guard in line.lower() for guard in VAGUE_GUARDS):
                continue
            warnings.append(
                f"{name}:{lineno}: vague task — '{phrase}'. Say what to build, "
                "which files, and how to check it."
            )

    test_section = find_section(sections, 10, ["test script"])
    if not has_test_command(test_section):
        warnings.append(
            f"{name}: no test command in §10. Name the exact command to run, "
            "or the phase can't be verified."
        )

    criteria_section = find_section(sections, 12, ["acceptance criteria"])
    if not has_acceptance_criteria(criteria_section):
        warnings.append(
            f"{name}: no acceptance criteria in §12. Add binary criteria "
            "so VERIFIED means something checkable."
        )

    for number, title, body in sections:
        required = any(key.lower() in title.lower() for key in REQUIRED_PHASE_SECTIONS)
        if number is not None and required and not body.strip():
            warnings.append(
                f"{name}: §{number} '{title}' is empty. Write it, or one line with a reason."
            )

    # Headings decide. Full-text matching is only a fallback for phase files
    # that don't number their headings at all — a passing mention of
    # "rollback" in prose is not the rollback section.
    full_text = text.lower()
    missing = []
    for section in REQUIRED_PHASE_SECTIONS:
        key = section.lower()
        if any(key in title.lower() for title in titles):
            continue
        if not has_numbered and key in full_text:
            continue
        missing.append(section)
    if missing:
        warnings.append(
            f"{name}: missing phase anatomy section(s): {', '.join(missing)}. "
            "Every phase needs all 15 — one line with a reason counts in Lite mode."
        )


def check_row_widths(path, warnings):
    """A table row with more or fewer cells than its header is corrupted."""
    width = None
    for lineno, line in enumerate(read_text(path).splitlines(), 1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            width = None
            continue
        count = len(re.split(r"(?<!\\)\|", stripped.strip("|")))
        if width is None:
            width = count
        elif count != width:
            warnings.append(f"{path.name}:{lineno}: row has {count} cells, the header has {width}.")


def parse_tracker(path):
    """Return [(phase_id, status, lineno, proof)] from the tracker phase table.

    proof maps "tests"/"evidence" to that cell, only for columns that exist.
    """
    rows = []
    status_col = None
    proof_cols = {}
    for lineno, line in enumerate(read_text(path).splitlines(), 1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in re.split(r"(?<!\\)\|", stripped.strip("|"))]
        lowered = [c.lower() for c in cells]
        if "phase" in lowered and "status" in lowered:
            status_col = lowered.index("status")
            proof_cols = {n: lowered.index(n) for n in ("tests", "evidence") if n in lowered}
            continue
        if not cells or not re.fullmatch(r"PHASE_\d+", cells[0]):
            continue
        if status_col is not None and status_col < len(cells):
            status = cells[status_col]
        elif len(cells) > 2:
            status = cells[2]
        else:
            status = ""
        proof = {n: cells[i] if i < len(cells) else "" for n, i in proof_cols.items()}
        rows.append((cells[0], status, lineno, proof))
    return rows


# A relative path with a folder and an extension. URLs don't match.
EVIDENCE_PATH_RE = re.compile(
    r"(?<![\w:/.\\-])(?:[\w.-]+[/\\])+[\w.-]+\.(?:log|txt|md|json|xml|html|png|jpg|csv)(?![\w/\\])"
)


def evidence_roots(plan_dir):
    """Where an evidence path may be relative to: plan, its parent, the repo root."""
    repo = [p for p in plan_dir.parents if (p / ".git").exists()][:1]
    return [plan_dir, plan_dir.parent] + repo


def check_tracker(plan_dir, file_ids, warnings):
    tracker = plan_dir / "EXECUTION_TRACKER.md"
    if not tracker.is_file():
        warnings.append(
            "No EXECUTION_TRACKER.md in the plan dir — can't check tracker "
            "against phase files. Add one; it's the source of truth."
        )
        return
    check_row_widths(tracker, warnings)
    rows = parse_tracker(tracker)
    if not rows:
        warnings.append("EXECUTION_TRACKER.md has no phase rows. Add one row per phase.")
        return
    tracker_ids = [row[0] for row in rows]
    if any(s == "VERIFIED" and "evidence" not in p for _, s, _, p in rows):
        warnings.append(
            "EXECUTION_TRACKER.md has VERIFIED phases but no Evidence column. Add one."
        )
    for phase_id, status, lineno, proof in rows:
        if status == "VERIFIED":
            for column, value in proof.items():
                if value.lower() in TABLE_PLACEHOLDERS | {"not run"}:
                    warnings.append(
                        f"EXECUTION_TRACKER.md:{lineno}: {phase_id} is VERIFIED but its "
                        f"{column.title()} cell is empty. Record it or change the status."
                    )
        if not status:
            warnings.append(
                f"EXECUTION_TRACKER.md:{lineno}: {phase_id} has no status set. "
                "Use one of PENDING, IN_PROGRESS, BLOCKED_HUMAN, BLOCKED_TECHNICAL, "
                "READY_FOR_VERIFICATION, VERIFIED, REOPENED, DEFERRED."
            )
        elif status not in VALID_STATUSES:
            warnings.append(
                f"EXECUTION_TRACKER.md:{lineno}: {phase_id} status '{status}' isn't "
                "in the vocabulary. Use PENDING, IN_PROGRESS, BLOCKED_HUMAN, "
                "BLOCKED_TECHNICAL, READY_FOR_VERIFICATION, VERIFIED, REOPENED or DEFERRED."
            )
    for phase_id, status, lineno, proof in rows:
        if status == "VERIFIED" and re.search(r"\b[1-9]\d*\s+(failed|failing|failures?)\b", proof.get("tests", ""), re.I):
            warnings.append(
                f"EXECUTION_TRACKER.md:{lineno}: {phase_id} is VERIFIED with failing tests."
            )
    for phase_id, status, lineno, proof in rows:
        if status != "VERIFIED":
            continue
        for found in EVIDENCE_PATH_RE.findall(proof.get("evidence", "")):
            relative = found.replace("\\", "/")
            if not any((root / relative).is_file() for root in evidence_roots(plan_dir)):
                warnings.append(
                    f"EXECUTION_TRACKER.md:{lineno}: {phase_id} evidence '{found}' doesn't exist."
                )
    for phase_id, count in Counter(tracker_ids).items():
        if count > 1:
            warnings.append(
                f"EXECUTION_TRACKER.md: {phase_id} appears {count} times. "
                "One row per phase."
            )
    tracker_set = set(tracker_ids)
    for phase_id in sorted(tracker_set - file_ids):
        warnings.append(
            f"EXECUTION_TRACKER.md lists {phase_id}, but there's no phase file for it."
        )
    for phase_id in sorted(file_ids - tracker_set):
        warnings.append(
            f"{phase_id} has a phase file but no EXECUTION_TRACKER.md row. Add one."
        )


def check_metrics(plan_dir, warnings):
    """If METRICS_TRACKER.md exists, a PASS row needs its proof."""
    columns = None
    for lineno, line in enumerate(read_text(plan_dir / "METRICS_TRACKER.md").splitlines(), 1):
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        lowered = [c.lower() for c in cells]
        if "metric" in lowered and "result" in lowered:
            columns = lowered
            continue
        if columns is None:
            continue
        row = dict(zip(columns, cells))
        if row.get("result", "").upper() != "PASS":
            continue
        for column in ("dataset hash", "value", "commit"):
            if row.get(column, "").lower() in TABLE_PLACEHOLDERS:
                warnings.append(
                    f"METRICS_TRACKER.md:{lineno}: '{row.get('metric', '')}' is PASS "
                    f"but has no {column}."
                )


def check_encoding(plan_dir, warnings):
    for path in sorted(plan_dir.rglob("*.md")):
        try:
            path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            warnings.append(f"{path.relative_to(plan_dir)}: not valid UTF-8. Re-save it as UTF-8.")


def check_links(plan_dir, warnings):
    """Warn on internal .md links that point at files that don't exist."""
    for path in sorted(plan_dir.rglob("*.md")):
        for lineno, line in enumerate(read_text(path).splitlines(), 1):
            targets = LINK_RE.findall(line) + REF_LINK_RE.findall(line)
            for target in targets:
                if re.match(r"(?i)(https?:|mailto:|#|/)", target):
                    continue
                target_path = target.split("#")[0].split("?")[0]
                if not target_path.lower().endswith(".md"):
                    continue
                if "*" in target_path or "<" in target_path or ">" in target_path:
                    continue
                resolved = (path.parent / target_path).resolve()
                if not resolved.is_file():
                    warnings.append(
                        f"{path.relative_to(plan_dir)}:{lineno}: broken link to "
                        f"'{target_path}' — that file doesn't exist."
                    )


def metadata_ids(text, label, id_pattern):
    """Ids on a `- Label:` line and its indented continuation lines."""
    match = re.search(rf"(?m)^[-*]\s*{label}:(.*(?:\n[ \t]+\S.*)*)", text)
    if not match:
        return []
    value = re.sub(r"<[^>]*>", "", match.group(1))
    return sorted(set(re.findall(id_pattern, value)))


def check_requirement_ids(plan_dir, warnings):
    """Warn when one table defines the same requirement id twice."""
    headings, table = [], set()
    for line in read_text(plan_dir / "REQUIREMENTS.md").splitlines():
        heading = re.match(r"#{2,4}\s+([A-Z]+-\d+)\b", line)
        if heading:
            headings.append(heading.group(1))
        if not line.lstrip().startswith("|"):
            table = set()
            continue
        first = line.strip().strip("|").split("|")[0].strip(" `*")
        if re.fullmatch(r"[A-Z]+-\d+", first):
            if first in table:
                warnings.append(f"REQUIREMENTS.md: {first} is defined twice.")
            table.add(first)
    for req, count in Counter(headings).items():
        if count > 1:
            warnings.append(f"REQUIREMENTS.md: {req} is defined twice.")


def check_references(plan_dir, phase_files, file_ids, warnings):
    """Warn on prerequisite and requirement ids that don't exist."""
    check_requirement_ids(plan_dir, warnings)
    requirements_file = plan_dir / "REQUIREMENTS.md"
    requirements = None
    if requirements_file.is_file():
        requirements = set(re.findall(r"\b[A-Z]+-\d+\b", read_text(requirements_file)))
    prefixes = {r.split("-")[0] for r in requirements or ()}
    status = {row[0]: row[1] for row in parse_tracker(plan_dir / "EXECUTION_TRACKER.md")}
    graph = {}
    for path in phase_files:
        match = PHASE_ID_RE.match(path.name)
        if match:
            graph[match.group(0)] = metadata_ids(read_text(path), "Prerequisites", r"PHASE_\d+")
    done = set()
    for start in sorted(graph):
        stack, trail = [(start, False)], []
        while stack:
            node, leaving = stack.pop()
            if leaving:
                trail.pop()
                done.add(node)
            elif node in trail:
                loop = trail[trail.index(node):] + [node]
                warnings.append("Prerequisites are circular: " + " -> ".join(loop) + ".")
                done.update(loop)
            elif node not in done:
                trail.append(node)
                stack.append((node, True))
                stack.extend((n, False) for n in graph.get(node, ()))
    for path in phase_files:
        text = read_text(path)
        for phase_id in metadata_ids(text, "Prerequisites", r"PHASE_\d+"):
            if phase_id not in file_ids:
                warnings.append(
                    f"{path.name}: prerequisite {phase_id} has no phase file."
                )
                continue
            own = PHASE_ID_RE.match(path.name)
            if own and status.get(own.group(0)) == "VERIFIED" and status.get(phase_id) != "VERIFIED":
                warnings.append(
                    f"{path.name}: {own.group(0)} is VERIFIED before its prerequisite {phase_id}."
                )
        if requirements is None:
            continue
        for req in metadata_ids(text, "Requirements covered", r"\b[A-Z]+-\d+\b"):
            if req.split("-")[0] in prefixes and req not in requirements:
                warnings.append(
                    f"{path.name}: requirement {req} isn't in REQUIREMENTS.md."
                )


def check_duplicates(phase_files, warnings):
    file_ids = []
    declared_ids = []
    for path in phase_files:
        match = PHASE_ID_RE.match(path.name)
        if match:
            file_ids.append(match.group(0))
        declared = DECLARED_ID_RE.search(read_text(path))
        if declared:
            declared_ids.append((declared.group(1), path.name))
    for phase_id, count in Counter(file_ids).items():
        if count > 1:
            warnings.append(
                f"{phase_id} has {count} phase files. Phase IDs must be unique."
            )
    for phase_id, count in Counter(pid for pid, _ in declared_ids).items():
        if count > 1:
            warnings.append(
                f"{phase_id} is declared as the Phase ID in {count} files. "
                "Phase IDs must be unique."
            )
    for declared_id, name in declared_ids:
        match = PHASE_ID_RE.match(name)
        if match and match.group(0) != declared_id:
            warnings.append(
                f"{name}: file name says {match.group(0)} but the file declares "
                f"{declared_id}. Make them match."
            )
    return set(file_ids)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a PhaseLock project plan for vague tasks, missing tests, tracker drift and broken links."
    )
    parser.add_argument("plan_dir", type=Path, help="project_plan/ directory (or a project root containing one)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if there is any warning")
    args = parser.parse_args(argv)

    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    plan_dir = args.plan_dir.resolve()
    if not plan_dir.is_dir():
        print(f"error: no such directory: {args.plan_dir}", file=sys.stderr)
        return 2
    if not (plan_dir / "phases").is_dir() and (plan_dir / "project_plan" / "phases").is_dir():
        plan_dir = plan_dir / "project_plan"
        print(f"Using plan dir: {plan_dir}")

    warnings = []
    check_encoding(plan_dir, warnings)

    phases_dir = plan_dir / "phases"
    phase_files = sorted(phases_dir.glob("PHASE_*.md")) if phases_dir.is_dir() else []
    if not phase_files:
        phase_files = sorted(plan_dir.glob("PHASE_*.md"))
    for path in sorted(phases_dir.glob("*.md")) if phases_dir.is_dir() else []:
        if path.name != "README.md" and not re.match(r"PHASE_\d+", path.name):
            warnings.append(f"{path.name}: not checked. Name phase files PHASE_NN_<slug>.md.")
    if not phase_files:
        warnings.append("No phase files found. Expected phases/PHASE_NN_<slug>.md.")

    for path in phase_files:
        check_phase_file(path, warnings)

    file_ids = check_duplicates(phase_files, warnings)
    check_tracker(plan_dir, file_ids, warnings)
    check_references(plan_dir, phase_files, file_ids, warnings)
    if not (plan_dir / "TEST_TRACKER.md").is_file():
        warnings.append("No TEST_TRACKER.md in the plan dir. Add one.")
    check_metrics(plan_dir, warnings)
    check_links(plan_dir, warnings)

    print(f"PhaseLock plan check: {plan_dir}")
    print(f"{len(phase_files)} phase file(s) checked.")
    print(
        f"Note: {len(phase_files)} phase(s). Old v1 15-40 plans stay valid — "
        "the count alone never fails this check, even with --strict."
    )

    if not warnings:
        print(f"PLAN CHECK PASSED — {len(phase_files)} phase(s), 0 warnings.")
        return 0

    print(f"{len(warnings)} warning(s):")
    for warning in warnings:
        print(f"- {warning}")
    if args.strict:
        print("PLAN CHECK FAILED (strict) — fix the warnings above.")
        return 1
    print("PLAN CHECK: warnings only, nothing failed. Fix them before you trust the plan.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
