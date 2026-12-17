#!/usr/bin/env python3
"""Lint skills for the mistakes a prose rule cannot stop. Standard library only. Run it, do not read it.

    python check_skill_lint.py <folder-or-SKILL.md> [...]   # walks folders for SKILL.md
    python check_skill_lint.py --strict <folder> ...        # exit 1 on any finding, not only on errors
    python check_skill_lint.py --selftest                   # built-in good and bad skills, run before trusting a result

Complements `check_frontmatter_strict.py` (YAML) and the pack's `check_skills.py` (names, size, links, indexes).
Output: `path:line: ERROR|WARN code message`. Exit 1 on any ERROR (or any finding with --strict).

Codes:
  E01 description contains an XML-looking tag (the Claude platform rejects it)
  E02 name contains a reserved word (`anthropic`, `claude`)
  W01 a relative link leaves the skill folder (`../other-skill/...`): an operative dependency is "call the Skill tool
      with <name>", and a shared document lives in the skill that owns it
  W02 the skill spawns or launches a subagent but never says "fresh context" (a harness may fork the parent conversation)
  W03 a reference file over 100 lines has no contents list in its first 15 lines (a partial preview misses the rest)
  W04 a user-reachable dependency written as a bare `/name` slash mention in a step (ambiguous; name the Skill tool)
  W05 non-foundation, non-vendored skill has no `- [ ]` decision checklist gate (Quick Decision Checklist)
A vendored folder (it has an `UPSTREAM.md`) is checked for E01 and E02 only, so upstream text stays byte-identical.
This is a pre-filter for the common cases; a finding is a question for the author, not a verdict.
"""

from __future__ import annotations

import pathlib
import re
import sys
import tempfile

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TAG = re.compile(r"</?[A-Za-z][\w-]*[^<>]*>")
RESERVED = ("anthropic", "claude")
DISPATCH = re.compile(r"\b(Spawn|Launch|Dispatch|Fan[- ]?out|Delegate|Run|Parallelize)\b[^.\n]{0,80}\b(sub-?agents?|workers?|runners?)\b")
SLASH = re.compile(r"(?<![\w/.:`-])/[a-z][a-z0-9]+(?:-[a-z0-9]+)+(?![\w/.-])")


def _foundation_names(start: pathlib.Path) -> set[str]:
    for parent in (start, *start.parents):
        lock = parent / "FOUNDATION.sha256"
        if lock.is_file():
            return {
                line.split("  ", 1)[1].strip()
                for line in lock.read_text(encoding="utf-8").splitlines()
                if "  " in line
            }
    return set()


def frontmatter(text: str) -> tuple[dict[str, str], int]:
    text = text.lstrip("\ufeff")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return {}, 0
    fields = {}
    for line in m.group(1).split("\n"):
        k = re.match(r"^([A-Za-z_][\w.-]*):[ \t]*(.*)$", line)
        if k:
            fields[k.group(1)] = k.group(2).strip().strip("\"'")
    return fields, m.group(0).count("\n") + 1


