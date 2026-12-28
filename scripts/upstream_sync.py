#!/usr/bin/env python3
"""Maintain pinned upstream reference mirrors and verify foundation parity.

Commands:
  python scripts/upstream_sync.py --selftest
  python scripts/upstream_sync.py sync [--only SOURCE_ID ...] [--mirror-private]
  python scripts/upstream_sync.py --check-lock
  python scripts/upstream_sync.py verify-foundation [--strict-upstream]

Standard library only (invokes git over HTTPS).
License gate: `public` sources are copied only when the LICENSE they declare is in the tree. A source without
a licence is a `submodule`: this repository records its URL and commit, never its files.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from typing import Any

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
UPSTREAM_DIR = REPO_ROOT / "upstream"
LOCK_FILE = UPSTREAM_DIR / "upstream.lock.json"
FOUNDATION_LOCK = REPO_ROOT / "archive" / "FOUNDATION.sha256"


@dataclass(frozen=True)
class SourceSpec:
    source_id: str
    url: str
    ref: str
    distribution: str  # "public" | "submodule"
    dest_rel: str
    paths: tuple[str, ...]
    license_rel: str | None
    private_mirror_slug: str | None = None
    strip_prefix: str = ""
    license_id: str = "MIT"  # what a public source must prove: a key of LICENSE_MARKS
    fork_of: str | None = None  # "owner/repo" that the fork in `url` follows


DEFAULT_SOURCES: tuple[SourceSpec, ...] = (
    SourceSpec(
        source_id="cursor-pstack",
        url="https://github.com/cursor/plugins.git",
        ref="main",
        distribution="public",
        dest_rel="upstream/pstack",
        paths=("pstack/LICENSE", "pstack/README.md", "pstack/skills"),
        license_rel="pstack/LICENSE",
        strip_prefix="pstack/",
    ),
    SourceSpec(
        source_id="dietrichgebert-ponytail",
        url="https://github.com/dietrichgebert/ponytail.git",
        ref="main",
        distribution="public",
        dest_rel="upstream/ponytail",
        paths=("LICENSE", "README.md", "skills", "benchmarks", "docs", "scripts"),
        license_rel="LICENSE",
    ),
    SourceSpec(
        source_id="mattpocock-skills",
        url="https://github.com/mattpocock/skills.git",
        ref="main",
        distribution="public",
        dest_rel="upstream/mattpocock-skills",
        paths=("LICENSE", "README.md", "SCOPE.md", "skills"),
        license_rel="LICENSE",
    ),
    SourceSpec(
        source_id="affaan-m-ecc",
        url="https://github.com/affaan-m/ECC.git",
        ref="v2.2.3",
        distribution="public",
        dest_rel="upstream/ecc",
        paths=("LICENSE", "README.md", "skills"),
        license_rel="LICENSE",
    ),
    SourceSpec(
        source_id="marina-wyss-evaluating-ai-systems",
        url="https://github.com/Kitsune-27295/evaluating-ai-systems.git",
        fork_of="MarinaWyss/evaluating-ai-systems",
        ref="main",
        distribution="submodule",
        dest_rel="upstream/evaluating-ai-systems",
        paths=(),
        license_rel=None,
        private_mirror_slug="Kitsune-27295/evaluating-ai-systems-mirror",
    ),
    SourceSpec(
        source_id="ink-q-agy-fast",
        url="https://github.com/INK-Q/agy-fast.git",
        ref="v0.4.0",
        distribution="public",
        dest_rel="upstream/agy-fast",
        paths=(".",),
        license_rel="LICENSE",
    ),
    SourceSpec(
        source_id="obra-superpowers",
        url="https://github.com/obra/superpowers.git",
        ref="main",
        distribution="public",
        dest_rel="upstream/superpowers",
        paths=(
            "LICENSE", "README.md", "RELEASE-NOTES.md", "AGENTS.md", "GEMINI.md", "package.json", "gemini-extension.json",
            "index.js", "skills", "docs", "hooks", "scripts", "tests", ".agents", ".antigravity-plugin", ".claude-plugin",
            ".codex-plugin", ".cursor-plugin", ".devin-plugin", ".hermes-plugin", ".kimi-plugin", ".muse-plugin",
            ".opencode", ".pi",
        ),
        license_rel="LICENSE",
    ),
    SourceSpec(
        source_id="chromedevtools-mcp",
        url="https://github.com/ChromeDevTools/chrome-devtools-mcp.git",
        ref="main",
        distribution="public",
        dest_rel="upstream/chrome-devtools-mcp",
        paths=(
            "LICENSE", "README.md", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md", "package.json", "server.json",
            "mcp.json", "plugin.json", "gemini-extension.json", "skills", "docs", "src", "scripts", ".claude-plugin",
        ),
        license_rel="LICENSE",
        license_id="BSD-3-Clause",
    ),
    SourceSpec(
        source_id="microsoft-markitdown",
        url="https://github.com/microsoft/markitdown.git",
        ref="main",
        distribution="public",
        dest_rel="upstream/markitdown",
        # tests/ holds binary documents of unclear licence: left out.
        paths=(
            "LICENSE", "README.md", "SECURITY.md",
            "packages/markitdown/README.md", "packages/markitdown/pyproject.toml", "packages/markitdown/src",
            "packages/markitdown-mcp/README.md", "packages/markitdown-mcp/pyproject.toml", "packages/markitdown-mcp/src",
            "packages/markitdown-mcp/Dockerfile",
            "packages/markitdown-ocr/README.md", "packages/markitdown-ocr/pyproject.toml", "packages/markitdown-ocr/src",
            "packages/markitdown-sample-plugin/README.md", "packages/markitdown-sample-plugin/pyproject.toml",
            "packages/markitdown-sample-plugin/src",
        ),
        license_rel="LICENSE",
    ),
)


def _stored_bytes(data: bytes) -> bytes:
    return data if b"\0" in data else data.replace(b"\r\n", b"\n")


def _tree_digest(folder: pathlib.Path) -> tuple[int, str]:
    files = sorted(
        (p for p in folder.rglob("*") if p.is_file() and ".git" not in p.parts),
        key=lambda p: p.relative_to(folder).as_posix().lower(),
    )
    h = hashlib.sha256()
    for p in files:
        rel = p.relative_to(folder).as_posix()
        digest = hashlib.sha256(_stored_bytes(p.read_bytes())).hexdigest()
        h.update(f"{digest}  {rel}\n".encode("utf-8"))
    return len(files), h.hexdigest()


def _assert_safe_dest(repo_root: pathlib.Path, spec: SourceSpec) -> pathlib.Path:
    dest = (repo_root / spec.dest_rel).resolve()
    root_resolved = repo_root.resolve()
    if not dest.is_relative_to(root_resolved) or dest == root_resolved:
        raise PermissionError(f"Unsafe destination outside repo root: {spec.dest_rel}")
    if spec.distribution not in ("public", "submodule"):
        raise ValueError(f"Unknown distribution mode: {spec.distribution}")
    if not dest.is_relative_to((repo_root / "upstream").resolve()):
        raise PermissionError(f"Mirror must live inside upstream/: {spec.dest_rel}")
    return dest


# Phrases that must all appear (comment markers and line breaks ignored) for a licence to count as declared.
LICENSE_MARKS = {
    "MIT": ("MIT License",),
    "BSD-3-Clause": ("Redistribution and use in source and binary forms", "Neither the name of"),
}


def _verify_license(src_root: pathlib.Path, spec: SourceSpec) -> None:
    if spec.distribution != "public":
        return
    if not spec.license_rel:
        raise PermissionError(f"Source '{spec.source_id}' is marked public but declares no license_rel")
    lic_raw = src_root / spec.license_rel
    if lic_raw.is_symlink():
        raise PermissionError(f"Refusing public mirror '{spec.source_id}': symlinked LICENSE at {spec.license_rel}")
    lic = lic_raw.resolve()
    if not lic.is_relative_to(src_root.resolve()) or not lic.is_file():
        raise PermissionError(f"Refusing public mirror '{spec.source_id}': missing LICENSE file at {spec.license_rel}")
    text = " ".join(lic.read_text(encoding="utf-8", errors="replace").replace("//", " ").split())
    marks = LICENSE_MARKS.get(spec.license_id)
    mit_grant = spec.license_id == "MIT" and "Permission is hereby granted, free of charge" in text
    if marks is None or not (mit_grant or all(mark in text for mark in marks)):
        raise PermissionError(
            f"Refusing public mirror '{spec.source_id}': LICENSE at {spec.license_rel} is not verified {spec.license_id}"
        )


def _copy_selected(src_root: pathlib.Path, dest: pathlib.Path, paths: tuple[str, ...], strip_prefix: str = "") -> int:
    src_resolved = src_root.resolve()
    copied = 0
    with tempfile.TemporaryDirectory(prefix="upstream-stage-") as stage_tmp:
        stage_dest = pathlib.Path(stage_tmp) / "out"
        stage_dest.mkdir(parents=True, exist_ok=True)
        for rel in paths:
            raw_cand = src_root / rel
            if raw_cand.is_symlink():
                raise PermissionError(f"Symlink blocked in upstream source: {rel}")
            cand = raw_cand.resolve()
            if cand != src_resolved and not cand.is_relative_to(src_resolved):
                raise PermissionError(f"Path traversal in source paths: {rel}")
            if not cand.exists():
                continue
            if cand.is_file():
                rel_out = rel[len(strip_prefix):] if strip_prefix and rel.startswith(strip_prefix) else rel
                out_path = stage_dest / (cand.name if rel == "." else rel_out)
                out_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(cand, out_path)
                copied += 1
                continue

            for cur_root, dirnames, filenames in os.walk(cand, followlinks=False):
                cur = pathlib.Path(cur_root)
                dirnames[:] = sorted(d for d in dirnames if d != ".git" and not (cur / d).is_symlink())
                for fn in sorted(filenames):
                    fp = cur / fn
                    if fp.is_symlink():
                        raise PermissionError(f"Symlink blocked in upstream source: {fp}")
                    rel_from_src = fp.relative_to(src_resolved).as_posix()
                    rel_out = (
                        rel_from_src[len(strip_prefix):]
                        if strip_prefix and rel_from_src.startswith(strip_prefix)
                        else rel_from_src
                    )
                    out_file = stage_dest / rel_out
                    out_file.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(fp, out_file)
                    copied += 1
        if dest.exists():
            shutil.rmtree(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(stage_dest, dest)
    return copied


def _clone_upstream(spec: SourceSpec, stage_dir: pathlib.Path) -> tuple[str, str]:
    # Pin LF line endings inside staging clones so Windows checkouts match .gitattributes (`* text=auto eol=lf`).
    cmd = ["git", "clone", "-c", "core.autocrlf=false", "-c", "core.eol=lf", "--depth", "1", "--branch", spec.ref]
    need_sparse = spec.paths != (".",)
    if need_sparse:
        cmd.extend(["--filter=blob:none", "--sparse"])
    cmd.extend([spec.url, str(stage_dir)])
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"git clone failed for {spec.url}: {(r.stderr or r.stdout).strip()}")
    if need_sparse:
        r2 = subprocess.run(
            ["git", "-C", str(stage_dir), "sparse-checkout", "set", "--no-cone", *spec.paths],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if r2.returncode != 0:
            raise RuntimeError(f"git sparse-checkout failed for {spec.source_id}: {(r2.stderr or r2.stdout).strip()}")
    sha = subprocess.check_output(
        ["git", "-C", str(stage_dir), "rev-parse", "HEAD"], text=True, encoding="utf-8", errors="replace"
    ).strip()
    date = subprocess.check_output(
        ["git", "-C", str(stage_dir), "log", "-1", "--format=%cI"], text=True, encoding="utf-8", errors="replace"
    ).strip()
    return sha, date


def _assert_private_mirror_meta(meta: dict[str, Any], source_id: str, slug: str) -> None:
    if meta.get("private") is not True:
        raise PermissionError(
            f"Refusing to push unlicensed source '{source_id}' to non-private repo '{slug}'"
        )


def _sync_private_mirror(spec: SourceSpec, stage_bare: pathlib.Path) -> None:
    if not spec.private_mirror_slug:
        return
    meta_raw = subprocess.run(
        ["gh", "api", f"repos/{spec.private_mirror_slug}", "--jq", "{private: .private}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if meta_raw.returncode != 0:
        raise RuntimeError(f"Cannot inspect private mirror '{spec.private_mirror_slug}': {meta_raw.stderr.strip()}")
    meta = json.loads(meta_raw.stdout)
    _assert_private_mirror_meta(meta, spec.source_id, spec.private_mirror_slug)
    r_clone = subprocess.run(
        ["git", "clone", "--bare", spec.url, str(stage_bare)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if r_clone.returncode != 0:
        raise RuntimeError(f"git clone --bare failed for {spec.url}: {(r_clone.stderr or r_clone.stdout).strip()}")
    target_url = f"https://github.com/{spec.private_mirror_slug}.git"
    for push_flag in ("--all", "--tags"):
        r_push = subprocess.run(
            ["git", "-C", str(stage_bare), "push", push_flag, target_url],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if r_push.returncode != 0:
            raise RuntimeError(f"git push {push_flag} failed for {target_url}: {(r_push.stderr or r_push.stdout).strip()}")


def _git(repo: pathlib.Path, *args: str) -> str:
    run = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if run.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed in {repo}: {(run.stderr or run.stdout).strip()}")
    return run.stdout.strip()


def _refresh_fork(fork_slug: str, source_slug: str, run: Any = subprocess.run) -> None:
    """A fork does not follow its source by itself. It outlives a deleted source, so failing here is not fatal."""
    result = run(["gh", "repo", "sync", fork_slug, "--source", source_slug], capture_output=True, text=True,
                 encoding="utf-8", errors="replace")
    if result.returncode != 0:
        print(f"  [WARN] could not refresh {fork_slug} from {source_slug}: {(result.stderr or result.stdout).strip()}",
              file=sys.stderr)


def _sync_submodule(repo_root: pathlib.Path, spec: SourceSpec) -> tuple[str, str]:
    """Point the submodule at the tip of `spec.ref` and stage the pointer. Returns (commit, committed_at)."""
    path = spec.dest_rel
    key = f"submodule.{path}"
    if not _git(repo_root, "ls-files", "-s", "--", path).startswith("160000 "):
        _git(repo_root, "submodule", "add", "--force", "--name", path, "-b", spec.ref, "--", spec.url, path)
    # `none` keeps recursive clones (npm runs one for git installs) from fetching it, or failing if it disappears.
    _git(repo_root, "config", "-f", ".gitmodules", f"{key}.update", "none")
    _git(repo_root, "config", "-f", ".gitmodules", f"{key}.url", spec.url)
    _git(repo_root, "submodule", "sync", "--", path)
    _git(repo_root, "submodule", "update", "--init", "--checkout", "--remote", "--", path)
    _git(repo_root, "add", ".gitmodules", path)
    mirror = repo_root / path
    return _git(mirror, "rev-parse", "HEAD"), _git(mirror, "log", "-1", "--format=%cI")


def sync_sources(
    repo_root: pathlib.Path,
    sources: tuple[SourceSpec, ...] = DEFAULT_SOURCES,
    mirror_private: bool = False,
    only: tuple[str, ...] = (),
) -> dict[str, Any]:
    existing: dict[str, Any] = {}
    lock_path = repo_root / "upstream" / "upstream.lock.json"
    if lock_path.is_file():
        existing = json.loads(lock_path.read_text(encoding="utf-8")).get("sources", {})

    unknown = set(only) - {spec.source_id for spec in sources}
    if unknown:
        raise ValueError(f"Unknown source id(s): {', '.join(sorted(unknown))}")
    # A partial sync keeps what the lock already says about the sources it does not touch.
    results: dict[str, Any] = dict(existing) if only else {}
    if only:
        sources = tuple(spec for spec in sources if spec.source_id in only)
    with tempfile.TemporaryDirectory(prefix="upstream-sync-") as tmp:
        tmp_root = pathlib.Path(tmp)
        for spec in sources:
            dest = _assert_safe_dest(repo_root, spec)
            stage = tmp_root / spec.source_id
            if spec.distribution == "submodule":
                if mirror_private and spec.fork_of:
                    _refresh_fork(spec.url.removeprefix("https://github.com/").removesuffix(".git"), spec.fork_of)
                sha, committed_at = _sync_submodule(repo_root, spec)
            else:
                sha, committed_at = _clone_upstream(spec, stage)
                _verify_license(stage, spec)
                _copy_selected(stage, dest, spec.paths, strip_prefix=spec.strip_prefix)
            entry: dict[str, Any] = {
                "url": spec.url,
                "ref": spec.ref,
                "distribution": spec.distribution,
                "commit": sha,
                "committed_at": committed_at,
                "dest": spec.dest_rel,
            }
            if spec.distribution == "public":
                entry["file_count"], entry["tree_sha256"] = _tree_digest(dest)
            else:
                if mirror_private and spec.private_mirror_slug:
                    _sync_private_mirror(spec, tmp_root / f"{spec.source_id}-bare.git")
                if spec.private_mirror_slug:
                    entry["private_mirror"] = spec.private_mirror_slug
                entry["local_note"] = "No licence: a submodule pointer only, no file of it is committed here"
            results[spec.source_id] = entry

    lock_data = {
        "schema_version": 1,
        "sources": dict(sorted(results.items())),
    }
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_path.write_bytes((json.dumps(lock_data, indent=2) + "\n").encode("utf-8"))
    return lock_data


def check_lock(repo_root: pathlib.Path) -> list[str]:
    lock_path = repo_root / "upstream" / "upstream.lock.json"
    if not lock_path.is_file():
        return ["upstream/upstream.lock.json is missing"]
    data = json.loads(lock_path.read_text(encoding="utf-8"))
    problems: list[str] = []
    repo_resolved = repo_root.resolve()
    for sid, entry in data.get("sources", {}).items():
        dest_rel = str(entry.get("dest") or "").strip()
        if not dest_rel:
            problems.append(f"{sid}: empty 'dest' in upstream/upstream.lock.json")
            continue
        dest = (repo_root / dest_rel).resolve()
        if not dest.is_relative_to(repo_resolved) or dest == repo_resolved:
            problems.append(f"{sid}: unsafe 'dest' outside repository root: {dest_rel!r}")
            continue
        if entry.get("distribution") != "public":
            staged = _git(repo_root, "ls-files", "-s", "--", dest_rel).splitlines()
            if len(staged) != 1 or not staged[0].startswith("160000 "):
                problems.append(f"{sid}: '{dest_rel}' must be a submodule pointer; its files may not be committed here")
                continue
            if staged[0].split()[1] != entry.get("commit"):
                problems.append(f"{sid}: submodule '{dest_rel}' and upstream.lock.json name different commits")
            key = f"submodule.{dest_rel}.update"
            run = subprocess.run(["git", "-C", str(repo_root), "config", "-f", ".gitmodules", key], capture_output=True, text=True)
            if run.stdout.strip() != "none":
                problems.append(f"{sid}: .gitmodules must set update = none for '{dest_rel}'")
            address = subprocess.run(["git", "-C", str(repo_root), "config", "-f", ".gitmodules",
                                      f"submodule.{dest_rel}.url"], capture_output=True, text=True).stdout.strip()
            if address != entry.get("url"):
                problems.append(f"{sid}: .gitmodules and upstream.lock.json name different addresses")
            continue
        if not dest.is_dir():
            problems.append(f"{sid}: directory '{dest_rel}' is missing")
            continue
        count, digest = _tree_digest(dest)
        if count != entry.get("file_count") or digest != entry.get("tree_sha256"):
            problems.append(
                f"{sid}: upstream mirror '{dest_rel}' drifted from upstream/upstream.lock.json "
                "(run `python scripts/upstream_sync.py sync --public-only` cleanly)"
            )
    return problems


def _body(text: str) -> str:
    clean = text.replace("\r\n", "\n").lstrip("\ufeff")
    m = re.match(r"^---\n.*?\n---(?=\n|$)", clean, re.S)
    return clean[m.end() :] if m else clean


def _normalize_pstack_upstream_body(text: str) -> str:
    """Apply the documented mechanical link transforms used when Dev.-DBs-Skills imported pstack."""
    b = _body(text)
    b = b.replace("../../docs/", "references/docs/")
    return b


def verify_foundation(repo_root: pathlib.Path, strict_upstream: bool = False) -> tuple[list[str], dict[str, Any]]:
    skills_root = repo_root / "archive" / "skills"
    pstack_skills = repo_root / "upstream" / "pstack" / "skills"
    found_lock = repo_root / "archive" / "FOUNDATION.sha256"
    issues: list[str] = []
    if not pstack_skills.is_dir():
        return [f"Missing upstream/pstack/skills under {repo_root}"], {}
    if not found_lock.is_file():
        return [f"Missing archive/FOUNDATION.sha256 under {repo_root}"], {}

    pinned = {}
    for line in found_lock.read_text(encoding="utf-8").splitlines():
        if "  " in line:
            digest, name = line.split("  ", 1)
            pinned[name] = digest

    pack_map = {p.parent.name: p for p in skills_root.rglob("SKILL.md")}
    identical_raw = 0
    mechanically_adapted = 0
    upstream_changed: list[str] = []
    upstream_missing: list[str] = []

    for name, expected_hash in sorted(pinned.items()):
        pack_md = pack_map.get(name)
        if not pack_md:
            issues.append(f"Missing foundation skill in archive/skills/: {name}")
            continue
        pack_body = _body(pack_md.read_text(encoding="utf-8"))
        actual_hash = hashlib.sha256(pack_body.encode("utf-8")).hexdigest()
        if actual_hash != expected_hash:
            issues.append(f"{name}/SKILL.md drifted from FOUNDATION.sha256")

        up_md = pstack_skills / name / "SKILL.md"
        if not up_md.is_file():
            upstream_missing.append(name)
            continue
        up_body = _body(up_md.read_text(encoding="utf-8"))
        pack_without_synth = re.sub(
            r"\n+## Pack References\n(?:- [^\n]+\n?)+",
            "",
            pack_body,
        ).strip()
        up_norm = _normalize_pstack_upstream_body(up_md.read_text(encoding="utf-8")).strip()
        if pack_without_synth == up_norm:
            identical_raw += 1
        elif hashlib.sha256(up_body.encode("utf-8")).hexdigest() != expected_hash:
            # Strip markdown backtick/link diffs if only intra-pack skill/playbook link formatting differs
            up_links_to_backticks = re.sub(r"\[`(/[^`]+)`\]\(\.\./[^/]+/SKILL\.md\)", r"`\1`", up_norm)
            up_links_to_backticks = re.sub(r"\[([a-z0-9-]+)\]\(\.\./\1/SKILL\.md\)", r"`\1`", up_links_to_backticks)
            up_links_to_plain = re.sub(r"\[([^\]]+)\]\(\.\./[^)]+\.md\)", r"\1", up_links_to_backticks)
            if pack_without_synth == up_links_to_backticks or pack_without_synth == up_links_to_plain:
                mechanically_adapted += 1
            else:
                upstream_changed.append(name)
                if strict_upstream:
                    issues.append(f"Upstream pstack/{name}/SKILL.md changed vs local pack body")

    new_upstream = sorted(
        p.parent.name
        for p in pstack_skills.glob("*/SKILL.md")
        if p.parent.name not in pinned
    )

    summary = {
        "foundation_skills_checked": len(pinned),
        "exact_match_after_pack_synthesis_strip": identical_raw + mechanically_adapted,
        "upstream_evolved_skills": upstream_changed,
        "upstream_missing_skills": upstream_missing,
        "new_upstream_pstack_skills": new_upstream,
        "ponytail_upstream_skills": sorted(
            p.parent.name for p in (repo_root / "upstream" / "ponytail" / "skills").glob("*/SKILL.md")
        ) if (repo_root / "upstream" / "ponytail" / "skills").is_dir() else [],
        "mattpocock_upstream_skills": sorted(
            p.parent.name for p in (repo_root / "upstream" / "mattpocock-skills" / "skills").rglob("SKILL.md")
        ) if (repo_root / "upstream" / "mattpocock-skills" / "skills").is_dir() else [],
    }
    return issues, summary


def selftest() -> int:
    with tempfile.TemporaryDirectory(prefix="upstream-selftest-") as tmp:
        root = pathlib.Path(tmp)
        src_no_lic = root / "src_no_lic"
        src_no_lic.mkdir()
        (src_no_lic / "SKILL.md").write_text("hi\n", encoding="utf-8")
        pub_missing_lic = SourceSpec("bad-pub", "https://example.invalid/x.git", "main", "public", "upstream/bad", (".",), "LICENSE")
        try:
            _verify_license(src_no_lic, pub_missing_lic)
        except PermissionError:
            pass
        else:
            raise AssertionError("Expected PermissionError when LICENSE file missing")

        # The licence gate holds each source to the licence it declares.
        src_bsd = root / "src_bsd"
        src_bsd.mkdir()
        (src_bsd / "LICENSE").write_text(
            "// Redistribution and use in source and binary forms, with or without\n// modification, are permitted\n"
            "// Neither the name of X nor the names of its contributors may be used to endorse\n", encoding="utf-8")
        _verify_license(src_bsd, SourceSpec("bsd", "x", "main", "public", "upstream/bsd", (".",), "LICENSE", license_id="BSD-3-Clause"))
        try:
            _verify_license(src_bsd, SourceSpec("bsd", "x", "main", "public", "upstream/bsd", (".",), "LICENSE"))
        except PermissionError:
            pass
        else:
            raise AssertionError("Expected PermissionError when the declared licence is not the one in the file")

        # Syncing one source keeps the lock entries of the others.
        origin = root / "origin"
        origin.mkdir()
        git = ["git", "-C", str(origin), "-c", "user.email=t@example.com", "-c", "user.name=t"]
        subprocess.run(["git", "init", "-q", "-b", "main", str(origin)], check=True)
        (origin / "LICENSE").write_text("MIT License\n", encoding="utf-8")
        subprocess.run([*git, "add", "LICENSE"], check=True)
        subprocess.run([*git, "commit", "-qm", "one"], check=True)
        specs = tuple(SourceSpec(n, str(origin), "main", "public", f"upstream/{n}", (".",), "LICENSE") for n in ("one", "two"))
        sync_sources(root, specs)
        lock = sync_sources(root, specs, only=("two",))
        assert sorted(lock["sources"]) == ["one", "two"], lock["sources"].keys()
        try:
            sync_sources(root, specs, only=("nope",))
        except ValueError:
            pass
        else:
            raise AssertionError("Expected ValueError for an unknown --only source")

        # An unlicensed source is a submodule pointer: none of its files is ever committed here.
        os.environ["GIT_ALLOW_PROTOCOL"] = "file"
        author, host = root / "author", root / "host"
        def run(repo, *args):
            return subprocess.run(["git", "-C", str(repo), "-c", "user.email=t@example.com", "-c", "user.name=t", *args],
                                  check=True, capture_output=True, text=True).stdout
        for repo in (author, host):
            repo.mkdir()
            subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
        (author / "secret.py").write_text("one\n", encoding="utf-8")
        run(author, "add", "secret.py"); run(author, "commit", "-qm", "one")
        spec = SourceSpec("closed", author.as_uri(), "main", "submodule", "upstream/closed", (), None)
        first = sync_sources(host, (spec,))["sources"]["closed"]["commit"]
        assert run(host, "ls-files", "-s", "upstream/closed").split()[:2] == ["160000", first]
        assert run(host, "config", "-f", ".gitmodules", "submodule.upstream/closed.update").strip() == "none"
        assert (host / "upstream" / "closed" / "secret.py").is_file() and not check_lock(host)
        (author / "secret.py").write_text("two\n", encoding="utf-8")
        run(author, "commit", "-qam", "two")
        assert sync_sources(host, (spec,))["sources"]["closed"]["commit"] != first and not check_lock(host)
        # Moving a submodule to another address (a fork) reaches the existing checkout too.
        fork = root / "fork"
        subprocess.run(["git", "clone", "-q", str(author), str(fork)], check=True)
        moved = SourceSpec("closed", fork.as_uri(), "main", "submodule", "upstream/closed", (), None)
        sync_sources(host, (moved,))
        assert run(host, "config", "-f", ".gitmodules", "submodule.upstream/closed.url").strip() == fork.as_uri()
        assert run(host / "upstream" / "closed", "remote", "get-url", "origin").strip() == fork.as_uri()
        run(host, "config", "-f", ".gitmodules", "submodule.upstream/closed.url", author.as_uri())
        assert any("different addresses" in problem for problem in check_lock(host))
        run(host, "config", "-f", ".gitmodules", "submodule.upstream/closed.url", fork.as_uri())

        # A fork that can no longer be refreshed (the original is gone) is a warning, not a failed sync.
        calls = []
        def gone(command, **_):
            calls.append(command)
            return subprocess.CompletedProcess(command, 1, "", "not found")
        _refresh_fork("me/copy", "them/original", run=gone)
        assert calls == [["gh", "repo", "sync", "me/copy", "--source", "them/original"]]

        run(host, "config", "-f", ".gitmodules", "submodule.upstream/closed.update", "checkout")
        assert any("update = none" in problem for problem in check_lock(host))
        run(host, "update-index", "--force-remove", "upstream/closed")
        shutil.rmtree(host / "upstream" / "closed", onerror=lambda f, path, _: (os.chmod(path, 0o700), f(path)))
        (host / "upstream" / "closed").mkdir(parents=True)
        (host / "upstream" / "closed" / "secret.py").write_text("copied\n", encoding="utf-8")
        run(host, "add", "upstream/closed/secret.py")
        assert any("submodule pointer" in problem for problem in check_lock(host))

        # Verify foundation parity checker catches body drift cleanly
        (root / "archive" / "skills" / "arch" / "demo").mkdir(parents=True)
        body = "\n\n# Demo\n\nKeep behavior.\n"
        skill_text = '---\nname: demo\ndescription: "Demo."\n---' + body
        (root / "archive" / "skills" / "arch" / "demo" / "SKILL.md").write_text(skill_text, encoding="utf-8", newline="\n")
        (root / "upstream" / "pstack" / "skills" / "demo").mkdir(parents=True)
        (root / "upstream" / "pstack" / "skills" / "demo" / "SKILL.md").write_text(skill_text, encoding="utf-8", newline="\n")
        h = hashlib.sha256(body.encode("utf-8")).hexdigest()
        (root / "archive" / "FOUNDATION.sha256").write_text(f"{h}  demo\n", encoding="utf-8", newline="\n")
        issues, info = verify_foundation(root)
        assert not issues and info["foundation_skills_checked"] == 1
        (root / "archive" / "skills" / "arch" / "demo" / "SKILL.md").write_text(skill_text + "DRIFT\n", encoding="utf-8")
        drift_issues, _ = verify_foundation(root)
        assert any("drifted" in msg for msg in drift_issues)

        try:
            _assert_private_mirror_meta({"private": False}, "bad-eval", "org/public-repo")
        except PermissionError:
            pass
        else:
            raise AssertionError("Expected PermissionError for non-private mirror target")
        _assert_private_mirror_meta({"private": True}, "good-eval", "org/private-repo")
    print("upstream_sync --selftest: OK")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd")
    parser.add_argument("--selftest", action="store_true", help="Run built-in safety and drift tests")
    parser.add_argument("--check-lock", action="store_true", help="Verify upstream/ mirrors match upstream.lock.json")

    sync_p = sub.add_parser("sync", help="Fetch the latest upstream commits into upstream/")
    sync_p.add_argument("--only", action="append", default=[], metavar="SOURCE_ID", help="Sync just these sources")
    sync_p.add_argument("--mirror-private", action="store_true", help="With a token: refresh forks and push unlicensed sources to their private GitHub mirror")

    vf_p = sub.add_parser("verify-foundation", help="Check archive/skills/ against archive/FOUNDATION.sha256 and upstream mirrors")
    vf_p.add_argument("--strict-upstream", action="store_true", help="Exit 1 if upstream pstack skill text differs from pinned pack body")

    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.check_lock:
        probs = check_lock(REPO_ROOT)
        for p in probs:
            print(f"  [FAIL] {p}", file=sys.stderr)
        print("OK: upstream lock matches disk" if not probs else f"FAILED: {len(probs)} issue(s)")
        return 1 if probs else 0
    if args.cmd == "sync":
        data = sync_sources(REPO_ROOT, mirror_private=bool(args.mirror_private), only=tuple(args.only))
        print(json.dumps({k: {"commit": v["commit"], "dest": v["dest"], "distribution": v["distribution"]} for k, v in data["sources"].items()}, indent=2))
        return 0
    if args.cmd == "verify-foundation":
        probs, summary = verify_foundation(REPO_ROOT, strict_upstream=bool(args.strict_upstream))
        print(json.dumps(summary, indent=2))
        for p in probs:
            print(f"  [FAIL] {p}", file=sys.stderr)
        return 1 if probs else 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
