#!/usr/bin/env python3
"""Check evidence tags in a character profile. Run it: check_profile_tags.py profile.md [--mode B]."""
import argparse
import re
import sys

CELL = re.compile(r"^[EBRAWISF](\s*[+,/]\s*[EBRAWISF])*$")


def check(text, mode=""):
    errors, header = [], None
    for number, line in enumerate(text.splitlines(), 1):
        if "{{" in line:
            errors.append(f"line {number}: unfilled placeholder")
        if not line.lstrip().startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if "basis" not in header or "conf" not in header or set(line) <= set("|-: "):
            continue
        if len(cells) != len(header):
            errors.append(f"line {number}: {len(cells)} cells, header has {len(header)}")
            continue
        basis, conf = cells[header.index("basis")], cells[header.index("conf")].upper()
        if not CELL.match(basis) or conf not in ("H", "M", "L"):
            errors.append(f"line {number}: bad basis '{basis}' or confidence '{conf}'")
            continue
        tags = set(re.findall("[EBRAWISF]", basis))
        if conf == "H" and (tags <= set("ISF") or "A" in tags):
            errors.append(f"line {number}: H not allowed for basis {basis}")
        elif conf == "H" and mode == "B" and not tags & set("EB"):
            errors.append(f"line {number}: mode B needs E or B for H")
    if not re.search(r"^Not checked:\s*\S", text, re.M):
        errors.append("missing 'Not checked:' line")
    return errors


def selftest():
    good = "| Trait | Basis | Conf |\n|---|---|---|\n| calm | B | H |\n\nNot checked: volume 3"
    assert check(good) == []
    assert check(good.replace("| B |", "| I |"))
    assert check(good.replace("| B |", "| E+A |"))
    assert check(good.replace("| B |", "| R |"), "B")
    assert check(good.replace("Not checked:", "Checked:"))
    print("selftest passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", nargs="?")
    parser.add_argument("--mode", choices=list("ABCD"), default="")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        selftest()
        sys.exit(0)
    if not args.profile:
        parser.error("profile path required")
    with open(args.profile, encoding="utf-8") as handle:
        found = check(handle.read(), args.mode)
    print("\n".join(found) or "ok")
    sys.exit(1 if found else 0)
