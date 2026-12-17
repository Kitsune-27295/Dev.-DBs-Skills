#!/usr/bin/env python3
"""Check that a folder of skills is intact. Standard library only; reads nothing outside the folder you pass.

    python check_skills.py <skills folder>          # e.g. skills, .claude/skills or ~/.claude/skills
    python check_skills.py --write-manifest         # maintainers: rewrite MANIFEST.sha256 from skills/
    python check_skills.py --write-readme           # maintainers: rewrite the README catalog table from skills/
    python check_skills.py --redundancy [folder]    # repeated paragraphs across skills (first pass of the redundancy review)
    python check_skills.py --write-foundation-lock  # maintainers: re-pin FOUNDATION.sha256 after a deliberate pstack upstream sync

Skill folders are found one to three levels deep, so the scoped layout (`skills/<NN-scope>/<category>/<name>/` or `skills/<NN-scope>/<name>/`),
the legacy category layout (`skills/<category>/<name>/`), and a flat installed folder (`<name>/`) work; a skill name
must be unique across scopes and categories. When the folder is this pack's own `skills/`, every leaf category/scope
folder must be listed in `.claude-plugin/marketplace.json`, every `NN-*` scope must have a `dev-dbs-<scope>` plugin,
`MANIFEST.sha256` must match the files on disk, and every pstack foundation `SKILL.md` body must match `FOUNDATION.sha256`.
For every `<folder>/SKILL.md` it checks: front matter present, `name` equal to the folder name and a valid name,
a non-empty `description` (at most 1024 characters; at most 1000 for this pack's own, non-vendored skills), for this pack's own skills at most 500 lines, every relative Markdown link resolving inside the skill folder,
and every mention of another skill of this pack (in backticks) naming a skill that is installed. Exit code 1 on error.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

PACK = (
    # architecture (6)
    "architect",
    "backend-and-api-engineering",
    "blast-radius",
    "codebase-migration-protocol",
    "correct",
    "knowledge-map",
    # cloud-native-ai (14)
    "agent-rules-authoring",
    "ai-evals",
    "arena",
    "deliverable-formats",
    "docker-and-podman",
    "ketchup",
    "ketchup-video",
    "make-bot-ui",
    "mcp-server-architect",
    "recall",
    "reflect",
    "skill-creation-workflow",
    "swarm",
    "unslop",
    # documentation (17)
    "canvas-design",
    "diagramming-systems",
    "docx",
    "frontend-design",
    "gsap-core",
    "gsap-performance",
    "gsap-plugins",
    "gsap-timeline",
    "mermaid-diagram",
    "official-docs-research",
    "pdf",
    "pptx",
    "teach",
    "technical-writing",
    "theme-factory",
    "ui-design-system",
    "xlsx",
    # engineering-security (18)
    "benchmark-checklist",
    "create-formal-verification-skill",
    "create-verification-skill",
    "database-audit",
    "database-diagnostics",
    "dotnet-csharp-patterns",
    "github-actions-security-and-ci",
    "interrogate",
    "maintain-formal-verification-skill",
    "maintain-verification-skill",
    "no-comments",
    "no-prose",
    "react-nextjs-performance",
    "rust-best-practices",
    "spring-boot-java",
    "statechart",
    "tdd",
    "typescript-best-practices",
    # pillars (3)
    "automate-me",
    "poteto-help",
    "setup-pstack",
    # principles (24)
    "principle-attack-the-premise",
    "principle-boundary-discipline",
    "principle-build-the-lever",
    "principle-encode-lessons-in-structure",
    "principle-exhaust-the-design-space",
    "principle-experience-first",
    "principle-explain-the-number",
    "principle-fix-root-causes",
    "principle-foundational-thinking",
    "principle-guard-the-context-window",
    "principle-laziness-protocol",
    "principle-make-operations-idempotent",
    "principle-migrate-callers-then-delete-legacy-apis",
    "principle-minimize-reader-load",
    "principle-model-the-domain",
    "principle-never-block-on-the-human",
    "principle-outcome-oriented-execution",
    "principle-prove-it-works",
    "principle-redesign-from-first-principles",
    "principle-separate-before-serializing-shared-state",
    "principle-sequence-verifiable-units",
    "principle-subtract-before-you-add",
    "principle-test-behavior-not-implementation",
    "principle-type-system-discipline",
    # workflow-mattpocock (10)
    "bro",
    "figure-it-out",
    "git-branch-and-pull-requests",
    "how",
    "in-your-own-words",
    "poteto-mode",
    "reframe",
    "sharpen",
    "show-me-your-work",
    "why",
    # 02-media-and-video (4)
    "ffmpeg",
    "motion-graphics",
    "raster-image-workflows",
    "svg-character-animation",
    # 03-game-dev (1)
    "phaser-animations",
    # 04-cad-and-3d (1)
    "freecad-python-scripting",
    # 05-product-and-ops (3)
    "brain-dump-capture",
    "meeting-minutes",
    "product-launch-and-store-notes",
)
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
BACKTICK = re.compile(r"`([a-z0-9-]+)`")
MAX_DESCRIPTION = 1024
MAX_BODY_LINES = 500  # recommended limit; enforced for this pack's own skills only
MAX_PACK_DESCRIPTION = 1000  # pack convention (AGENTS.md); not for vendored folders, whose upstream text stays unmodified


def front_matter(text: str) -> dict[str, str] | None:
    """Top-level `key: value` pairs of the leading `---` block (nested keys are ignored on purpose)."""
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    fields: dict[str, str] = {}
    for line in parts[1].splitlines():
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if match:
            val = match.group(1)
            raw = match.group(2).strip()
            if (raw.startswith('"') and raw.endswith('"')) or (raw.startswith("'") and raw.endswith("'")):
                raw = raw[1:-1].replace('\\"', '"')
            fields[val] = raw
    return fields


PACK_DIR = pathlib.Path(__file__).resolve().parent


def skill_folders(root: pathlib.Path, scopes: set[str] | None = None) -> tuple[list[pathlib.Path], list[str]]:
    """Skill folders one to three levels below root, plus duplicate names across scopes/categories."""
    found: list[pathlib.Path] = []
    seen: set[str] = set()
    duplicates: list[str] = []

    def visit(folder: pathlib.Path, depth: int) -> None:
        for child in sorted(p for p in folder.iterdir() if p.is_dir()):
            if depth == 1 and scopes is not None and child.name not in scopes:
                continue
            if (child / "SKILL.md").is_file():
                if child.name in seen:
                    duplicates.append(child.name)
                else:
                    seen.add(child.name)
                    found.append(child)
            elif depth < 3:
                visit(child, depth + 1)

    if root.is_dir():
        visit(root, 1)
    return sorted(found, key=lambda p: p.name), duplicates


def marketplace_problems(root: pathlib.Path) -> list[str]:
    """Every skill-bearing folder in skills/ must be listed in marketplace.json, and each NN-* scope must have a plugin."""
    market = PACK_DIR / ".claude-plugin" / "marketplace.json"
    if root.resolve() != (PACK_DIR / "skills").resolve() or not market.is_file():
        return []
    plugins = json.loads(market.read_text(encoding="utf-8")).get("plugins", [])
    listed = {s for plugin in plugins for s in plugin.get("skills", [])}
    plugin_names = {plugin.get("name", "") for plugin in plugins}
    skills, _ = skill_folders(root)
    leaf_rels = sorted({f"./{s.resolve().parent.relative_to(PACK_DIR).as_posix()}" for s in skills})
    problems = [
        f"marketplace.json: category/scope `{rel}` is not listed in any plugin"
        for rel in leaf_rels
        if rel not in listed
    ]
    top_scopes = sorted(p.name for p in root.iterdir() if p.is_dir() and re.match(r"^\d{2}-", p.name))
    for scope in top_scopes:
        expected_plugin = f"dev-dbs-{scope}"
        if expected_plugin not in plugin_names:
            problems.append(f"marketplace.json: numbered scope `{scope}` has no `{expected_plugin}` plugin")
    return problems


def stored_bytes(data: bytes) -> bytes:
    """Bytes as git stores them (LF): a Windows checkout with CRLF must hash like CI. Binary files are left alone."""
    return data if b"\0" in data else data.replace(b"\r\n", b"\n")


def manifest_lines() -> list[str]:
    # Interpreter caches are generated by running a skill's scripts and are git-ignored: never hash them.
    files = sorted(
        (p for p in (PACK_DIR / "skills").rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"),
        key=lambda p: p.relative_to(PACK_DIR).as_posix().lower(),
    )
    return [f"{hashlib.sha256(stored_bytes(p.read_bytes())).hexdigest()}  {p.relative_to(PACK_DIR).as_posix()}" for p in files]


def write_manifest() -> int:
    lines = manifest_lines()
    (PACK_DIR / "MANIFEST.sha256").write_bytes(("\n".join(lines) + "\n").encode())
    print(f"MANIFEST.sha256: {len(lines)} file(s)")
    return 0


def manifest_problems(root: pathlib.Path) -> list[str]:
    """For this pack's own skills/: MANIFEST.sha256 must list exactly the files on disk with their current hashes."""
    manifest = PACK_DIR / "MANIFEST.sha256"
    if root.resolve() != (PACK_DIR / "skills").resolve() or not manifest.is_file():
        return []
    recorded = dict(reversed(line.split("  ", 1)) for line in manifest.read_text(encoding="utf-8").splitlines() if "  " in line)
    actual = dict(reversed(line.split("  ", 1)) for line in manifest_lines())
    problems = [f"MANIFEST.sha256: {name} is not listed" for name in sorted(actual.keys() - recorded.keys())]
    problems += [f"MANIFEST.sha256: {name} is listed but missing on disk" for name in sorted(recorded.keys() - actual.keys())]
    problems += [f"MANIFEST.sha256: {name} changed since the manifest was written" for name in sorted(actual.keys() & recorded.keys()) if actual[name] != recorded[name]]
    if problems:
        problems.append("MANIFEST.sha256: run `python check_skills.py --write-manifest` and commit it (files are hashed as git stores them, with LF endings, so a CRLF checkout gives the same result)")
    return problems


