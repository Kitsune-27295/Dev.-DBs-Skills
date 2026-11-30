#!/usr/bin/env python3
"""Scan files or folders for personal home paths and credential-shaped tokens, and never print what matched.

    python -I scripts/secret_path_scan.py PATH [PATH ...] [--json] [--fail-on high|medium|low] [--max-bytes N]

Use it as the last gate before a spec, ledger, report or capture leaves the machine, and on a build you are about to
ship. Each finding carries a rule id, severity, file, line and offset only: the matched bytes are never echoed, so the
scan output itself is safe to paste. Symbolic links are skipped, `.git` folders are skipped, files above --max-bytes
(default 5 MiB) are listed as skipped, not read.

Severity: high = a provider-shaped token or private key block; medium = a personal home path; low = a quoted
`key = "..."` style assignment (a lead for review, many false positives). Placeholder user names (`user`, `you`,
`example`, `<user>`) are ignored.

Exit codes: 0 nothing at or above --fail-on (default low: any finding fails); 1 findings; 2 usage error.
Importable: RULES, TOKEN_RULES, HOME_RULES and scan_bytes(data) are reused by exposure_checks.py.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys

sys.dont_write_bytecode = True

SEVERITY = {"low": 1, "medium": 2, "high": 3}
PLACEHOLDERS = {b"user", b"username", b"you", b"example", b"yourname", b"runner", b"public", b"default", b"shared", b"name"}
PRIVATE_KEY_WORDS = b"(?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?"

# (rule id, severity, compiled pattern). Order matters: an earlier rule claims a span, later rules skip it.
TOKEN_RULES = [
    ("TOKEN-PRIVATE-KEY-BLOCK", "high", re.compile(rb"-----BEGIN " + PRIVATE_KEY_WORDS + rb"PRIVATE KEY-----")),
    ("TOKEN-ANTHROPIC-KEY", "high", re.compile(rb"\bsk-ant-[A-Za-z0-9_-]{20,}")),
    ("TOKEN-OPENAI-KEY", "high", re.compile(rb"\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}")),
    ("TOKEN-AWS-ACCESS-KEY-ID", "high", re.compile(rb"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("TOKEN-GITHUB", "high", re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{50,})")),
    ("TOKEN-SLACK", "high", re.compile(rb"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("TOKEN-GOOGLE-API-KEY", "high", re.compile(rb"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("TOKEN-STRIPE-LIVE", "high", re.compile(rb"\b[sr]k_live_[0-9A-Za-z]{20,}")),
    ("TOKEN-JWT", "high", re.compile(rb"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("ASSIGNMENT-SECRET-LITERAL", "low", re.compile(rb"(?i)\b(?:api[_-]?key|secret|passwd|password|token)\b[\"']?\s*[:=]\s*[\"'][^\"'\s]{12,}[\"']")),
]
HOME_RULES = [
    ("PATH-HOME-WINDOWS", "medium", re.compile(rb"[A-Za-z]:[\\/]+Users[\\/]+([^\\/\s\"'<>|:*?\x00]{1,64})")),
    ("PATH-HOME-POSIX", "medium", re.compile(rb"(?<![A-Za-z0-9_.-])/(?:home|Users)/([A-Za-z0-9._-]{1,64})")),
]
RULES = TOKEN_RULES + HOME_RULES


def scan_bytes(data: bytes, rules=RULES) -> list[dict]:
    """Findings in a byte string: rule, severity, offset, length. The matched text is not returned."""
    findings: list[dict] = []
    claimed: list[tuple[int, int]] = []
    for rule_id, severity, pattern in rules:
        for match in pattern.finditer(data):
            if rule_id.startswith("PATH-") and match.group(1).lower() in PLACEHOLDERS:
                continue
            start, end = match.span()
            if any(start < b and a < end for a, b in claimed):
                continue
            claimed.append((start, end))
            findings.append({"rule": rule_id, "severity": severity, "offset": start, "length": end - start})
    findings.sort(key=lambda f: f["offset"])
    return findings


def iter_files(paths: list[pathlib.Path]):
    for root in paths:
        if root.is_symlink():
            continue
        if root.is_file():
            yield root
        elif root.is_dir():
            for current, dirs, files in os.walk(root, followlinks=False):
                dirs[:] = sorted(d for d in dirs if d != ".git" and not os.path.islink(os.path.join(current, d)))
                for name in sorted(files):
                    candidate = pathlib.Path(current, name)
                    if not candidate.is_symlink():
                        yield candidate


def scan_paths(paths: list[pathlib.Path], max_bytes: int) -> dict:
    findings: list[dict] = []
    skipped: list[dict] = []
    scanned = 0
    roots = [p.resolve() for p in paths]
    for file in iter_files(paths):
        try:
            size = file.stat().st_size
        except OSError:
            skipped.append({"file": file.name, "reason": "unreadable"})
            continue
        label = file.name
        for root in roots:
            try:
                label = file.resolve().relative_to(root if root.is_dir() else root.parent).as_posix()
                break
            except ValueError:
                continue
        if size > max_bytes:
            skipped.append({"file": label, "reason": f"larger than {max_bytes} bytes"})
            continue
        try:
            data = file.read_bytes()
        except OSError:
            skipped.append({"file": label, "reason": "unreadable"})
            continue
        scanned += 1
        for item in scan_bytes(data):
            item["file"] = label
            item["line"] = data.count(b"\n", 0, item["offset"]) + 1
            findings.append(item)
    return {
        "tool": "secret_path_scan",
        "files_scanned": scanned,
        "files_skipped": skipped,
        "findings": findings,
        "note": "matched bytes are never printed; rule id, file, line and offset only",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Find home paths and token-shaped strings without echoing them.")
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-on", choices=sorted(SEVERITY), default="low")
    parser.add_argument("--max-bytes", type=int, default=5 * 1024 * 1024)
    args = parser.parse_args(argv)
    targets = [pathlib.Path(p) for p in args.paths]
    missing = [str(p) for p in targets if not p.exists()]
    if missing:
        print(f"secret_path_scan: no such path: {missing[0]}", file=sys.stderr)
        return 2
    result = scan_paths(targets, args.max_bytes)
    threshold = SEVERITY[args.fail_on]
    failing = [f for f in result["findings"] if SEVERITY[f["severity"]] >= threshold]
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for f in result["findings"]:
            print(f"{f['severity']:<6} {f['rule']:<28} {f['file']}:{f['line']} (offset {f['offset']}, {f['length']} bytes)")
        for s in result["files_skipped"]:
            print(f"skipped {s['file']}: {s['reason']}")
        print(f"{len(result['findings'])} finding(s) in {result['files_scanned']} file(s); matched text is never shown")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
