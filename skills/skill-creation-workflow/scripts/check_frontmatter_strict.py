#!/usr/bin/env python3
"""Strict frontmatter check for SKILL.md files. Standard library only. Run it, do not read it.

    python check_frontmatter_strict.py <folder-or-SKILL.md> [...]   # walks folders for SKILL.md
    python check_frontmatter_strict.py --selftest                   # built-in good and bad samples

Why: an installer that parses the block with a strict YAML parser skips a skill whose `description` is an unquoted
value containing ": " (read as a nested mapping), with no error shown to the user. This reproduces the common
failures without a YAML library. Output: `path:line: ERROR|WARN code message`; exit 1 when any ERROR is found.

Codes: E01 no/unclosed block, E02 tab or control character, E03 duplicate key, E04 missing or empty name or description,
E05 unquoted ": " or trailing ":", E06 plain value starts with a YAML indicator, E07 bad double-quoted value (unterminated,
unescaped inner quote, invalid escape), E08 bad single-quoted value, E09 name or description is not a string,
E10 stray line that is not `key: value`; W01 " #" in a plain value silently cuts the text (a comment).
This is a pre-filter for the common cases, not a full YAML parser: confirm with a real parser (`yaml`, PyYAML) when it matters.
"""

from __future__ import annotations

import pathlib
import re
import sys

KEY = re.compile(r"^([A-Za-z_][\w.-]*):(?:[ \t]+(.*))?$")
INDICATORS = set("[]{},&*!|>%@`#")
ESCAPES = set("0abtnvfre \"/\\N_LPxuU\t")
REQUIRED = ("name", "description")


def split_block(text: str):
    """Return (lines, first_line_number) of the frontmatter block, or an error string."""
    if text.startswith("\ufeff"):
        return "E01 byte-order mark before the opening ---: the block is not found by an anchored match"
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return "E01 no frontmatter block (needs an opening --- on line 1 and a closing ---)"
    return m.group(1).split("\n"), 2


def check_quoted(value: str, quote: str, rest_lines: list[str]) -> str | None:
    """Scan a quoted value that may continue on later lines; return an error message or None."""
    text = " ".join([value] + [r.strip() for r in rest_lines])
    i, n = 1, len(text)
    while i < n:
        c = text[i]
        if quote == '"' and c == "\\":
            if i + 1 >= n or text[i + 1] not in ESCAPES:
                return f"E07 invalid escape {text[i:i + 2]!r} in a double-quoted value (write \\\\ for a backslash)"
            i += 2
            continue
        if c == quote:
            if quote == "'" and i + 1 < n and text[i + 1] == "'":
                i += 2
                continue
            tail = text[i + 1:].strip()
            if tail and not tail.startswith("#"):
                code = "E07" if quote == '"' else "E08"
                what = "unescaped inner double quote (use \\\")" if quote == '"' else "lone single quote (double it: '')"
                return f"{code} text after the closing quote: {what}"
            return None
        i += 1
    code = "E07" if quote == '"' else "E08"
    return f"{code} unterminated {quote}-quoted value"


def check_plain(text: str, line_no: int, first: bool, key: str):
    """Yield (line, level, message) for one physical line of a plain scalar."""
    if first and text and text[0] in INDICATORS and not (key not in REQUIRED and text[0] in "[{"):
        if text[0] != "#":
            yield line_no, "ERROR", f"E06 plain value starts with {text[0]!r}, a YAML indicator: quote the whole value"
    if first and re.match(r"^[-?:](\s|$)", text):
        yield line_no, "ERROR", "E06 plain value starts with an indicator followed by a space: quote the whole value"
    if re.search(r":(\s|$)", text):
        yield line_no, "ERROR", "E05 unquoted ': ' (or trailing ':') is read as a nested mapping: wrap the value in double quotes"
    if re.search(r"\s#", text):
        yield line_no, "WARN", "W01 ' #' starts a YAML comment in a plain value and silently drops the rest: quote the value"