FOUNDATION_LOCK = PACK_DIR / "FOUNDATION.sha256"


def foundation_body_hash(skill_md: pathlib.Path) -> str:
    """Hash of a SKILL.md body (after the front matter, LF endings): the description stays the pack's to tune."""
    text = stored_bytes(skill_md.read_bytes()).decode("utf-8").lstrip("﻿")
    parts = text.split("---", 2)
    return hashlib.sha256((parts[2] if text.startswith("---") and len(parts) == 3 else text).encode("utf-8")).hexdigest()


def write_foundation_lock() -> int:
    """Re-pin the bodies of the skills already listed; run only after a deliberate sync with cursor/plugins pstack."""
    folders = {p.name: p for p in skill_folders(PACK_DIR / "skills")[0]}
    names = [line.split("  ", 1)[1] for line in FOUNDATION_LOCK.read_text(encoding="utf-8").splitlines() if "  " in line]
    lines = [f"{foundation_body_hash(folders[n] / 'SKILL.md')}  {n}" for n in names]
    FOUNDATION_LOCK.write_bytes(("\n".join(lines) + "\n").encode())
    print(f"FOUNDATION.sha256: {len(lines)} foundation skill(s)")
    return 0


def foundation_problems(root: pathlib.Path) -> list[str]:
    """For this pack's own skills/: each pstack foundation SKILL.md body must still match FOUNDATION.sha256."""
    if root.resolve() != (PACK_DIR / "skills").resolve() or not FOUNDATION_LOCK.is_file():
        return []
    folders = {p.name: p for p in skill_folders(root)[0]}
    problems = []
    for line in FOUNDATION_LOCK.read_text(encoding="utf-8").splitlines():
        if "  " not in line:
            continue
        digest, name = line.split("  ", 1)
        if name not in folders:
            problems.append(f"FOUNDATION.sha256: foundation skill `{name}` is missing")
        elif foundation_body_hash(folders[name] / "SKILL.md") != digest:
            problems.append(
                f"{name}/SKILL.md: the pstack foundation body changed; put pack additions in "
                f"{name}/references/pack-synthesis.md instead (re-pin with --write-foundation-lock only after an upstream sync)"
            )
    return problems


