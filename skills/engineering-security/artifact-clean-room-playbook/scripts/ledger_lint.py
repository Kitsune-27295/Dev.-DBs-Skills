#!/usr/bin/env python3
"""Validate an Observation / Inference / Gap findings ledger and its unknowns ledger (Markdown tables).

    python -I scripts/ledger_lint.py LEDGER.md [--json] [--strict]

Expected tables (see assets/ledger-template.md); columns are matched by header name, extra columns are ignored:
  findings  | ID | Claim | Class | Evidence | Tool and version | Coverage and limits | Confidence |
  unknowns  | Q | Question | Status | Rows | Needed to resolve |

Rules (error unless marked warning):
  L000 a required table or column is missing
  L001 Class is not Observation, Inference or Gap
  L002 an Observation has no evidence pointer, or its evidence starts with `basis:` (that is an Inference)
  L003 an Inference has no `basis:` list, or a basis id does not exist
  L004 an Inference rests on no Observation row (only on other Inferences or Gaps)
  L005 a Gap does not say in `Coverage and limits` what would resolve it (`resolve:`)
  L006 an absence claim ("not found", "does not call", "none", ...) has no search boundary (`scope:` or `searched:`)
  L007 an Observation names no tool and version
  L008 duplicate id
  L009 a question is `answered` but rests on a Gap row, on no row at all, or on rows that are all Inferences (warning)
  L010 a question is `partial` or `unresolved` and does not say what is needed to resolve it
  L011 an unfilled `<placeholder>` cell remains (warning)
  L012 a question lists a row id that does not exist
Exit codes: 0 clean (warnings allowed unless --strict); 1 rule violations; 2 usage error or unreadable file.
Importable: parse_tables(text) is reused by provenance_check.py.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

CLASSES = {"observation": "Observation", "inference": "Inference", "gap": "Gap"}
EMPTY = {"", "-", "–", "—", "n/a", "na", "none yet"}
ABSENCE = re.compile(
    r"\bnot found\b|\babsent\b|\bnone\b|\bnever\b|\bno [a-z][a-z -]{0,30} (?:was |were |is |are )?(?:found|present|observed|seen)\b"
    r"|\bdoes(?: not|n't) (?:contain|call|use|include|exist|reference|import|load|ship)\b",
    re.I,
)
PLACEHOLDER = re.compile(r"<[^<>\n]{2,60}>")
ID_LIST = re.compile(r"[A-Za-z][A-Za-z0-9_.-]*")


def cells(line: str) -> list[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [c.strip() for c in body.split("|")]


def parse_tables(text: str) -> list[dict]:
    """Every pipe table as {"header": [lowercase names], "rows": [[cells]], "line": first body line number}."""
    tables: list[dict] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines) - 1:
        sep = lines[i + 1]
        if "|" in lines[i] and re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", sep):
            header = [h.lower() for h in cells(lines[i])]
            rows = []
            j = i + 2
            while j < len(lines) and "|" in lines[j] and lines[j].strip():
                rows.append(cells(lines[j]))
                j += 1
            tables.append({"header": header, "rows": rows, "line": i + 3})
            i = j
        else:
            i += 1
    return tables


def column(header: list[str], *prefixes: str) -> int | None:
    for index, name in enumerate(header):
        if any(name.startswith(p) for p in prefixes):
            return index
    return None


def cell(row: list[str], index: int | None) -> str:
    return row[index] if index is not None and index < len(row) else ""


def blank(value: str) -> bool:
    return value.strip().lower() in EMPTY


def ids_in(value: str) -> list[str]:
    return [x for x in ID_LIST.findall(value) if x.lower() not in {"basis", "and", "or"}]


def lint(text: str) -> list[dict]:
    problems: list[dict] = []

    def add(rule: str, where: str, message: str, severity: str = "error") -> None:
        problems.append({"rule": rule, "id": where, "severity": severity, "message": message})

    findings = unknowns = None
    for table in parse_tables(text):
        h = table["header"]
        if column(h, "id") is not None and column(h, "class") is not None:
            findings = table
        elif column(h, "q") is not None and column(h, "status") is not None:
            unknowns = table
    if findings is None:
        add("L000", "-", "no findings table with ID and Class columns")
        return problems
    h = findings["header"]
    c_id, c_claim, c_class, c_ev = column(h, "id"), column(h, "claim"), column(h, "class"), column(h, "evidence")
    c_tool, c_cov, c_conf = column(h, "tool"), column(h, "coverage"), column(h, "conf")
    for name, idx in (("Claim", c_claim), ("Evidence", c_ev), ("Coverage and limits", c_cov)):
        if idx is None:
            add("L000", "-", f"findings table has no {name} column")
    if None in (c_claim, c_ev, c_cov):
        return problems

    rows: dict[str, dict] = {}
    for raw in findings["rows"]:
        rid = cell(raw, c_id)
        if blank(rid):
            continue
        if rid in rows:
            add("L008", rid, "duplicate id")
        cls = CLASSES.get(cell(raw, c_class).strip().lower())
        rows[rid] = {
            "class": cls,
            "claim": cell(raw, c_claim),
            "evidence": cell(raw, c_ev),
            "tool": cell(raw, c_tool),
            "coverage": cell(raw, c_cov),
            "conf": cell(raw, c_conf),
            "raw": raw,
        }
    for rid, r in rows.items():
        for value in r["raw"]:
            if PLACEHOLDER.search(value):
                add("L011", rid, "an unfilled <placeholder> cell remains", "warning")
                break
        cls = r["class"]
        if cls is None:
            add("L001", rid, "Class must be Observation, Inference or Gap")
            continue
        evidence, coverage = r["evidence"], r["coverage"]
        if cls == "Observation":
            if blank(evidence) or evidence.lower().startswith("basis:"):
                add("L002", rid, "an Observation needs a direct evidence pointer (path, offset, command), not a basis list")
            if c_tool is not None and blank(r["tool"]):
                add("L007", rid, "an Observation names no tool and version")
        elif cls == "Inference":
            match = re.match(r"(?i)basis:\s*(.+)", evidence)
            if not match:
                add("L003", rid, "an Inference must list `basis:` row ids")
            else:
                basis = ids_in(match.group(1))
                unknown = [b for b in basis if b not in rows]
                if not basis or unknown:
                    add("L003", rid, f"basis id(s) not in the ledger: {', '.join(unknown) or '(empty list)'}")
                elif not any(rows[b]["class"] == "Observation" for b in basis):
                    add("L004", rid, "an Inference rests on no Observation row")
        elif cls == "Gap" and not re.search(r"(?i)\bresolve:\s*\S", coverage):
            add("L005", rid, "a Gap must say what would resolve it: `resolve: ...` in Coverage and limits")
        if ABSENCE.search(r["claim"]) and not re.search(r"(?i)\b(scope|searched):\s*\S", coverage):
            add("L006", rid, "an absence claim needs a search boundary: `scope:` or `searched:` in Coverage and limits")

    if unknowns is not None:
        uh = unknowns["header"]
        q_id, q_status, q_rows, q_need = column(uh, "q"), column(uh, "status"), column(uh, "rows"), column(uh, "needed")
        for raw in unknowns["rows"]:
            qid = cell(raw, q_id)
            if blank(qid):
                continue
            status = cell(raw, q_status).strip().lower()
            refs = ids_in(cell(raw, q_rows)) if not blank(cell(raw, q_rows)) else []
            for ref in refs:
                if ref not in rows:
                    add("L012", qid, f"row id `{ref}` is not in the findings ledger")
            known = [rows[r] for r in refs if r in rows]
            if status == "answered":
                if not known:
                    add("L009", qid, "answered with no supporting row", "warning")
                elif any(r["class"] == "Gap" for r in known):
                    add("L009", qid, "answered while resting on a Gap row")
                elif all(r["class"] == "Inference" for r in known):
                    add("L009", qid, "answered on Inference rows only; say partial or add an Observation", "warning")
            elif status in {"partial", "unresolved"}:
                if blank(cell(raw, q_need)):
                    add("L010", qid, f"{status} question does not say what is needed to resolve it")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint an Observation/Inference/Gap ledger.")
    parser.add_argument("ledger")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="warnings also fail the run")
    args = parser.parse_args(argv)
    try:
        text = pathlib.Path(args.ledger).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"ledger_lint: {exc}", file=sys.stderr)
        return 2
    problems = lint(text)
    errors = [p for p in problems if p["severity"] == "error"]
    failing = problems if args.strict else errors
    if args.json:
        print(json.dumps({"tool": "ledger_lint", "errors": len(errors), "warnings": len(problems) - len(errors), "problems": problems}, indent=2))
    else:
        for p in problems:
            print(f"{p['severity']:<7} {p['rule']} {p['id']}: {p['message']}")
        print(f"{len(errors)} error(s), {len(problems) - len(errors)} warning(s)")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
