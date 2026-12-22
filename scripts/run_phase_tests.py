#!/usr/bin/env python3
"""Run the commands in every phase file's section 10 and record what happened.

    run_phase_tests.py PLAN_DIR                 list the tests, run nothing
    run_phase_tests.py PLAN_DIR --run [--skip ID=REASON]...
    run_phase_tests.py PLAN_DIR --check         is the record still true of HEAD?

WARNING: --run executes the commands written in the plan, in a shell, from the
repository root (the plan directory's parent). Read them first.

The record is PLAN_DIR/TEST_RUNS.md. Command output is never copied into it,
because output can quote secrets; re-run a failing command to read it.
A test passes when its exit code is the expected one (0, or "exit N" in the
Expected column) and it did not report running zero tests. --run and --check fail if nothing passed.
That does not show
that the Expected text is true: a reviewer still has to judge that.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

RECORD = "TEST_RUNS.md"
# Anchored to the start of a line, so the same words quoted in a diff do not count.
ZERO_TESTS = re.compile(
    r"^(?:=+ )?(?:Ran 0 tests\b|NO TESTS RAN\b|no tests ran\b|collected 0 items\b"
    r"|No tests (?:ran|match|were found)\b)", re.IGNORECASE | re.MULTILINE)
PLACEHOLDER = re.compile(r"<[A-Za-z][\w -]*>")


def cells_of(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def tests_in(plan: Path):
    """(id, command or None, expected) for every section 10 row.

    Columns are found by header name, so both `ID | Command | Expected` and the
    phase template's `Test ID | ... | Exact command | ... | Assertions` work.
    A phase with no readable table yields (file name, None, None).
    """
    found = []
    for path in sorted((plan / "phases").glob("*.md")):
        inside, header, columns, before = False, [], None, len(found)
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                inside = bool(re.match(r"## 10\b", line))
            if not inside or not line.startswith("|"):
                header, columns = [], None
                continue
            cells = cells_of(line)
            if set("".join(cells)) <= set("-: "):
                names = [c.lower() for c in header]
                command = next((i for i, n in enumerate(names) if n.endswith("command")), None)
                if command is not None:
                    expected = next((i for i, n in enumerate(names) if n.startswith("expected")), None)
                    asserts = next((i for i, n in enumerate(names) if n == "assertions"), None)
                    columns = command, expected, asserts
                continue
            if columns is None:
                header = cells
                continue
            command, expected, asserts = (
                cells[i] if i is not None and i < len(cells) else "" for i in columns)
            # Assertions is prose, so it sets the exit code only when that is all it says.
            if not expected and re.fullmatch(r"(?i)exit \d+", asserts):
                expected = asserts
            quoted = re.fullmatch(r"`([^`]+)`", command.replace("\\|", "|"))
            found.append((cells[0], quoted.group(1) if quoted else None, expected))
        if len(found) == before:
            found.append((path.stem, None, None))
    return found


def git(repo: Path, *args: str) -> str | None:
    try:
        done = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=repo,
                              capture_output=True, text=True, encoding="utf-8")
    except OSError:
        return None
    return done.stdout if done.returncode == 0 else None


def changed_outside_plan(repo: Path, plan: Path, since: str) -> list[str] | None:
    """Files outside the plan that differ from `since`, committed or not."""
    tracked = git(repo, "diff", "--name-only", "--relative", since)
    new = git(repo, "ls-files", "--others", "--exclude-standard")
    if tracked is None or new is None:
        return None
    prefix = plan.name + "/"
    return sorted({p for p in (tracked + new).splitlines() if not p.startswith(prefix)})


def run_one(repo: Path, command: str | None, expected: str, timeout: int):
    if expected is None:
        return "FAIL", "-", "no test table with a command column in section 10"
    if command is None:
        return "MANUAL", "-", "no command: a person runs this"
    if PLACEHOLDER.search(command):
        return "NOT_RUN", "-", "the command has a placeholder to fill in"
    wanted = re.search(r"(?i)\bexit (\d+)\b", expected)
    wanted = int(wanted.group(1)) if wanted else 0
    try:
        done = subprocess.run(command, cwd=repo, shell=True, capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return "FAIL", "-", f"no result after {timeout} s"
    if ZERO_TESTS.search(done.stdout + done.stderr):
        return "FAIL", done.returncode, "no tests ran"
    if done.returncode != wanted:
        return "FAIL", done.returncode, f"expected exit {wanted}"
    return "PASS", done.returncode, "-"


def check(repo: Path, plan: Path) -> int:
    record = plan / RECORD
    if not record.is_file():
        print(f"FAIL no {RECORD}: run with --run first")
        return 1
    text = record.read_text(encoding="utf-8")
    commit = re.search(r"^Commit: ([0-9a-f]{40})$", text, re.MULTILINE)
    failures = [line for line in text.splitlines() if "| FAIL |" in line]
    if not commit:
        print("FAIL the record names no commit")
        return 1
    changed = changed_outside_plan(repo, plan, commit.group(1))
    if changed is None:
        print("FAIL cannot compare with the recorded commit")
        return 1
    dirty = "Working tree: clean" not in text
    for line in failures:
        print("FAIL", line)
    passed = re.search(r"^Result: (\d+) PASS", text, re.MULTILINE)
    nothing_ran = not passed or int(passed.group(1)) == 0
    if nothing_ran:
        print("FAIL the record shows no test that ran and passed")
    for path in changed:
        print("STALE changed since the run:", path)
    if dirty:
        print("STALE the run included uncommitted changes")
    return 1 if failures or changed or dirty or nothing_ran else 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("plan_dir", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--run", action="store_true")
    mode.add_argument("--check", action="store_true")
    parser.add_argument("--skip", action="append", default=[], metavar="ID=REASON")
    parser.add_argument("--timeout", type=int, default=900, help="seconds per test")
    args = parser.parse_args(argv)
    plan = args.plan_dir.resolve()
    repo = plan.parent

    if args.check:
        return check(repo, plan)
    tests = tests_in(plan)
    if not tests:
        print("FAIL no section 10 tests found")
        return 1
    skips = {}
    for item in args.skip:
        test_id, _, reason = item.partition("=")
        if not reason.strip() or test_id not in {t[0] for t in tests}:
            parser.error(f"--skip needs a known test ID and a reason: {item}")
        skips[test_id] = reason.strip()
    if not args.run:
        for test_id, command, _ in tests:
            print(f"{test_id}: {command or 'manual'}")
        return 0

    head = (git(repo, "rev-parse", "HEAD") or "").strip() or "none"
    changed = changed_outside_plan(repo, plan, head) if head != "none" else None
    tree = "clean" if changed == [] else "uncommitted changes or not a git repository"
    rows = []
    for test_id, command, expected in tests:
        if test_id in skips:
            result, code, note = "NOT_RUN", "-", skips[test_id]
        else:
            result, code, note = run_one(repo, command, expected, args.timeout)
        print(f"{result:8}{test_id} {note if note != '-' else ''}", flush=True)
        shown = f"`{command}`" if command else "manual"
        cells = [test_id, shown, result, str(code), note]
        rows.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    counts = {r: sum(f"| {r} |" in row for row in rows)
              for r in ("PASS", "FAIL", "NOT_RUN", "MANUAL")}
    summary = ", ".join(f"{n} {r}" for r, n in counts.items())
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (plan / RECORD).write_text(
        "# Test runs\n\nWritten by run_phase_tests.py. Do not edit by hand.\n\n"
        f"Commit: {head}\nRun at: {stamp}\nWorking tree: {tree}\nResult: {summary}\n\n"
        "A PASS means the exit code was right and tests ran; whether the Expected text\n"
        "is true still needs a reviewer.\n\n"
        "| ID | Command | Result | Exit | Note |\n|---|---|---|---|---|\n"
        + "\n".join(rows) + "\n", encoding="utf-8")
    print(summary)
    if not counts["PASS"]:
        print("FAIL no test ran and passed, so this record is not evidence")
    return 1 if counts["FAIL"] or not counts["PASS"] else 0


if __name__ == "__main__":
    sys.exit(main())
