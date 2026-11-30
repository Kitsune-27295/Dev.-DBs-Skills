#!/usr/bin/env python3
"""Check the structure of an exported REA evidence bundle (JSON) without importing or trusting it.

    python -I scripts/rea_evidence_bundle_lint.py BUNDLE.json [--json] [--strict] [--privacy] [--max-bytes N]

Use it before you hand a bundle to someone, attach it to a report, or rely on it as the ledger of a session. It checks
shape and cross references only. It does NOT recompute evidence identifiers (the digest rules belong to the REA
importer: import the bundle there to authenticate it) and it never contacts anything. The format revision, section names,
enums and id shapes below are from public docs and source reading; verify against a real export before relying on a
clean result.

Rules (error unless marked warning):
  B000 file is not readable JSON, not an object, or larger than --max-bytes
  B001 `evidence_format` is not 2
  B002 a required section is missing or not a list, or an unexpected top-level key exists
  B003 a record id is not `ev_` plus 64 lowercase hex characters, or is duplicated
  B004 a record lacks a required key
  B005 `confidence` or `authority` outside the known values
  B006 a record links to an `evidence_links` id that is not in the bundle (warning: partial bundles exist)
  B007 `limitations` is not a list of strings (warning when empty on an inferred record)
  B008 an unknown has a bad status, a resolved status without a resolution, a contradicted status without contradicting
       ids, or cites an evidence id that is not in the bundle (the last is a warning)
  B009 a scenario or capture entry names a record that is not in the bundle, or a scenario whose authority is not
       controlled-replay
  B010 an `observed` record whose authority is `analyst-inference` (contradiction, warning)
  P001 with --privacy: credential-shaped tokens or personal home paths appear in the file (rule id and count only,
       matched text is never printed) (warning)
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

SECTIONS = ("artifacts", "providers", "environments", "scenarios", "captures", "unknowns", "records")
RECORD_KEYS = (
    "evidence_id", "evidence_format", "subject", "provider", "analysis_profile", "predicate_type", "operation",
    "parameters", "raw_result", "normalized_result", "confidence", "authority", "environment", "limitations",
    "relationship_coverage", "locations", "evidence_links",
)
CONFIDENCE = {"observed", "derived", "inferred"}
AUTHORITY = {"shipped-artifact", "controlled-replay", "historical-reference", "external-service", "analyst-inference"}
UNKNOWN_STATUS = {"open", "investigating", "blocked", "contradicted", "resolved"}
EV_ID = re.compile(r"^ev_[a-f0-9]{64}$")
DEFAULT_MAX = 64 * 1024**2


def _sibling(name: str):
    path = pathlib.Path(__file__).resolve().with_name(f"{name}.py")
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def lint(bundle: object) -> list[dict]:
    """Return findings as dicts: rule, severity, where, message."""
    out: list[dict] = []

    def add(rule: str, severity: str, where: str, message: str) -> None:
        out.append({"rule": rule, "severity": severity, "where": where, "message": message})

    if not isinstance(bundle, dict):
        add("B000", "error", "$", "top level is not a JSON object")
        return out
    if bundle.get("evidence_format") != 2:
        add("B001", "error", "evidence_format", f"expected 2, found {bundle.get('evidence_format')!r}; recreate the observations with a current REA release")
    for key in SECTIONS:
        if not isinstance(bundle.get(key), list):
            add("B002", "error", key, "section is missing or not a list")
    for key in bundle:
        if key != "evidence_format" and key not in SECTIONS:
            add("B002", "error", str(key)[:60], "unexpected top-level key")
    records = bundle.get("records") if isinstance(bundle.get("records"), list) else []
    ids: set[str] = set()
    for index, record in enumerate(records):
        where = f"records[{index}]"
        if not isinstance(record, dict):
            add("B004", "error", where, "record is not an object")
            continue
        rid = record.get("evidence_id")
        if not isinstance(rid, str) or not EV_ID.match(rid):
            add("B003", "error", where, "evidence_id is not ev_ plus 64 lowercase hex characters")
        elif rid in ids:
            add("B003", "error", where, "duplicate evidence_id")
        else:
            ids.add(rid)
        missing = [k for k in RECORD_KEYS if k not in record]
        if missing:
            add("B004", "error", where, "missing key(s): " + ", ".join(missing))
        if record.get("evidence_format", 2) != 2:
            add("B001", "error", where, "record evidence_format is not 2")
        if record.get("confidence") not in CONFIDENCE:
            add("B005", "error", where, "confidence is not observed, derived or inferred")
        if record.get("authority") not in AUTHORITY:
            add("B005", "error", where, "authority outside the known values")
        if record.get("confidence") == "observed" and record.get("authority") == "analyst-inference":
            add("B010", "warning", where, "observed confidence with analyst-inference authority")
        limits = record.get("limitations")
        if not isinstance(limits, list) or not all(isinstance(x, str) for x in limits):
            add("B007", "error", where, "limitations is not a list of strings")
        elif not limits and record.get("confidence") == "inferred":
            add("B007", "warning", where, "inferred record states no limitations")
    for index, record in enumerate(records):
        if isinstance(record, dict) and isinstance(record.get("evidence_links"), list):
            for link in record["evidence_links"]:
                if link not in ids:
                    add("B006", "warning", f"records[{index}].evidence_links", "linked record is not in this bundle")
    for section in ("scenarios", "captures"):
        for index, entry in enumerate(bundle.get(section) or []):
            where = f"{section}[{index}]"
            if not isinstance(entry, dict) or entry.get("evidence_id") not in ids:
                add("B009", "error", where, "names a record that is not in the bundle")
            elif section == "scenarios" and entry.get("authority") != "controlled-replay":
                add("B009", "error", where, "scenario authority is not controlled-replay")
    for index, unknown in enumerate(bundle.get("unknowns") or []):
        where = f"unknowns[{index}]"
        if not isinstance(unknown, dict):
            add("B008", "error", where, "unknown is not an object")
            continue
        status = unknown.get("status")
        if status not in UNKNOWN_STATUS:
            add("B008", "error", where, "status is not open, investigating, blocked, contradicted or resolved")
        if (status == "resolved") != (unknown.get("resolution") is not None):
            add("B008", "error", where, "only a resolved unknown carries a resolution")
        if status == "contradicted" and not unknown.get("contradicting_evidence_ids"):
            add("B008", "error", where, "contradicted status needs contradicting evidence ids")
        cited = []
        for key in ("supporting_evidence_ids", "contradicting_evidence_ids", "mutation_evidence_ids"):
            value = unknown.get(key)
            if isinstance(value, list):
                cited += [x for x in value if isinstance(x, str)]
        if any(x not in ids for x in cited):
            add("B008", "warning", where, "cites an evidence id that is not in the bundle")
    return out


def summarize(bundle: object) -> dict:
    if not isinstance(bundle, dict):
        return {}
    records = [r for r in bundle.get("records", []) if isinstance(r, dict)] if isinstance(bundle.get("records"), list) else []
    count = lambda key: {v: sum(1 for r in records if r.get(key) == v) for v in sorted({str(r.get(key)) for r in records})}
    unknowns = [u for u in bundle.get("unknowns", []) if isinstance(u, dict)] if isinstance(bundle.get("unknowns"), list) else []
    return {
        "records": len(records),
        "by_authority": count("authority"),
        "by_confidence": count("confidence"),
        "operations": len({r.get("operation") for r in records}),
        "unknowns": {s: sum(1 for u in unknowns if u.get("status") == s) for s in sorted({str(u.get("status")) for u in unknowns})},
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint the structure of an exported REA evidence bundle (read-only).")
    parser.add_argument("bundle")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="warnings also fail")
    parser.add_argument("--privacy", action="store_true", help="also count credential-shaped tokens and home paths (never printed)")
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_MAX)
    args = parser.parse_args(argv)
    path = pathlib.Path(args.bundle)
    try:
        if path.is_symlink() or not path.is_file():
            raise OSError("not a regular file")
        if path.stat().st_size > args.max_bytes:
            print(f"rea_evidence_bundle_lint: file larger than --max-bytes ({args.max_bytes})", file=sys.stderr)
            return 2
        raw = path.read_bytes()
        bundle = json.loads(raw.decode("utf-8"))
    except (OSError, ValueError) as exc:
        print(f"rea_evidence_bundle_lint: cannot read JSON ({exc.__class__.__name__})", file=sys.stderr)
        return 2
    findings = lint(bundle)
    if args.privacy:
        scanner = _sibling("secret_path_scan")
        if scanner is not None:
            counts: dict[str, int] = {}
            for hit in scanner.scan_bytes(raw):
                counts[hit["rule"]] = counts.get(hit["rule"], 0) + 1
            for rule, n in sorted(counts.items()):
                findings.append({"rule": "P001", "severity": "warning", "where": rule, "message": f"{n} match(es); matched text not shown"})
    errors = [f for f in findings if f["severity"] == "error"]
    warnings = [f for f in findings if f["severity"] == "warning"]
    result = {
        "file": path.name,
        "summary": summarize(bundle),
        "errors": len(errors),
        "warnings": len(warnings),
        "findings": findings,
        "note": "evidence ids were not recomputed; import the bundle in REA to authenticate it",
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{path.name}: {result['summary'].get('records', 0)} record(s), {len(errors)} error(s), {len(warnings)} warning(s)")
        for f in findings:
            print(f"  {f['rule']} {f['severity']:<7} {f['where']}: {f['message']}")
        print("  note: " + result["note"])
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
