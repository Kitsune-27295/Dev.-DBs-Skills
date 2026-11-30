#!/usr/bin/env python3
"""Flag values in a behaviour spec that have no provenance, and signs that artifact code leaked into the spec.

    python -I scripts/provenance_check.py SPEC.md [--ledger LEDGER.md] [--json] [--strict]

The spec holds a values table (see assets/spec-template.md) with these columns, matched by header name:
  | Name | Group | Value | Unit | Provenance | Class | Note |
Provenance grammar, one token per value:
  observed:ID    measured:ID    an Observation row of the findings ledger (ID must exist when --ledger is given)
  documented:REF a public document, standard or vendor page that is named (REF not empty)
  estimated      a reasoned guess; Class must not be Observation
  unknown        no value yet; the Value cell must be empty, `?` or `unknown`

Rules (error unless marked warning):
  PV001 a value is filled but Provenance is empty
  PV002 Provenance does not follow the grammar
  PV003 observed/measured/documented value whose Class is not Observation
  PV004 estimated value whose Class is Observation
  PV005 the ledger id is not in the ledger (needs --ledger)
  PV006 the ledger id is not an Observation row: an Inference cannot be promoted to a fact by citing it
  PV007 provenance is `unknown` but the Value cell is filled
  PV008 decompiler default names (FUN_..., sub_..., LAB_...) in the spec: pasted analysis output? (warning)
  PV009 a fenced code block of more than 15 lines: pasted code? (warning)
  PV010 the same Name and Group appear twice
  PV011 no values table found
Exit codes: 0 clean (warnings allowed unless --strict); 1 rule violations; 2 usage error or unreadable file.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

NO_VALUE = {"", "?", "unknown", "-", "–", "—"}
REF = re.compile(r"^(observed|measured|documented):\s*(\S.*)$", re.I)
DECOMPILER_NAME = re.compile(r"\b(?:FUN|LAB|DAT|PTR|sub|loc|unk|off)_[0-9A-Fa-f]{4,}\b")
FENCE = re.compile(r"^(```|~~~)", re.M)
LONG_BLOCK_LINES = 15


def _load_sibling(name: str):
    path = pathlib.Path(__file__).resolve().with_name(f"{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def ledger_classes(ledger_text: str) -> dict[str, str]:
    ll = _load_sibling("ledger_lint")
    classes: dict[str, str] = {}
    for table in ll.parse_tables(ledger_text):
        h = table["header"]
        c_id, c_cls = ll.column(h, "id"), ll.column(h, "class")
        if c_id is None or c_cls is None:
            continue
        for row in table["rows"]:
            rid = ll.cell(row, c_id)
            if rid:
                classes[rid] = ll.CLASSES.get(ll.cell(row, c_cls).lower(), "?")
    return classes


def long_code_blocks(text: str) -> int:
    count, inside, length = 0, False, 0
    for line in text.splitlines():
        if FENCE.match(line.strip()):
            if inside and length > LONG_BLOCK_LINES:
                count += 1
            inside, length = not inside, 0
        elif inside:
            length += 1
    return count


def check(spec_text: str, ledger: dict[str, str] | None) -> list[dict]:
    ll = _load_sibling("ledger_lint")
    problems: list[dict] = []

    def add(rule: str, where: str, message: str, severity: str = "error") -> None:
        problems.append({"rule": rule, "id": where, "severity": severity, "message": message})

    values = None
    for table in ll.parse_tables(spec_text):
        h = table["header"]
        if ll.column(h, "value") is not None and ll.column(h, "provenance") is not None:
            values = table
            break
    if values is None:
        add("PV011", "-", "no values table with Value and Provenance columns")
    else:
        h = values["header"]
        c_name, c_group = ll.column(h, "name"), ll.column(h, "group")
        c_value, c_prov, c_class = ll.column(h, "value"), ll.column(h, "provenance"), ll.column(h, "class")
        seen: set[tuple[str, str]] = set()
        for raw in values["rows"]:
            name = ll.cell(raw, c_name) or "(row)"
            value = ll.cell(raw, c_value).strip()
            prov = ll.cell(raw, c_prov).strip()
            cls = ll.CLASSES.get(ll.cell(raw, c_class).strip().lower())
            key = (name, ll.cell(raw, c_group))
            if key in seen:
                add("PV010", name, "same Name and Group appears twice")
            seen.add(key)
            has_value = value.lower() not in NO_VALUE
            if not prov or prov.lower() in {"-", "–", "—"}:
                if has_value:
                    add("PV001", name, "value has no provenance")
                continue
            low = prov.lower()
            ref = REF.match(prov)
            if low == "unknown":
                if has_value:
                    add("PV007", name, "provenance is unknown but a value is filled in")
            elif low == "estimated":
                if cls == "Observation":
                    add("PV004", name, "an estimate cannot be classed as an Observation")
            elif ref:
                kind, target = ref.group(1).lower(), ref.group(2).strip()
                if cls != "Observation":
                    add("PV003", name, f"{kind} value must be classed Observation, found {cls or 'nothing'}")
                if kind != "documented" and ledger is not None:
                    if target not in ledger:
                        add("PV005", name, f"ledger id `{target}` not found")
                    elif ledger[target] != "Observation":
                        add("PV006", name, f"ledger id `{target}` is a {ledger[target]}, not an Observation")
            else:
                add("PV002", name, "provenance must be observed:ID, measured:ID, documented:REF, estimated or unknown")
    if DECOMPILER_NAME.search(spec_text):
        add("PV008", "-", "decompiler-style names found; describe behaviour in your own words", "warning")
    blocks = long_code_blocks(spec_text)
    if blocks:
        add("PV009", "-", f"{blocks} fenced block(s) longer than {LONG_BLOCK_LINES} lines; a spec holds behaviour, not code", "warning")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check provenance of every value in a behaviour spec.")
    parser.add_argument("spec")
    parser.add_argument("--ledger", help="findings ledger to resolve observed:/measured: ids against")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="warnings also fail the run")
    args = parser.parse_args(argv)
    try:
        spec_text = pathlib.Path(args.spec).read_text(encoding="utf-8")
        ledger = ledger_classes(pathlib.Path(args.ledger).read_text(encoding="utf-8")) if args.ledger else None
    except (OSError, UnicodeDecodeError) as exc:
        print(f"provenance_check: {exc}", file=sys.stderr)
        return 2
    problems = check(spec_text, ledger)
    errors = [p for p in problems if p["severity"] == "error"]
    failing = problems if args.strict else errors
    if args.json:
        print(json.dumps({"tool": "provenance_check", "errors": len(errors), "warnings": len(problems) - len(errors), "problems": problems}, indent=2))
    else:
        for p in problems:
            print(f"{p['severity']:<7} {p['rule']} {p['id']}: {p['message']}")
        print(f"{len(errors)} error(s), {len(problems) - len(errors)} warning(s)")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
