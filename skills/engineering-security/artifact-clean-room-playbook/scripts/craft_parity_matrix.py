#!/usr/bin/env python3
"""Compare two sets of measurements (reference and rebuild) and report pass, fail or unknown per check.

    python -I scripts/craft_parity_matrix.py --reference REF.json --rebuild REBUILD.json
        [--require-widths 390,768,1440] [--require-states menu-open,dialog]
        [--previous LAST_REPORT.json --round N --max-rounds 3] [--allow-unknown] [--json]

Input shape (both files): {"checks": [{"id": "w390-header", "value": 64, "tolerance": 2, "dimension": "layout",
"width": 390, "state": "default", "ref": "ledger id", "measured": true}]}. A rebuild file may also be a plain
{"id": value} map. Numbers match within an absolute `tolerance` (default 0) or a relative `tolerance_pct`; strings,
booleans and lists must be equal. A null value, `"measured": false`, or a check missing on either side is `unknown`,
never `pass`. Duplicate ids are a data error.

Matrix coverage: --require-widths lists the widths every reference must be measured at; --require-states adds the
opened states that must exist at each required width. A required width or width and state pair with no reference check
is reported as a `gap` and counts as unknown. Phone width is the narrowest required width; the script warns when it
is not below 768.

Rounds: --previous takes the JSON report of the last round and derives fixed, regressions and persisting failures, then
a stop reason: all_pass, unchanged_failing_set, check_failed_twice, round_limit, only_unknown_remain. can_refine is
true only when something fails and no stop reason applies. It reads numbers, never a builder's summary.

Exit codes: 0 every check passes and no gap (with --allow-unknown, no fail); 1 failures, unknowns or gaps; 2 usage error
or bad input.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

sys.dont_write_bytecode = True


class DataError(ValueError):
    pass


def load_checks(path: str, side: str) -> dict[str, dict]:
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise DataError(f"{side}: {exc}") from exc
    if isinstance(data, dict) and "checks" in data:
        entries = data["checks"]
    elif isinstance(data, dict):
        entries = [{"id": key, "value": value} for key, value in data.items()]
    else:
        raise DataError(f"{side}: expected an object with `checks` or an id-to-value map")
    if not isinstance(entries, list):
        raise DataError(f"{side}: `checks` must be a list")
    checks: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict) or "id" not in entry:
            raise DataError(f"{side}: every check needs an `id`")
        check_id = str(entry["id"])
        if check_id in checks:
            raise DataError(f"{side}: duplicate check id `{check_id}`")
        checks[check_id] = entry
    return checks


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def compare(ref: dict, reb: dict | None) -> tuple[str, str]:
    """Return (result, why)."""
    if ref.get("measured") is False or ref.get("value") is None:
        return "unknown", "reference was not measured"
    if reb is None:
        return "unknown", "rebuild has no measurement for this check"
    if reb.get("measured") is False or reb.get("value") is None:
        return "unknown", "rebuild was not measured"
    a, b = ref["value"], reb["value"]
    if is_number(a) and is_number(b):
        tol = ref.get("tolerance", 0)
        pct = ref.get("tolerance_pct")
        if not is_number(tol) or tol < 0 or (pct is not None and (not is_number(pct) or pct < 0)):
            raise DataError(f"check `{ref['id']}`: tolerance must be a non-negative number")
        allowed = max(tol, abs(a) * pct / 100.0) if pct is not None else tol
        delta = abs(a - b)
        if delta <= allowed:
            return "pass", f"difference {delta:g} within {allowed:g}"
        return "fail", f"difference {delta:g} exceeds {allowed:g}"
    if ref.get("tolerance") not in (None, 0):
        raise DataError(f"check `{ref['id']}`: tolerance applies to numbers only")
    if a == b and type(a) is type(b):
        return "pass", "equal"
    return "fail", "values differ"


def width_gaps(reference: dict[str, dict], widths: list[int], states: list[str]) -> list[dict]:
    seen = {(c.get("width"), str(c.get("state", "default"))) for c in reference.values() if c.get("width") is not None}
    gaps = []
    for width in widths:
        if not any(w == width for w, _ in seen):
            gaps.append({"width": width, "state": None, "why": "no reference check at this width"})
            continue
        for state in states:
            if (width, state) not in seen:
                gaps.append({"width": width, "state": state, "why": "state not measured at this width"})
    return gaps


def build_report(reference, rebuild, widths, states, previous, round_no, max_rounds) -> dict:
    results = []
    for check_id, ref in reference.items():
        result, why = compare(ref, rebuild.get(check_id))
        results.append({"id": check_id, "dimension": ref.get("dimension"), "width": ref.get("width"),
                        "state": ref.get("state"), "reference": ref.get("value"),
                        "rebuild": (rebuild.get(check_id) or {}).get("value"), "result": result, "why": why,
                        "ref": ref.get("ref")})
    extra = sorted(set(rebuild) - set(reference))
    gaps = width_gaps(reference, widths, states)
    warnings = []
    if widths and min(widths) >= 768:
        warnings.append("narrowest required width is not below 768: no phone-size check")
    if extra:
        warnings.append(f"{len(extra)} rebuild check(s) have no reference and were ignored: " + ", ".join(extra[:5]))
    count = {r: sum(1 for x in results if x["result"] == r) for r in ("pass", "fail", "unknown")}
    count["unknown"] += len(gaps)
    failing = sorted(x["id"] for x in results if x["result"] == "fail")
    report = {"tool": "craft_parity_matrix", "passed": count["pass"], "failed": count["fail"], "unknown": count["unknown"],
              "results": results, "gaps": gaps, "warnings": warnings, "failing": failing, "round": round_no,
              "stop_reasons": [], "can_refine": False}
    stops = report["stop_reasons"]
    if not failing and count["unknown"] == 0:
        stops.append("all_pass")
    if previous is not None:
        before = set(previous.get("failing", []))
        now = set(failing)
        report["fixed"] = sorted(before - now)
        report["regressions"] = sorted(now - before)
        report["persisting"] = sorted(before & now)
        if now and now == before:
            stops.append("unchanged_failing_set")
        elif report["persisting"]:
            stops.append("check_failed_twice")
    if round_no is not None and max_rounds is not None and round_no >= max_rounds and failing:
        stops.append("round_limit")
    if not failing and count["unknown"] > 0:
        stops.append("only_unknown_remain")
    report["can_refine"] = bool(failing) and not stops
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Parity of a rebuild against reference measurements.")
    parser.add_argument("--reference", required=True)
    parser.add_argument("--rebuild", required=True)
    parser.add_argument("--require-widths", default="", help="comma list, e.g. 390,768,1440")
    parser.add_argument("--require-states", default="", help="comma list of opened states needed at each width")
    parser.add_argument("--previous", help="JSON report of the previous round")
    parser.add_argument("--round", type=int)
    parser.add_argument("--max-rounds", type=int, default=3)
    parser.add_argument("--allow-unknown", action="store_true", help="unknown results do not fail the exit code")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        widths = [int(w) for w in args.require_widths.split(",") if w.strip()]
        states = [s.strip() for s in args.require_states.split(",") if s.strip()]
        if any(w <= 0 for w in widths):
            raise DataError("widths must be positive whole numbers")
        reference = load_checks(args.reference, "reference")
        rebuild = load_checks(args.rebuild, "rebuild")
        previous = None
        if args.previous:
            previous = json.loads(pathlib.Path(args.previous).read_text(encoding="utf-8"))
            if not isinstance(previous, dict):
                raise DataError("previous: expected a report object")
        report = build_report(reference, rebuild, widths, states, previous, args.round, args.max_rounds)
    except (DataError, ValueError, OSError, UnicodeDecodeError) as exc:
        print(f"craft_parity_matrix: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for r in report["results"]:
            print(f"{r['result']:<8} {r['id']}: {r['why']}")
        for g in report["gaps"]:
            print(f"gap      width {g['width']} state {g['state'] or '-'}: {g['why']}")
        for w in report["warnings"]:
            print(f"warning  {w}")
        print(f"Passed {report['passed']}, failed {report['failed']}, unknown {report['unknown']}")
        if report["stop_reasons"]:
            print("stop: " + ", ".join(report["stop_reasons"]))
        print(f"can_refine: {'yes' if report['can_refine'] else 'no'}")
    bad = report["failed"] > 0 or (report["unknown"] > 0 and not args.allow_unknown)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
