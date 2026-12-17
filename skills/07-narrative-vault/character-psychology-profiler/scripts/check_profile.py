#!/usr/bin/env python3
"""Validate a character psychological profile against the canonical template.

RUN, do not read. Standard library only. Reports; never edits. Exit code 1 if any FAIL.

Usage:
  python check_profile.py profile.md              (tier and mode are read from section 0)
  python check_profile.py profile.md --tier deep --mode B
  python check_profile.py --selftest

Checks: required sections in order; header fields; unfilled placeholders; tag and confidence rules
(I or S alone never H, A never H, Mode B needs E or B for H); minimum row counts per tier; Mode-specific
tables (hearsay ledger, uniqueness check, delta spec); 'Not checked:' line; quote length; anchor length.
"""

import argparse
import re
import sys

SECTIONS = [
    (0, "header"),
    (1, "essence"),
    (2, "l1 dispositions"),
    (3, "l2 adaptations"),
    (4, "l3 life story"),
    (5, "l4 situations"),
    (6, "l5 expression"),
    (7, "l6 relations"),
    (8, "l7 dynamics and arc"),
    (9, "l8 application kit"),
    (10, "evidence and audit"),
]
REQUIRED = {"sketch": {0, 1, 2, 3, 5, 10}, "standard": set(range(11)), "deep": set(range(11))}
MIN_ROWS = {  # first header cell -> minimum body rows, by tier
    "sketch": {"Facet": 5, "Situation": 3},
    "standard": {
        "Facet": 11,
        "Rank": 3,
        "Period": 5,
        "Situation": 8,
        "If": 8,
        "Probe": 3,
        "Tension": 2,
        "Other": 2,
    },
    "deep": {
        "Facet": 35,
        "Dimension": 4,
        "Rank": 5,
        "Period": 8,
        "Situation": 12,
        "If": 12,
        "Probe": 5,
        "Tension": 3,
        "Other": 3,
        "Level": 3,
    },
}
UNIQUENESS_MIN = {"sketch": 3, "standard": 3, "deep": 4}
TAG_TOKEN = r"[EBRAWISF](?::[A-Za-z0-9_-]+)?"
TAG_CELL = re.compile(r"^%s(?:\s*[+,;/]\s*%s)*$" % (TAG_TOKEN, TAG_TOKEN))


def parse_tables(lines):
    """Return (tables, headings). A table: dict(header, rows, line, section)."""
    tables, headings, section = [], [], None
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = re.match(r"^##\s+(\d+)\.\s+(.*?)\s*$", ln)
        if m:
            section = int(m.group(1))
            headings.append((section, m.group(2).strip().lower(), i + 1))
        elif re.match(r"^##\s+Appendix", ln):
            section = 99
        if (
            ln.lstrip().startswith("|")
            and i + 1 < len(lines)
            and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1])
        ):
            header = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            tables.append({"header": header, "rows": rows, "line": i + 1, "section": section})
            i = j
            continue
        i += 1
    return tables, headings


def header_fields(tables):
    for t in tables:
        if t["section"] == 0 and [h.lower() for h in t["header"][:2]] == ["field", "value"]:
            return {r[0].lower(): r[1] for r in t["rows"] if len(r) >= 2}
    return {}