REDUNDANCY_SKIP_FILES = {"sources.md", "trigger-evals.md", "UPSTREAM.md"}
REDUNDANCY_MIN_CHARS = 180
REDUNDANCY_REPORT = 0.55  # shingle overlap that is worth a reviewer's attention
REDUNDANCY_FAIL = 0.90  # near-verbatim copy: fails the check


def _paragraphs(text: str) -> list[str]:
    """Prose paragraphs only: no front matter, code, tables, headings, checklists, link lists or Sources/Last verified lines."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    keep = []
    for block in re.split(r"\n\s*\n", text):
        b = block.strip()
        if len(b) < REDUNDANCY_MIN_CHARS or b.count("\n") > 12:
            continue
        if b.startswith(("|", "#", "- [ ]", "Sources:", "Last verified", "Source:")):
            continue
        if all(re.match(r"\s*[-*] \[[^\]]*\]\([^)]*\)", line) for line in b.splitlines()):
            continue
        keep.append(b)
    return keep


def _shingles(text: str, size: int = 5) -> set[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {" ".join(words[i:i + size]) for i in range(max(0, len(words) - size + 1))}


def redundancy(root: pathlib.Path) -> tuple[list[str], list[str]]:
    """Deterministic first pass of the redundancy review: (failures, findings for a reviewer).

    Finds a paragraph repeated across two skills, a reference file that restates its own SKILL.md, and two files of
    different skills that are mostly the same text. It cannot see the same rule in different words: that is the
    reviewer's job (skill-creation-workflow, references/redundancy-review.md).
    """
    skills, _ = skill_folders(root)
    items: list[tuple[str, str, set[str], str]] = []  # (skill, file, shingles, paragraph)
    for folder in skills:
        for md in sorted(folder.rglob("*.md")):
            if md.name in REDUNDANCY_SKIP_FILES:
                continue
            rel = md.relative_to(folder).as_posix()
            for paragraph in _paragraphs(md.read_text(encoding="utf-8")):
                sh = _shingles(paragraph)
                if len(sh) >= 20:
                    items.append((folder.name, rel, sh, paragraph))
    index: dict[str, set[int]] = {}
    for i, (_, _, sh, _) in enumerate(items):
        for s in sh:
            index.setdefault(s, set()).add(i)
    pairs: set[tuple[int, int]] = set()
    for ids in index.values():
        if 1 < len(ids) <= 8:
            ordered = sorted(ids)
            pairs.update((a, b) for k, a in enumerate(ordered) for b in ordered[k + 1:])
    failures: list[str] = []
    findings: list[str] = []
    for a, b in sorted(pairs):
        (sa, fa, sha, pa), (sb, fb, shb, _) = items[a], items[b]
        cross = sa != sb
        intra = sa == sb and fa != fb and "SKILL.md" in (fa, fb)
        if not (cross or intra):
            continue
        overlap = len(sha & shb) / min(len(sha), len(shb))
        if overlap < REDUNDANCY_REPORT:
            continue
        line = f"{sa}/{fa} <-> {sb}/{fb}: {overlap:.0%} of a paragraph repeated ({pa[:70].strip()!r}...)"
        (failures if overlap >= REDUNDANCY_FAIL else findings).append(line)
    return failures, findings


README_ROW = re.compile(r"^\| (\d+) \| ")


def _readme_summary(raw: str) -> str:
    return raw if len(raw) <= 135 else raw[:132].rstrip() + "..."


def readme_expected(root: pathlib.Path) -> list[str]:
    """The README catalog rows, derived from skills/: ordered by dev-dbs-all plugin directories, skills sorted by name."""
    labels: dict[str, str] = {}
    for line in (PACK_DIR / "README.md").read_text(encoding="utf-8").split("\n"):
        if README_ROW.match(line):
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            m = re.search(r"\((skills/[^)]+)/[^/]+/SKILL\.md\)", cells[2])
            if m:
                labels.setdefault(m.group(1), cells[1])
    skills, _ = skill_folders(root)
    by_parent: dict[str, list[pathlib.Path]] = {}
    for skill in skills:
        rel_parent = skill.resolve().parent.relative_to(PACK_DIR).as_posix()
        by_parent.setdefault(rel_parent, []).append(skill)
    order: list[str] = []
    market = json.loads((PACK_DIR / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    for plugin in market.get("plugins", []):
        if plugin.get("name") == "dev-dbs-all":
            order = [s.removeprefix("./") for s in plugin.get("skills", [])]
    order += [k for k in sorted(by_parent) if k not in order]
    rows: list[str] = []
    for rel_parent in order:
        for skill in sorted(by_parent.get(rel_parent, []), key=lambda p: p.name):
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            m = re.search(r'^description: "(.*)"$', text, re.M) or re.search(r"^description: (.*)$", text, re.M)
            summary = (m.group(1).replace('\\"', '"') if m else "")
            legacy_parent = rel_parent.replace("skills/01-dev/", "skills/", 1)
            label = labels.get(rel_parent, labels.get(legacy_parent, pathlib.PurePosixPath(rel_parent).name))
            rows.append(f"| {len(rows) + 1} | {label} | [`{skill.name}`]({rel_parent}/{skill.name}/SKILL.md) | {_readme_summary(summary)} |")
    return rows


def readme_problems(root: pathlib.Path) -> list[str]:
    if root.resolve() != (PACK_DIR / "skills").resolve() or not (PACK_DIR / "README.md").is_file():
        return []
    current = [l for l in (PACK_DIR / "README.md").read_text(encoding="utf-8").split("\n") if README_ROW.match(l)]
    return [] if current == readme_expected(root) else ["README.md: the catalog table does not match skills/ (run `python check_skills.py --write-readme`)"]


def write_readme() -> int:
    path = PACK_DIR / "README.md"
    lines = path.read_text(encoding="utf-8").split("\n")
    rows = readme_expected(PACK_DIR / "skills")
    first = next(i for i, l in enumerate(lines) if README_ROW.match(l))
    rest = [l for l in lines if not README_ROW.match(l)]
    rest[first:first] = rows
    path.write_bytes("\n".join(rest).encode("utf-8"))
    print(f"README.md: {len(rows)} catalog row(s)")
    return 0


def check(root: pathlib.Path) -> list[str]:
    skills, duplicates = skill_folders(root)
    if not skills:
        return [f"{root}: no skill folders (a folder with a SKILL.md) found"]
    problems = [f"{name}: skill name used by more than one folder" for name in duplicates] + marketplace_problems(root) + readme_problems(root) + manifest_problems(root) + foundation_problems(root)
    installed = {p.name for p in skills}
    for folder in skills:
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        fields = front_matter(text)
        where = f"{folder.name}/SKILL.md"
        if fields is None:
            problems.append(f"{where}: no front matter between two `---` lines")
            continue
        if fields.get("name") != folder.name:
            problems.append(f"{where}: name is {fields.get('name')!r}, the folder is {folder.name!r}")
        if not NAME.match(fields.get("name", "")):
            problems.append(f"{where}: name must be lowercase letters, digits and single hyphens")
        description = fields.get("description", "")
        if not description:
            problems.append(f"{where}: empty description")
        elif len(description) > MAX_DESCRIPTION:
            problems.append(f"{where}: description is {len(description)} characters (limit {MAX_DESCRIPTION})")
        elif (
            root.resolve() == (PACK_DIR / "skills").resolve()
            and not (folder / "UPSTREAM.md").exists()
            and len(description) > MAX_PACK_DESCRIPTION
        ):
            problems.append(f"{where}: description is {len(description)} characters (pack limit {MAX_PACK_DESCRIPTION})")
        raw_desc = re.search(r"^description:[ \t]*(.*)$", text.lstrip("﻿").split("---", 2)[1], re.M)
        if raw_desc:
            raw = raw_desc.group(1).strip()
            if raw and raw[0] not in "\"'>|" and (": " in raw or " #" in raw):
                problems.append(
                    f"{where}: unquoted description contains ': ' or ' #'; a strict YAML parser skips this skill "
                    "silently (quote the value)"
                )
        body_lines = len(text.splitlines())
        if root.resolve() == (PACK_DIR / "skills").resolve() and body_lines > MAX_BODY_LINES:
            problems.append(f"{where}: {body_lines} lines (limit {MAX_BODY_LINES}); move detail to references/")
        folder_resolved = folder.resolve()
        for md in [folder / "SKILL.md", *sorted(folder.rglob("*.md"))]:
            for target in LINK.findall(md.read_text(encoding="utf-8")):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                    continue  # a URL
                resolved = (md.parent / target).resolve()
                if not resolved.is_relative_to(folder_resolved):
                    problems.append(f"{folder.name}/{md.relative_to(folder).as_posix()}: link `{target}` escapes the skill folder")
                elif not resolved.exists():
                    problems.append(f"{folder.name}/{md.relative_to(folder).as_posix()}: link `{target}` does not resolve")
        for mention in sorted(set(BACKTICK.findall(text)) & set(PACK) - {folder.name}):
            if mention not in installed:
                problems.append(f"{where}: refers to `{mention}`, which is not installed here")
    return problems


def main(argv: list[str]) -> int:
    if argv == ["--write-manifest"]:
        return write_manifest()
    if argv == ["--write-readme"]:
        return write_readme()
    if argv == ["--write-foundation-lock"]:
        return write_foundation_lock()
    if argv and argv[0] == "--redundancy":
        root = pathlib.Path(argv[1] if len(argv) > 1 else PACK_DIR / "skills").expanduser()
        failures, findings = redundancy(root)
        for line in failures:
            print(f"  [FAIL] {line}")
        for line in findings:
            print(f"  [REVIEW] {line}")
        print(f"{'FAILED' if failures else 'OK'}: {len(failures)} near-verbatim copy(ies), {len(findings)} for the reviewer in {root}")
        return 1 if failures else 0
    if len(argv) != 1:
        print(__doc__)
        return 2
    root = pathlib.Path(argv[0]).expanduser()
    problems = check(root)
    for line in problems:
        print(f"  [FAIL] {line}")
    count = len(skill_folders(root)[0])
    print(f"{'OK' if not problems else 'FAILED'}: {count} skill(s) checked in {root}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
