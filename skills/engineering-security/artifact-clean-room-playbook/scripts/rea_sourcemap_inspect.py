#!/usr/bin/env python3
"""Summarize a JavaScript source map (v3) and map one generated position back to its original, read-only.

    python -I scripts/rea_sourcemap_inspect.py MAP [--json] [--lookup LINE:COL] [--list-sources N] [--max-bytes B]

Reads the `.map` file as JSON and decodes its `mappings` with the base64 VLQ scheme of the public source-map v3 format
(from public docs; check a result against your own tooling on a sample before relying on it). Reports:
  - version, `file`, `sourceRoot`, counts of sources, names and mapped segments, and sections of an index map;
  - whether `sourcesContent` is present and how many bytes it carries: a map that embeds source text exposes the
    original source of that bundle, which is a finding for your own release and a lead when studying a third party;
  - where sources live: dependency folders versus application paths, bundler schemes (`webpack://` and similar), and
    absolute paths (the user segment of a home path is replaced by `<user>`);
  - structural problems: a segment pointing at a source or name index that does not exist, columns that fall, a
    `mappings` string with a character outside the base64 alphabet.
--lookup LINE:COL asks which original position the generated position LINE (1-based) COLUMN (0-based) falls on: the
segment with the greatest generated column at or before COL on that line. That is a CANDIDATE mapping: the map must be
the one paired with that exact bundle (nothing in the map proves it), and a miss means no segment, not no code.
Nothing is executed, fetched or written. A symbolic link is refused; files above --max-bytes (default 128 MiB) are refused.
Exit codes: 0 parsed and consistent; 1 structural problems found; 2 usage error or not a source map.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
B64_INDEX = {c: i for i, c in enumerate(B64)}
HOME = re.compile(r"((?:[A-Za-z]:[\\/]+Users[\\/]+)|(?:/(?:home|Users)/))([^\\/\s]{1,64})")
SCHEME = re.compile(r"^([a-z][a-z0-9+.-]*)://", re.I)
DEFAULT_MAX = 128 * 1024**2


class MapError(Exception):
    pass


def decode_vlq(text: str) -> list[int]:
    """Decode one segment string into its signed integers."""
    values, shift, value = [], 0, 0
    for char in text:
        if char not in B64_INDEX:
            raise MapError(f"character {char!r} is not base64")
        digit = B64_INDEX[char]
        value += (digit & 31) << shift
        if digit & 32:
            shift += 5
            if shift > 60:
                raise MapError("VLQ value too long")
        else:
            values.append(-(value >> 1) if value & 1 else value >> 1)
            shift, value = 0, 0
    if shift:
        raise MapError("VLQ ends mid-value")
    return values


def decode_mappings(mappings: str, n_sources: int, n_names: int) -> tuple[list[list[tuple]], list[str]]:
    """Return lines of segments (gen_col, src, orig_line, orig_col, name) and the structural problems found."""
    problems: list[str] = []
    lines: list[list[tuple]] = []
    src = orig_line = orig_col = name = 0
    for line_no, line in enumerate(mappings.split(";"), start=1):
        gen_col = 0
        segments: list[tuple] = []
        for seg in line.split(",") if line else []:
            try:
                nums = decode_vlq(seg)
            except MapError as exc:
                problems.append(f"line {line_no}: {exc}")
                continue
            if len(nums) not in (1, 4, 5):
                problems.append(f"line {line_no}: segment with {len(nums)} fields")
                continue
            gen_col += nums[0]
            if gen_col < 0:
                problems.append(f"line {line_no}: negative generated column")
            if len(nums) == 1:
                segments.append((gen_col, None, None, None, None))
                continue
            src += nums[1]
            orig_line += nums[2]
            orig_col += nums[3]
            has_name = len(nums) == 5
            if has_name:
                name += nums[4]
            if not 0 <= src < n_sources:
                problems.append(f"line {line_no}: source index {src} out of range")
            if orig_line < 0 or orig_col < 0:
                problems.append(f"line {line_no}: negative original position")
            if has_name and not 0 <= name < n_names:
                problems.append(f"line {line_no}: name index {name} out of range")
            segments.append((gen_col, src, orig_line, orig_col, name if has_name else None))
        lines.append(segments)
    return lines, problems[:50]


def classify_source(source: str) -> str:
    norm = source.replace("\\", "/")
    if "node_modules/" in norm:
        return "dependency"
    if SCHEME.match(norm) or norm.startswith("/") or re.match(r"^[A-Za-z]:/", norm):
        return "absolute_or_scheme"
    return "application"


def redact(text: str) -> str:
    return HOME.sub(lambda m: m.group(1) + "<user>", text)


def esc(text: str) -> str:
    return "".join(c if c.isprintable() else f"\\x{ord(c):02x}" for c in text)


def inspect_map(data: dict, lookup: tuple[int, int] | None, list_sources: int) -> dict:
    if "sections" in data and "mappings" not in data:
        sections = data["sections"]
        if not isinstance(sections, list):
            raise MapError("sections is not a list")
        result = {"index_map": True, "sections": len(sections), "version": data.get("version"), "section_summaries": [], "problems": []}
        for i, section in enumerate(sections[:50]):
            inner = section.get("map") if isinstance(section, dict) else None
            if not isinstance(inner, dict):
                result["section_summaries"].append({"index": i, "external_url": bool(isinstance(section, dict) and section.get("url"))})
                continue
            summary = inspect_map(inner, None, 0)
            summary["index"] = i
            summary["offset"] = section.get("offset")
            result["section_summaries"].append(summary)
            result["problems"] += [f"section {i}: {p}" for p in summary["problems"]]
        if lookup:
            result["lookup"] = {"supported": False, "reason": "look up in a single section map; offsets of an index map are not applied here"}
        return result
    sources, names, mappings = data.get("sources"), data.get("names", []), data.get("mappings")
    if not isinstance(sources, list) or not isinstance(mappings, str):
        raise MapError("not a source map: needs a `sources` list and a `mappings` string")
    names = names if isinstance(names, list) else []
    contents = data.get("sourcesContent")
    content_bytes = sum(len(c.encode("utf-8", "replace")) for c in contents if isinstance(c, str)) if isinstance(contents, list) else 0
    lines, problems = decode_mappings(mappings, len(sources), len(names))
    kinds = {"application": 0, "dependency": 0, "absolute_or_scheme": 0}
    schemes: dict[str, int] = {}
    home_paths = 0
    for s in sources:
        text = str(s)
        kinds[classify_source(text)] += 1
        m = SCHEME.match(text.replace("\\", "/"))
        if m:
            schemes[m.group(1).lower()] = schemes.get(m.group(1).lower(), 0) + 1
        if HOME.search(text):
            home_paths += 1
    if isinstance(contents, list) and len(contents) > len(sources):
        problems.append("sourcesContent has more entries than sources")
    result = {
        "index_map": False,
        "version": data.get("version"),
        "file": data.get("file"),
        "source_root": data.get("sourceRoot"),
        "sources": len(sources),
        "names": len(names),
        "generated_lines": len(lines),
        "segments": sum(len(line) for line in lines),
        "sources_content": {"present": isinstance(contents, list), "entries_with_text": sum(1 for c in (contents or []) if isinstance(c, str)) if isinstance(contents, list) else 0, "bytes": content_bytes},
        "exposes_original_source_text": content_bytes > 0,
        "source_kinds": kinds,
        "source_schemes": schemes,
        "sources_with_home_path": home_paths,
        "problems": problems,
    }
    if data.get("version") != 3:
        result["problems"].append(f"version is {data.get('version')!r}, not 3")
    if list_sources:
        result["source_list"] = [esc(redact(str(s)))[:200] for s in sources[:list_sources]]
    if lookup:
        line_no, col = lookup
        hit = None
        if 1 <= line_no <= len(lines):
            for seg in lines[line_no - 1]:
                if seg[0] <= col and seg[1] is not None:
                    hit = seg
        if hit:
            result["lookup"] = {"generated": f"{line_no}:{col}", "source": esc(redact(str(sources[hit[1]])))[:200] if hit[1] < len(sources) else None,
                                "original_line": hit[2] + 1, "original_column": hit[3],
                                "name": esc(str(names[hit[4]])) if hit[4] is not None and hit[4] < len(names) else None,
                                "caveat": "candidate: the map must be the one paired with this exact bundle"}
        else:
            result["lookup"] = {"generated": f"{line_no}:{col}", "found": False, "caveat": "no segment at or before this column; not evidence of absent code"}
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize a source map and map one generated position back (read-only).")
    parser.add_argument("map")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--lookup", metavar="LINE:COL", help="generated line (1-based) and column (0-based)")
    parser.add_argument("--list-sources", type=int, default=0, metavar="N", help="list the first N source paths (home paths redacted)")
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_MAX)
    args = parser.parse_args(argv)
    lookup = None
    if args.lookup:
        try:
            a, b = args.lookup.split(":")
            lookup = (int(a), int(b))
            if lookup[0] < 1 or lookup[1] < 0:
                raise ValueError
        except ValueError:
            print("rea_sourcemap_inspect: --lookup must be LINE:COL with LINE >= 1 and COL >= 0", file=sys.stderr)
            return 2
    path = pathlib.Path(args.map)
    try:
        if path.is_symlink() or not path.is_file():
            raise OSError("not a regular file")
        if path.stat().st_size > args.max_bytes:
            raise OSError("file larger than --max-bytes")
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise MapError("top level is not a JSON object")
        result = inspect_map(data, lookup, max(args.list_sources, 0))
    except (OSError, ValueError, MapError, RecursionError) as exc:
        print(f"rea_sourcemap_inspect: {exc if isinstance(exc, (MapError, OSError)) else exc.__class__.__name__}", file=sys.stderr)
        return 2
    result["map_file"] = path.name
    if args.json:
        print(json.dumps(result, indent=2))
    elif result.get("index_map"):
        print(f"{path.name}: index map, {result['sections']} section(s), {len(result['problems'])} problem(s)")
    else:
        sc = result["sources_content"]
        print(f"{path.name}: v{result['version']}, {result['sources']} sources, {result['names']} names, {result['segments']} segments over {result['generated_lines']} line(s)")
        print(f"  sourcesContent: {'present, ' + str(sc['bytes']) + ' bytes' if sc['present'] else 'absent'}"
              + ("  <- original source text is embedded" if result["exposes_original_source_text"] else ""))
        print(f"  sources: {result['source_kinds']}, schemes {result['source_schemes'] or '-'}, with home path {result['sources_with_home_path']}")
        for s in result.get("source_list", []):
            print(f"    {s}")
        if "lookup" in result:
            print(f"  lookup: {json.dumps(result['lookup'])}")
    if not args.json:
        for problem in result["problems"]:
            print(f"  problem: {esc(problem)}")
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