def lint(skill_md: pathlib.Path) -> list[tuple[pathlib.Path, int, str, str]]:
    out: list[tuple[pathlib.Path, int, str, str]] = []
    folder = skill_md.parent
    text = skill_md.read_text(encoding="utf-8")
    fields, body_start = frontmatter(text)
    if TAG.search(fields.get("description", "")):
        out.append((skill_md, 2, "ERROR", "E01 description contains an XML-looking tag"))
    if any(w in fields.get("name", "") for w in RESERVED):
        out.append((skill_md, 2, "ERROR", "E02 name contains a reserved word (anthropic, claude)"))
    if (folder / "UPSTREAM.md").is_file():
        return out
    docs = [skill_md, *sorted(folder.rglob("*.md"))]
    seen = set()
    for md in docs:
        if md in seen:
            continue
        seen.add(md)
        lines = md.read_text(encoding="utf-8").split("\n")
        in_fence = False
        for n, line in enumerate(lines, 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
            if in_fence:
                continue
            for target in LINK.findall(line):
                if re.match(r"^[a-z][a-z0-9+.-]*:|^#", target):
                    continue
                resolved = (md.parent / target.split("#")[0]).resolve()
                if folder.resolve() not in (resolved, *resolved.parents):
                    out.append((md, n, "WARN", f"W01 link `{target}` leaves the skill folder"))
            if md == skill_md and n > body_start and SLASH.search(line) and re.match(r"^\s*(\d+\.|[-*])\s", line):
                out.append((md, n, "WARN", "W04 bare `/name` mention in a step; say which Skill tool call is meant"))
        if md != skill_md and len(lines) > 100:
            head = "\n".join(lines[:15]).lower()
            if "contents" not in head and "table of contents" not in head:
                out.append((md, 1, "WARN", f"W03 {len(lines)} lines and no contents list in the first 15"))
    whole = "\n".join(p.read_text(encoding="utf-8") for p in docs)
    if DISPATCH.search(text) and not re.search(r"fresh[- ](context|sub-?agent)", whole, re.I):
        out.append((skill_md, 1, "WARN", "W02 dispatches a subagent but never says to start it with a fresh context window"))
    if folder.name not in _foundation_names(folder) and "- [ ]" not in text:
        out.append((skill_md, 1, "WARN", "W05 non-foundation skill is missing a `- [ ]` Quick Decision Checklist gate"))
    return out


def targets(args: list[str]) -> list[pathlib.Path]:
    found: list[pathlib.Path] = []
    for a in args:
        p = pathlib.Path(a).expanduser()
        found += [p] if p.is_file() else sorted(p.rglob("SKILL.md"))
    return found


def selftest() -> int:
    good = '---\nname: ok-skill\ndescription: "Does a thing. Use when asked."\n---\n\n# Ok\n\n1. Do it.\n\n## Quick Decision Checklist\n- [ ] Verified real output?\n'
    bad = (
        '---\nname: claude-helper\ndescription: "Use <b>this</b> when asked."\n---\n\n# Bad\n\n'
        "1. Run /other-skill for the rest, see [x](../other/SKILL.md).\n2. Spawn a subagent to check.\n"
    )
    long_ref = "# Ref\n" + "\n".join(f"line {i}" for i in range(120))
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        (root / "ok-skill").mkdir()
        (root / "ok-skill" / "SKILL.md").write_text(good, encoding="utf-8")
        (root / "claude-helper" / "references").mkdir(parents=True)
        (root / "claude-helper" / "SKILL.md").write_text(bad, encoding="utf-8")
        (root / "claude-helper" / "references" / "long.md").write_text(long_ref, encoding="utf-8")
        (root / "other").mkdir()
        (root / "other" / "SKILL.md").write_text(good, encoding="utf-8")
        (root / "vendored" / "references").mkdir(parents=True)
        (root / "vendored" / "SKILL.md").write_text(good.replace("ok-skill", "vendored") + "[x](../other/SKILL.md)\n", encoding="utf-8")
        (root / "vendored" / "references" / "long.md").write_text(long_ref, encoding="utf-8")
        (root / "vendored" / "UPSTREAM.md").write_text("# Upstream\n", encoding="utf-8")
        vend = [f for p in targets([str(root / "vendored")]) for f in lint(p)]
        clean = [f for p in targets([str(root / "ok-skill")]) for f in lint(p)]
        dirty = {f[3].split()[0] for p in targets([str(root / "claude-helper")]) for f in lint(p)}
    want = {"E01", "E02", "W01", "W02", "W03", "W04", "W05"}
    if clean or vend or dirty != want:
        print(f"selftest FAILED: good skill gave {[f[3] for f in clean]}; bad skill gave {sorted(dirty)}, wanted {sorted(want)}; vendored folder gave {[f[3] for f in vend]}")
        return 1
    print("selftest OK: good skill clean, bad skill raised all seven codes, vendored folder skipped")
    return 0


def main(argv: list[str]) -> int:
    if argv == ["--selftest"]:
        return selftest()
    strict = "--strict" in argv
    paths = targets([a for a in argv if a != "--strict"])
    if not paths:
        print(__doc__)
        return 2
    findings = [f for p in paths for f in lint(p)]
    for path, line, level, msg in findings:
        print(f"{path}:{line}: {level} {msg}")
    errors = sum(1 for f in findings if f[2] == "ERROR")
    print(f"{len(paths)} skill(s), {errors} error(s), {len(findings) - errors} warning(s)")
    return 1 if errors or (strict and findings) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