def check(text, tier=None, mode=None):
    out = []
    lines = text.splitlines()
    tables, headings = parse_tables(lines)
    fields = header_fields(tables)
    tier = (tier or fields.get("tier", "")).strip().lower()
    mode = (mode or fields.get("mode", "")).strip().upper()
    if tier not in REQUIRED:
        out.append(("FAIL", "tier must be Sketch, Standard or Deep (got '%s')" % tier))
        tier = "standard"
    if mode not in {"A", "B", "C", "D"}:
        out.append(("FAIL", "mode must be A, B, C or D (got '%s')" % mode))
        mode = ""

    # sections
    found = {n: (title, ln) for n, title, ln in headings}
    for n, key in SECTIONS:
        if n in REQUIRED[tier] and n not in found:
            out.append(("FAIL", "missing section %d (%s) required for %s tier" % (n, key, tier)))
        elif n in found and key not in found[n][0]:
            out.append(
                ("WARN", "section %d title '%s' differs from template '%s'" % (n, found[n][0], key))
            )
    nums = [n for n, _, _ in headings]
    if nums != sorted(nums):
        out.append(("FAIL", "sections are out of order"))

    # header fields
    for f in ("mode", "tier", "snapshot", "version", "language"):
        if not fields.get(f, "").strip():
            out.append(("FAIL", "header field '%s' is empty or missing" % f))
    if mode == "D" and fields.get("base profile", "none").strip().lower() in ("", "none"):
        out.append(("FAIL", "Mode D needs a Base profile in the header"))

    # placeholders
    for k, ln in enumerate(lines, 1):
        if "{{" in ln or "}}" in ln or re.search(r"\bTODO\b|\bTBD\b", ln):
            out.append(("FAIL", "unfilled placeholder at line %d" % k))
            break

    # tags and confidence
    bad_tag = bad_conf = rule = 0
    for t in tables:
        h = [x.lower() for x in t["header"]]
        if "basis" not in h:
            continue
        bi = h.index("basis")
        ci = h.index("conf") if "conf" in h else None
        for r in t["rows"]:
            if len(r) <= bi:
                continue
            basis = r[bi].strip()
            if not TAG_CELL.match(basis):
                bad_tag += 1
                continue
            tags = set(re.findall(r"[EBRAWISF]", re.sub(r":[A-Za-z0-9_-]+", "", basis)))
            if "F" in tags:
                out.append(
                    (
                        "WARN",
                        "fanon (F) basis at line %d: allowed only if the user asked for it"
                        % t["line"],
                    )
                )
            if ci is None or len(r) <= ci:
                continue
            conf = r[ci].strip().upper()
            if conf not in ("H", "M", "L"):
                bad_conf += 1
                continue
            if conf == "H":
                if not (tags & set("EBRAW")):
                    rule += 1
                    out.append(
                        (
                            "FAIL",
                            "H confidence on an inference or design row (table at line %d)"
                            % t["line"],
                        )
                    )
                elif "A" in tags:
                    rule += 1
                    out.append(
                        (
                            "FAIL",
                            "H confidence on an imported (A) row (table at line %d)" % t["line"],
                        )
                    )
                elif mode == "B" and not (tags & set("EB")):
                    rule += 1
                    out.append(
                        ("FAIL", "Mode B: H needs E or B basis (table at line %d)" % t["line"])
                    )
    if bad_tag:
        out.append(
            ("FAIL", "%d row(s) have a Basis cell outside the tag set E B R A W I S F" % bad_tag)
        )
    if bad_conf:
        out.append(("FAIL", "%d row(s) have a Conf cell that is not H, M or L" % bad_conf))

    # counts
    counts = {}
    for t in tables:
        key = t["header"][0] if t["header"] else ""
        counts[key] = counts.get(key, 0) + len(t["rows"])
    for key, need in MIN_ROWS[tier].items():
        if counts.get(key, 0) < need:
            out.append(
                (
                    "FAIL",
                    "table '%s' has %d row(s); %s tier needs at least %d"
                    % (key, counts.get(key, 0), tier, need),
                )
            )

    # anchors
    short = 0
    for t in tables:
        h = [x.lower() for x in t["header"]]
        if "behavioral anchors" in h:
            ai = h.index("behavioral anchors")
            short += sum(1 for r in t["rows"] if len(r) > ai and len(r[ai].split()) < 3)
    if short:
        out.append(
            ("WARN", "%d behavioral-anchor cell(s) under 3 words (bare adjectives?)" % short)
        )

    # audit pieces
    if not re.search(r"^Not checked:\s*\S", text, re.M):
        out.append(("FAIL", "missing 'Not checked:' line"))
    if tier in ("standard", "deep"):
        for key in (
            "contradiction register",
            "assumptions and invented elements",
            "open questions",
        ):
            if not re.search(r"^###\s+10\.\d+\s+" + key, text, re.M | re.I):
                out.append(("FAIL", "missing subsection in section 10: %s" % key))
    if mode == "B":
        hs = [
            t
            for t in tables
            if t["section"] == 99
            and t["header"]
            and t["header"][0].lower() == "id"
            and "speaker" in [x.lower() for x in t["header"]]
        ]
        if not hs or sum(len(t["rows"]) for t in hs) < 2:
            out.append(("FAIL", "Mode B needs Appendix B hearsay ledger with at least 2 rows"))
    if mode == "C":
        ut = [t for t in tables if t["header"] and t["header"][0].lower() == "axis"]
        if not ut:
            out.append(("FAIL", "Mode C needs the uniqueness check table (10.4)"))
        else:
            yes = sum(1 for r in ut[0]["rows"] if r and r[-1].strip().upper().startswith("Y"))
            if yes < UNIQUENESS_MIN[tier]:
                out.append(
                    (
                        "FAIL",
                        "uniqueness: differs on %d axes; %s tier needs %d of 6"
                        % (yes, tier, UNIQUENESS_MIN[tier]),
                    )
                )
    if mode == "D":
        dt = [t for t in tables if t["header"] and t["header"][0].lower() == "change"]
        if not dt or not dt[0]["rows"]:
            out.append(("FAIL", "Mode D needs a Delta spec table with at least one row"))

    # quotes
    for k, ln in enumerate(lines, 1):
        for q in re.findall(r"[\"\u201c]([^\"\u201d]{20,})[\"\u201d]", ln):
            if len(q.split()) > 15:
                out.append(("WARN", "quote over 15 words at line %d: paraphrase instead" % k))
                break

    if not any(s == "FAIL" for s, _ in out) and not out:
        out.append(("OK", "no problems found"))
    elif not any(s == "FAIL" for s, _ in out):
        out.append(("OK", "no FAIL-level problems"))
    return out


