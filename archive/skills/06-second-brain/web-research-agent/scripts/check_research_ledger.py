#!/usr/bin/env python3
"""Check that a research folder's ledger and report agree. RUN, do not import.

Usage:
  python check_research_ledger.py <folder> [--max-sources N]
  python check_research_ledger.py --selftest

Reads <folder>/sources.json, <folder>/summaries.json and report.md|report.txt|report.json.
Prints {"ok": bool, "errors": [...]} as JSON. Exit 0 = consistent, 1 = errors, 2 = bad arguments.
A pass means the files are consistent with each other, not that any claim is true.
Python standard library only; no network access; writes nothing except under --selftest's temp folder.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

LABELS = ("full_text", "partial_text", "snippet", "transcript", "metadata", "failed")
REPORT_NAMES = ("report.md", "report.txt", "report.json")
URL_RE = re.compile(r"https?://[^\s<>\"'`\\|\]]+")
TRAILING = ".,;:!?*"


def read_list(path: Path, problems: list[str]) -> list[dict]:
    if not path.is_file():
        problems.append(f"{path.name}: missing")
        return []
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        problems.append(f"{path.name}: not readable JSON ({type(exc).__name__})")
        return []
    if not isinstance(value, list) or any(not isinstance(entry, dict) for entry in value):
        problems.append(f"{path.name}: expected a JSON list of objects")
        return []
    return value


def clean_url(raw: str) -> str:
    url = raw.rstrip(TRAILING)
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1].rstrip(TRAILING)
    return url


def check_folder(folder: Path, max_sources: int) -> list[str]:
    problems: list[str] = []
    sources = read_list(folder / "sources.json", problems)
    summaries = read_list(folder / "summaries.json", problems)
    reports = [folder / name for name in REPORT_NAMES if (folder / name).is_file()]
    if not reports:
        problems.append("missing report: expected one of " + ", ".join(REPORT_NAMES))

    seen_ids: set[str] = set()
    known_urls: set[str] = set()
    read_ids: set[str] = set()
    for index, source in enumerate(sources):
        source_id, url, label = source.get("id"), source.get("url"), source.get("content_scope")
        if source_id in (None, "") or not url:
            problems.append(f"sources[{index}]: needs a non-empty id and url")
            continue
        key = str(source_id)
        if key in seen_ids:
            problems.append(f"sources[{index}]: id {key} repeated")
        if str(url) in known_urls:
            problems.append(f"sources[{index}]: url repeated: {url}")
        seen_ids.add(key)
        known_urls.add(str(url))
        if label not in LABELS:
            problems.append(f"sources[{index}]: content_scope must be one of {', '.join(LABELS)}")
        elif label != "failed":
            read_ids.add(key)

    summarized: set[str] = set()
    for index, summary in enumerate(summaries):
        key = str(summary.get("source_id"))
        if key not in read_ids:
            problems.append(f"summaries[{index}]: source_id {key} is not a source that was read")
        if not str(summary.get("summary") or "").strip():
            problems.append(f"summaries[{index}]: summary is empty")
        if key in summarized:
            problems.append(f"summaries[{index}]: second summary for source {key}")
        summarized.add(key)
    for key in sorted(read_ids - summarized):
        problems.append(f"source {key}: read but has no summary")
    if len(read_ids) > max_sources:
        problems.append(f"{len(read_ids)} sources read, cap is {max_sources} (raise --max-sources only if the user did)")

    for report in reports:
        text = report.read_text(encoding="utf-8", errors="replace")
        for raw in URL_RE.findall(text):
            url = clean_url(raw)
            if url not in known_urls:
                problems.append(f"{report.name}: cites a URL missing from sources.json: {url}")
    return problems


def _write(folder: Path, sources, summaries, report: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "sources.json").write_text(json.dumps(sources), encoding="utf-8")
    (folder / "summaries.json").write_text(json.dumps(summaries), encoding="utf-8")
    (folder / "report.md").write_text(report, encoding="utf-8")


def selftest() -> int:
    good_sources = [
        {"id": "s1", "url": "https://example.org/a", "content_scope": "full_text"},
        {"id": "s2", "url": "https://example.org/b", "content_scope": "failed", "error": "rate limited"},
    ]
    good_summaries = [{"source_id": "s1", "summary": "States the limit."}]
    cases = [
        ("consistent folder passes", good_sources, good_summaries,
         "Claim ([A](https://example.org/a)).", 5, 0),
        ("uncited URL fails", good_sources, good_summaries,
         "Claim (https://example.org/zzz).", 5, 1),
        ("summary of a failed source fails", good_sources,
         good_summaries + [{"source_id": "s2", "summary": "x"}], "ok", 5, 1),
        ("read source without summary fails", good_sources, [], "ok", 5, 1),
        ("unknown label fails", [{"id": "s1", "url": "https://example.org/a", "content_scope": "page"}],
         [], "ok", 5, 1),
        ("cap exceeded fails", good_sources, good_summaries, "ok", 0, 1),
        ("duplicate url fails", good_sources + [{"id": "s3", "url": "https://example.org/a",
                                                 "content_scope": "snippet"}],
         good_summaries + [{"source_id": "s3", "summary": "x"}], "ok", 5, 1),
    ]
    failures = 0
    with tempfile.TemporaryDirectory(prefix="ledger-selftest-") as tmp:
        for number, (name, sources, summaries, report, cap, expected) in enumerate(cases):
            folder = Path(tmp) / str(number)
            _write(folder, sources, summaries, report)
            got = 1 if check_folder(folder, cap) else 0
            status = "ok" if got == expected else "FAIL"
            failures += status == "FAIL"
            print(f"{status}: {name}")
        missing = Path(tmp) / "empty"
        missing.mkdir()
        got = 1 if check_folder(missing, 5) else 0
        print(("ok" if got == 1 else "FAIL") + ": empty folder fails")
        failures += got != 1
    print("selftest passed" if not failures else f"selftest FAILED ({failures})")
    return 0 if not failures else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", nargs="?", type=Path)
    parser.add_argument("--max-sources", type=int, default=5)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.folder is None or not args.folder.is_dir():
        print(json.dumps({"ok": False, "errors": ["pass an existing research folder"]}))
        return 2
    if args.max_sources < 1:
        print(json.dumps({"ok": False, "errors": ["--max-sources must be at least 1"]}))
        return 2
    problems = check_folder(args.folder, args.max_sources)
    print(json.dumps({"ok": not problems, "errors": problems}, ensure_ascii=False, indent=2))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
