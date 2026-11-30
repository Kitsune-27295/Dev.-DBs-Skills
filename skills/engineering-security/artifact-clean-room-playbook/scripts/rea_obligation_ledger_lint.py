#!/usr/bin/env python3
"""Check a reconstruction obligation ledger (Markdown table) so no obligation is called closed on thin proof.

    python -I scripts/rea_obligation_ledger_lint.py LEDGER.md [--json] [--strict]

Expected table (see assets/rea/reconstruction-obligation-ledger.md); columns are matched by header name, extra columns are
ignored:  | ID | Claim | Basis | Owner | Type | Cases | Verifier | Status | Needed |
  ID        stable id of the obligation
  Basis     where the claim came from: `observed:<id>`, `static:<id>` (a graph or string candidate) or `documented:<ref>`
  Owner     the single module or function that must implement it
  Type      the parser or data type it needs, or `n/a`
  Cases     `passing/required`, for example `5/5`, or `n/a` when the claim needs no case corpus
  Verifier  the check that exercises it; must name the obligation id
  Status    open | closed | failed | unknown | excluded
  Needed    what would close an open, failed or unknown obligation, or why an excluded one is out of scope

Rules (error unless marked warning):
  O000 a required table or column is missing, or the table has no rows (an empty ledger is `unknown`, never complete)
  O001 duplicate obligation id
  O002 Status is not one of the five values
  O003 a closed obligation has no owner, or names several owners (`,`, `/`, ` and `, ` & `)
  O004 a closed obligation needing a type has none (Type empty)
  O005 a closed obligation has an empty Cases cell or passing is below required
  O006 a closed obligation has no verifier, or the verifier does not cite the obligation id
  O007 a closed obligation rests only on a `static:` basis and its verifier mentions no observed or replayed comparison
       (a static candidate does not close itself) (warning)
  O008 an open, failed or unknown obligation does not say in Needed what would close it
  O009 an excluded obligation gives no reason
  O010 an unfilled `<placeholder>` cell remains (warning)
The summary reports counts per status and `complete` only when every obligation is closed or excluded with a reason, there
is at least one closed obligation, and no error exists.
Exit codes: 0 no rule violations (warnings allowed unless --strict; an incomplete ledger is reported, not an error); 1 rule
violations; 2 usage error or unreadable file.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

STATUSES = {"open", "closed", "failed", "unknown", "excluded"}
REQUIRED = ["id", "claim", "basis", "owner", "type", "cases", "verifier", "status", "needed"]
EMPTY = {"", "-", "–", "—", "n/a", "na", "none"}
PLACEHOLDER = re.compile(r"<[^<>\n]{2,60}>")
CASES = re.compile(r"^\s*(\d+)\s*/\s*(\d+)\s*$")
MULTI_OWNER = re.compile(r",|/| and | & |;")


def cells(line: str) -> list[str]:
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") else body
    return [c.strip() for c in body.split("|")]


def find_table(text: str) -> tuple[list[str], list[list[str]]] | None:
    lines = text.splitlines()
    sep = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
    for i in range(len(lines) - 1):
        if "|" in lines[i] and sep.match(lines[i + 1]):
            header = [h.lower() for h in cells(lines[i])]
            if "id" in header and "status" in header:
                rows, j = [], i + 2
                while j < len(lines) and "|" in lines[j] and lines[j].strip():
                    rows.append(cells(lines[j]))
                    j += 1
                return header, rows
    return None


def lint(text: str) -> tuple[list[dict], dict]:
    out: list[dict] = []

    def add(rule: str, severity: str, where: str, message: str) -> None:
        out.append({"rule": rule, "severity": severity, "where": where, "message": message})

    table = find_table(text)
    counts = {s: 0 for s in sorted(STATUSES)}
    if table is None:
        add("O000", "error", "-", "no obligation table with ID and Status columns found")
        return out, {"obligations": 0, "by_status": counts, "complete": False}
    header, rows = table
    missing = [c for c in REQUIRED if c not in header]
    if missing:
        add("O000", "error", "header", "missing column(s): " + ", ".join(missing))
        return out, {"obligations": len(rows), "by_status": counts, "complete": False}
    col = {name: header.index(name) for name in REQUIRED}
    if not rows:
        add("O000", "error", "table", "no rows: an empty ledger is unknown, not complete")
    seen: set[str] = set()
    for row in rows:
        row = row + [""] * (len(header) - len(row))
        get = lambda name: row[col[name]].strip()
        oid, status = get("id"), get("status").lower()
        where = oid or "(no id)"
        if oid in seen:
            add("O001", "error", where, "duplicate obligation id")
        seen.add(oid)
        if status not in STATUSES:
            add("O002", "error", where, "status is not open, closed, failed, unknown or excluded")
            continue
        counts[status] += 1
        if any(PLACEHOLDER.search(c) for c in row):
            add("O010", "warning", where, "unfilled <placeholder> cell")
        owner, typ, cases, verifier, basis, needed = (get(n) for n in ("owner", "type", "cases", "verifier", "basis", "needed"))
        if status == "closed":
            if owner.lower() in EMPTY:
                add("O003", "error", where, "closed without an owner")
            elif MULTI_OWNER.search(owner):
                add("O003", "error", where, "closed with several owners: one obligation, one owner")
            if typ.lower() in EMPTY and typ.lower() != "n/a":
                add("O004", "error", where, "closed with no Type (write n/a if none is needed)")
            m = CASES.match(cases)
            if cases.lower() in EMPTY and cases.lower() != "n/a":
                add("O005", "error", where, "closed with an empty Cases cell (write n/a if no corpus is needed)")
            elif m and int(m.group(1)) < int(m.group(2)):
                add("O005", "error", where, f"closed with cases {m.group(1)}/{m.group(2)}")
            elif cases.lower() != "n/a" and not m:
                add("O005", "error", where, "Cases is neither passing/required nor n/a")
            if verifier.lower() in EMPTY:
                add("O006", "error", where, "closed without a verifier")
            elif oid and oid.lower() not in verifier.lower():
                add("O006", "error", where, "verifier does not cite the obligation id")
            if basis.lower().startswith("static:") and not re.search(r"observed|replay|differential|original", verifier, re.I):
                add("O007", "warning", where, "static basis closed by a verifier that names no observed or replayed comparison")
        elif status in ("open", "failed", "unknown") and needed.lower() in EMPTY:
            add("O008", "error", where, "say in Needed what would close it")
        elif status == "excluded" and needed.lower() in EMPTY:
            add("O009", "error", where, "excluded without a reason in Needed")
    errors = any(f["severity"] == "error" for f in out)
    done = counts["closed"] + counts["excluded"]
    complete = bool(rows) and counts["closed"] > 0 and done == len(rows) and not errors
    return out, {"obligations": len(rows), "by_status": counts, "complete": complete}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint a reconstruction obligation ledger (Markdown table).")
    parser.add_argument("ledger")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    path = pathlib.Path(args.ledger)
    try:
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 8 * 1024**2:
            raise OSError("not a regular file under 8 MiB")
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"rea_obligation_ledger_lint: {exc.__class__.__name__}: cannot read the ledger", file=sys.stderr)
        return 2
    findings, summary = lint(text)
    errors = [f for f in findings if f["severity"] == "error"]
    warnings = [f for f in findings if f["severity"] == "warning"]
    result = {"file": path.name, "summary": summary, "errors": len(errors), "warnings": len(warnings), "findings": findings}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        s = summary
        print(f"{path.name}: {s['obligations']} obligation(s) {s['by_status']}, complete={s['complete']}, {len(errors)} error(s), {len(warnings)} warning(s)")
        for f in findings:
            print(f"  {f['rule']} {f['severity']:<7} {f['where']}: {f['message']}")
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