def _tbl(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + [
        "| " + " | ".join(r) + " |" for r in rows
    ]


def _sketch(mode="A", conf="M", basis="B"):
    L = ["# Test Character: Psychological Profile", "", "Scope: selftest", "", "## 0. Header"]
    L += _tbl(
        ["Field", "Value"],
        [
            ["Mode", mode],
            ["Tier", "Sketch"],
            ["Snapshot", "start"],
            ["Version", "1.0"],
            ["Language", "en-US"],
            ["Base profile", "none"],
        ],
    )
    L += [
        "",
        "## 1. Essence",
        "Core organizing principle: keeps promises at any cost",
        "",
        "## 2. L1 Dispositions",
    ]
    L += _tbl(
        ["Facet", "Band", "Behavioral anchors", "Basis", "Conf"],
        [["Dom%d" % i, "M", "acts early; checks twice", basis, conf] for i in range(5)],
    )
    L += ["", "## 3. L2 Adaptations"] + _tbl(
        ["Item", "Content", "Basis", "Conf"], [["Want", "safety", "E", "H"]]
    )
    L += ["", "## 5. L4 Situations"] + _tbl(
        [
            "Situation",
            "Appraisal",
            "Affect",
            "Goal",
            "Behavior",
            "Regulation",
            "Cost",
            "Basis",
            "Conf",
        ],
        [["s%d" % i, "a", "f", "g", "b", "r", "c", "B", "M"] for i in range(3)],
    )
    L += ["", "## 10. Evidence and Audit"]
    if mode == "C":
        L += _tbl(
            ["Axis", "Ref 1", "Differs from all?"],
            [["Wound", "x", "Y"], ["Want", "x", "Y"], ["Coping", "x", "Y"], ["Moral", "x", "N"]],
        )
    L += ["", "Not checked: nothing outside the selftest"]
    return "\n".join(L)


def selftest():
    r = check(_sketch())
    assert not any(s == "FAIL" for s, _ in r), r
    r = check(_sketch(basis="I", conf="H"))
    assert any("inference" in m for _, m in r), r
    r = check(_sketch().replace("## 5. L4 Situations", "## 55. Other"))
    assert any("missing section 5" in m for _, m in r), r
    r = check(_sketch() + "\n{{placeholder}}")
    assert any("placeholder" in m for _, m in r), r
    r = check(_sketch(mode="B"))
    assert any("hearsay" in m for _, m in r), r
    r = check(_sketch(mode="C"))
    assert not any(s == "FAIL" for s, _ in r), r
    r = check(_sketch(mode="C").replace("| Y |", "| N |"))
    assert any("uniqueness" in m for _, m in r), r
    print("selftest passed")


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("profile", nargs="?")
    ap.add_argument("--tier", choices=["sketch", "standard", "deep"])
    ap.add_argument("--mode", choices=list("ABCD"))
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return 0
    if not a.profile:
        ap.error("profile path required (or --selftest)")
    try:
        text = open(a.profile, encoding="utf-8").read()
    except OSError as e:
        print("cannot read profile: %s" % e)
        return 2
    res = check(text, a.tier, a.mode)
    for sev, msg in res:
        print("%s: %s" % (sev, msg))
    return 1 if any(s == "FAIL" for s, _ in res) else 0


if __name__ == "__main__":
    sys.exit(main())