def check_text(text: str) -> list[tuple[int, str, str]]:
    found = split_block(text)
    if isinstance(found, str):
        return [(1, "ERROR", found)]
    lines, base = found
    out: list[tuple[int, str, str]] = []
    entries: list[tuple[str, int, str, list[tuple[int, str]]]] = []
    for off, raw in enumerate(lines):
        no = base + off
        line = raw.rstrip("\r")
        if "\t" in line.lstrip(" ") or any(ord(ch) < 32 and ch != "\t" for ch in line):
            out.append((no, "ERROR", "E02 tab or control character: indent with spaces only"))
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in " \t":
            if entries:
                entries[-1][3].append((no, line.strip()))
            continue
        m = KEY.match(line)
        if not m:
            out.append((no, "ERROR", "E10 top-level line is not `key: value`"))
            continue
        entries.append((m.group(1), no, (m.group(2) or "").strip(), []))
    seen: dict[str, int] = {}
    for key, no, value, cont in entries:
        if key in seen:
            out.append((no, "ERROR", f"E03 duplicate key `{key}` (first on line {seen[key]})"))
        seen.setdefault(key, no)
        if value and value[0] in "|>":
            continue
        if not value:
            if key in REQUIRED:
                out.append((no, "ERROR", f"E04 `{key}` is empty" if not cont else f"E09 `{key}` must be a string, not a collection"))
            continue
        if value[0] in "\"'":
            msg = check_quoted(value, value[0], [t for _, t in cont])
            if msg:
                out.append((no, "ERROR", msg))
            continue
        if key in REQUIRED and value[0] in "[{":
            out.append((no, "ERROR", f"E09 `{key}` must be a string, not a flow collection"))
            continue
        for ln, lvl, msg in check_plain(value, no, True, key):
            out.append((ln, lvl, msg))
        for ln, t in cont:
            out.extend(check_plain(t, ln, False, key))
    for key in REQUIRED:
        if key not in seen:
            out.append((base - 1, "ERROR", f"E04 missing `{key}`"))
    return sorted(out)


def skill_files(args: list[str]) -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for a in args:
        p = pathlib.Path(a)
        files.extend(sorted(p.rglob("SKILL.md")) if p.is_dir() else [p])
    return files


GOOD = {
    "quoted": '---\nname: x\ndescription: "Does a thing: with a colon. Use when asked."\n---\nbody',
    "plain no colon": "---\nname: x\ndescription: Does a thing and ends cleanly. Use when asked.\n---\n",
    "colon without space": "---\nname: x\ndescription: Reads http://host:8080/path and a:b pairs\n---\n",
    "single quoted": "---\nname: x\ndescription: 'It''s fine: really'\n---\n",
    "block scalar": "---\nname: x\ndescription: >\n  Folded text: with a colon.\n  Second line.\n---\n",
    "flow list on other key": "---\nname: x\ndescription: ok\nallowed-tools: [Read, Grep]\n---\n",
    "multi-line quoted": '---\nname: x\ndescription: "line one:\n  line two"\n---\n',
}
BAD = {
    "E05": "---\nname: x\ndescription: Does a thing: then another. Use when asked.\n---\n",
    "E05 ": "---\nname: x\ndescription: Ends with a colon:\n---\n",
    "E06": "---\nname: x\ndescription: @handle owns this skill\n---\n",
    "E09 flow": "---\nname: x\ndescription: [draft] Does a thing\n---\n",
    "E06 *": "---\nname: x\ndescription: *star first\n---\n",
    "E07 inner quote": '---\nname: x\ndescription: "Says "hello" to users"\n---\n',
    "E07 escape": '---\nname: x\ndescription: "path C:\\Users\\me and \\(group)"\n---\n',
    "E07 open": '---\nname: x\ndescription: "never closed\n---\n',
    "E08": "---\nname: x\ndescription: 'it's broken'\n---\n",
    "E03": "---\nname: x\nname: y\ndescription: ok\n---\n",
    "E04 missing": "---\nname: x\n---\n",
    "E04 empty": "---\nname: x\ndescription:\n---\n",
    "E09": "---\nname: x\ndescription: [a, b]\n---\n",
    "E01": "name: x\ndescription: ok\n",
    "E01 BOM": "\ufeff---\nname: x\ndescription: ok\n---\n",
    "E02": "---\nname: x\ndescription: ok\n\tbad: 1\n---\n",
    "E05 continuation": "---\nname: x\ndescription: first line\n  second: line\n---\n",
    "W01": "---\nname: x\ndescription: Use for X # not for Y\n---\n",
}


def selftest() -> int:
    bad_count = 0
    for label, text in GOOD.items():
        res = [r for r in check_text(text) if r[1] == "ERROR" or r[2].startswith("W")]
        if res:
            bad_count += 1
            print(f"selftest FAIL good sample {label!r}: {res}")
    for label, text in BAD.items():
        code = label.split()[0]
        res = check_text(text)
        if not any(r[2].startswith(code) for r in res):
            bad_count += 1
            print(f"selftest FAIL bad sample {label!r}: expected {code}, got {res}")
    print(f"selftest: {len(GOOD)} good and {len(BAD)} bad samples, {bad_count} failure(s)")
    return 1 if bad_count else 0


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return selftest()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    errors = warns = 0
    files = skill_files(argv)
    missing = [arg for arg in argv if not skill_files([arg]) or not pathlib.Path(arg).exists()]
    if missing:
        print(f"ERROR: no SKILL.md found at: {', '.join(missing)}", file=sys.stderr)
        return 2
    for f in files:
        try:
            text = f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            print(f"{f}:1: ERROR E01 cannot read as UTF-8 ({exc})")
            errors += 1
            continue
        for line, level, msg in check_text(text):
            print(f"{f}:{line}: {level} {msg}")
            errors += level == "ERROR"
            warns += level == "WARN"
    print(f"{len(files)} file(s), {errors} error(s), {warns} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
