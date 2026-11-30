#!/usr/bin/env python3
"""Lint a work-claim registry and a completion report (Markdown tables). Standard library only; read-only.

    python -I scripts/craft_claim_ledger.py claims LEDGER.md [--today YYYY-MM-DD] [--stale-days 7] [--json] [--strict]
    python -I scripts/craft_claim_ledger.py report REPORT.md [--json] [--strict]

`claims` reads a table with columns (matched by header name, extra columns ignored):
  Task | Owner | Branch | Status | Claimed | Work started | PR | Supersedes | Updated | Note
Status is one of: claimed, in-pr, merged, released, stopped, superseded. Dates are ISO (YYYY-MM-DD). Rules:
  C000 table or column missing        C001 unknown status            C002 two live claims on one task
  C003 branch lacks a type prefix     C004 branch does not carry the task id (warning)
  C005 late claim: work started before the claim (warning; record it as late, never as compliance)
  C006 in-pr, merged or released row without a PR        C007 stopped row without a reason in Note
  C008 live claim stale after --stale-days (warning; ask the owner before taking over)
  C009 same PR on two rows       C010 branch used by two tasks    C011 Supersedes names a PR no row lists as ended
  C012 bad date                  C013 unfilled <placeholder> cell (warning)
`report` reads a table with columns Check | Status | Command | Result and prose around it. Status is one of:
passed, failed, not-run, partial, unverified. Rules:
  R000 table or column missing   R001 unknown status    R002 `passed` without a command and a result
  R003 `not-run`, `partial` or `unverified` without a reason in Result
  R004 prose claims everything passed while a row is not `passed`    R005 a totals line disagrees with the table (warning)
Exit codes: 0 clean (warnings allowed unless --strict); 1 rule violations; 2 usage error or unreadable file.
A passing lint shows the registry is consistent, not that anyone did the work.
"""

from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

STATUS = {"claimed", "in-pr", "merged", "released", "stopped", "superseded"}
LIVE = {"claimed", "in-pr"}
REPORT_STATUS = {"passed", "failed", "not-run", "partial", "unverified"}
PREFIXES = ("feature/", "bugfix/", "hotfix/", "refactor/", "docs/", "test/", "chore/")
EMPTY = {"", "-", "–", "—", "n/a", "na", "none"}
PLACEHOLDER = re.compile(r"<[^<>\n]{2,60}>")
OVERCLAIM = re.compile(r"\b(?:all|every) (?:checks?|tests?) (?:pass(?:ed)?|green)\b|\beverything (?:passed|passes|is green)\b|\bfully verified\b", re.I)
TOTALS = re.compile(r"passed\s+(\d+)\D+failed\s+(\d+)\D+(?:not[- ]run|unknown)\s+(\d+)", re.I)


def cells(line: str) -> list[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [c.strip() for c in body.split("|")]


def parse_tables(text: str) -> list[dict]:
    tables, lines, i = [], text.splitlines(), 0
    while i < len(lines) - 1:
        if "|" in lines[i] and re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", lines[i + 1]):
            header = [h.lower() for h in cells(lines[i])]
            rows, j = [], i + 2
            while j < len(lines) and "|" in lines[j] and lines[j].strip():
                rows.append((j + 1, cells(lines[j])))
                j += 1
            tables.append({"header": header, "rows": rows})
            i = j
        else:
            i += 1
    return tables


def find_table(tables: list[dict], required: list[str]):
    for table in tables:
        header = table["header"]
        if all(any(h.startswith(r) for h in header) for r in required):
            return table
    return None


def col(header: list[str], name: str) -> int | None:
    for index, h in enumerate(header):
        if h.startswith(name):
            return index
    return None


def value(row: list[str], index: int | None) -> str:
    if index is None or index >= len(row):
        return ""
    cell = row[index].strip().strip("`")
    return "" if cell.lower() in EMPTY else cell


def parse_date(text: str):
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        return None


def lint_claims(text: str, today: datetime.date, stale_days: int) -> list[dict]:
    problems: list[dict] = []

    def add(rule, line, message, severity="error"):
        problems.append({"rule": rule, "line": line, "severity": severity, "message": message})

    table = find_table(parse_tables(text), ["task", "owner", "branch", "status"])
    if table is None:
        add("C000", 0, "no table with columns Task, Owner, Branch and Status")
        return problems
    h = table["header"]
    idx = {name: col(h, name) for name in ("task", "owner", "branch", "status", "claimed", "work started", "pr", "supersedes", "updated", "note")}
    live_by_task: dict[str, list[tuple[int, str]]] = {}
    pr_rows: dict[str, int] = {}
    branch_task: dict[str, str] = {}
    ended_prs: set[str] = set()
    parsed = []
    for line, row in table["rows"]:
        r = {k: value(row, v) for k, v in idx.items()}
        parsed.append((line, r, row))
        if r["status"].lower() in ("merged", "released", "stopped", "superseded") and r["pr"]:
            ended_prs.add(r["pr"])
    for line, r, raw in parsed:
        status = r["status"].lower()
        if any(PLACEHOLDER.search(c) for c in raw):
            add("C013", line, "an unfilled <placeholder> cell remains", "warning")
        if status not in STATUS:
            add("C001", line, f"status `{r['status']}` is not one of {', '.join(sorted(STATUS))}")
            continue
        if status in LIVE:
            live_by_task.setdefault(r["task"].lower(), []).append((line, r["owner"]))
        if r["branch"]:
            if not r["branch"].startswith(PREFIXES):
                add("C003", line, f"branch `{r['branch']}` lacks a type prefix ({', '.join(PREFIXES)})")
            elif r["task"] and r["task"].lower() not in r["branch"].lower():
                add("C004", line, f"branch `{r['branch']}` does not carry task id `{r['task']}`", "warning")
            other = branch_task.get(r["branch"])
            if other is not None and other != r["task"].lower():
                add("C010", line, f"branch `{r['branch']}` is used by task `{other}` and `{r['task']}`")
            branch_task[r["branch"]] = r["task"].lower()
        claimed, started = parse_date(r["claimed"]), parse_date(r["work started"])
        for label in ("claimed", "work started", "updated"):
            if r[label] and parse_date(r[label]) is None:
                add("C012", line, f"`{label}` is not an ISO date: {r[label]}")
        if claimed and started and started < claimed:
            add("C005", line, "work started before the claim: record the claim as late, do not call it compliant", "warning")
        if status in ("in-pr", "merged", "released") and not r["pr"]:
            add("C006", line, f"status {status} needs a PR reference")
        if r["pr"]:
            if r["pr"] in pr_rows:
                add("C009", line, f"PR {r['pr']} is already on line {pr_rows[r['pr']]}")
            pr_rows[r["pr"]] = line
        if status == "stopped" and not r["note"]:
            add("C007", line, "a stopped claim must say why in Note")
        if status in LIVE:
            updated = parse_date(r["updated"]) or claimed
            if updated and (today - updated).days > stale_days:
                add("C008", line, f"live claim not updated for {(today - updated).days} days", "warning")
        if r["supersedes"] and r["supersedes"] not in ended_prs:
            add("C011", line, f"supersedes {r['supersedes']}, but no row lists that PR as merged, stopped or superseded")
    for task, owners in live_by_task.items():
        if len(owners) > 1:
            lines = ", ".join(str(o[0]) for o in owners)
            add("C002", owners[1][0], f"task `{task}` has {len(owners)} live claims (lines {lines}); supersede or stop one")
    return problems


def lint_report(text: str) -> list[dict]:
    problems: list[dict] = []

    def add(rule, line, message, severity="error"):
        problems.append({"rule": rule, "line": line, "severity": severity, "message": message})

    table = find_table(parse_tables(text), ["check", "status", "command", "result"])
    if table is None:
        add("R000", 0, "no table with columns Check, Status, Command and Result")
        return problems
    h = table["header"]
    ci, si, mi, ri = (col(h, n) for n in ("check", "status", "command", "result"))
    counts = {"passed": 0, "failed": 0, "other": 0}
    not_passed = 0
    for line, row in table["rows"]:
        status = value(row, si).lower().replace(" ", "-")
        command, result = value(row, mi), value(row, ri)
        if status not in REPORT_STATUS:
            add("R001", line, f"status `{value(row, si)}` is not one of {', '.join(sorted(REPORT_STATUS))}")
            continue
        if status == "passed":
            counts["passed"] += 1
            if not command or not result:
                add("R002", line, f"`{value(row, ci)}` is marked passed without the command and its result")
        else:
            not_passed += 1
            counts["failed" if status == "failed" else "other"] += 1
            if status != "failed" and not result:
                add("R003", line, f"`{value(row, ci)}` is {status}: say why in Result")
    prose = "\n".join(line for line in text.splitlines() if "|" not in line)
    if not_passed and OVERCLAIM.search(prose):
        add("R004", 0, f"prose says everything passed while {not_passed} row(s) are not `passed`")
    match = TOTALS.search(prose)
    if match and tuple(int(x) for x in match.groups()) != (counts["passed"], counts["failed"], counts["other"]):
        add("R005", 0, f"totals line says {match.groups()} but the table has {counts['passed']}/{counts['failed']}/{counts['other']}", "warning")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint a claim registry or an honest completion report.")
    sub = parser.add_subparsers(dest="mode", required=True)
    c = sub.add_parser("claims")
    c.add_argument("file")
    c.add_argument("--today", help="ISO date, default today")
    c.add_argument("--stale-days", type=int, default=7)
    r = sub.add_parser("report")
    r.add_argument("file")
    for p in (c, r):
        p.add_argument("--json", action="store_true")
        p.add_argument("--strict", action="store_true", help="warnings also fail the run")
    args = parser.parse_args(argv)
    try:
        text = pathlib.Path(args.file).read_text(encoding="utf-8")
        if args.mode == "claims":
            today = parse_date(args.today) if args.today else datetime.date.today()
            if today is None:
                raise ValueError("--today must be an ISO date")
            problems = lint_claims(text, today, args.stale_days)
        else:
            problems = lint_report(text)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"craft_claim_ledger: {exc}", file=sys.stderr)
        return 2
    errors = [p for p in problems if p["severity"] == "error"]
    failing = problems if args.strict else errors
    if args.json:
        print(json.dumps({"tool": "craft_claim_ledger", "mode": args.mode, "errors": len(errors),
                          "warnings": len(problems) - len(errors), "problems": problems}, indent=2))
    else:
        for p in problems:
            print(f"{p['severity']:<7} {p['rule']} line {p['line']}: {p['message']}")
        print(f"{len(errors)} error(s), {len(problems) - len(errors)} warning(s)")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
