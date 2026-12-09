"""A minimal MCP server over stdio (JSON-RPC 2.0, newline-delimited) exposing the map to any MCP client.

`handle` is a pure function of (request, folder), so it is testable without a process. No network.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from . import build as kbuild, guard, query as kq

PROTOCOLS = ("2025-06-18", "2025-03-26", "2024-11-05")
TOOLS = {
    "kmap_query": ("Answer a question from the map within a token budget, with file:line citations and verbatim code for the top symbols.",
                   {"question": {"type": "string"}, "budget": {"type": "integer", "minimum": 1, "default": 1500},
                    "code": {"type": "integer", "minimum": 0, "default": 10}}, ["question"]),
    "kmap_def": ("Where a name is defined (file:line).", {"name": {"type": "string"}}, ["name"]),
    "kmap_callers": ("What calls a name, with tier and evidence line.", {"name": {"type": "string"}}, ["name"]),
    "kmap_callees": ("What a name calls.", {"name": {"type": "string"}}, ["name"]),
    "kmap_importers": ("Which files import a file or module.", {"name": {"type": "string"}}, ["name"]),
    "kmap_impact": ("Code, tests and docs that reach a name, with the tier of each link.",
                    {"name": {"type": "string"}, "depth": {"type": "integer", "minimum": 1, "default": 3}}, ["name"]),
    "kmap_affected": ("Test files that depend on the given changed files.",
                      {"files": {"type": "array", "items": {"type": "string"}}, "depth": {"type": "integer", "minimum": 1, "default": 5}}, ["files"]),
    "kmap_health": ("Stale files, unresolved links, ambiguous edges and import cycles.", {}, []),
    "kmap_build": ("Build or incrementally update the map.", {}, []),
}


def _run(name: str, args: dict, root: Path) -> str:
    if name == "kmap_build":
        r = kbuild.build(root)
        return f"mapped {r.files} files ({r.reused} reused): {r.nodes} nodes, {r.edges} edges"
    with kq.Kmap.open(root) as km:
        if name == "kmap_query":
            return km.query(str(args["question"]), int(args.get("budget", 1500)), code=int(args.get("code", 10))).text
        if name == "kmap_health":
            return json.dumps(km.health(), indent=1)
        if name == "kmap_impact":
            return km.impact(str(args["name"]), int(args.get("depth", 3)))
        if name == "kmap_affected":
            files, unknown = km.affected([str(f) for f in args["files"]], int(args.get("depth", 5)))
            return "\n".join(files) + (f"\n(not in the map: {', '.join(unknown)})" if unknown else "") if files or unknown else "none"
        fn = {"kmap_def": km.definition, "kmap_callers": km.callers, "kmap_callees": km.callees, "kmap_importers": km.importers}[name]
        lines = fn(str(args["name"]))
        return "\n".join(lines[:100]) if lines else "none"


def _ok(rid, text: str, error: bool = False) -> dict:
    return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": text}], "isError": error}}


def handle(req: dict, root: Path) -> dict | None:
    method, rid = req.get("method", ""), req.get("id")
    if method.startswith("notifications/") or (rid is None and method not in TOOLS):
        return None
    if method == "initialize":
        asked = (req.get("params") or {}).get("protocolVersion")
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "protocolVersion": asked if asked in PROTOCOLS else PROTOCOLS[0], "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "kmap", "version": "1.0"},
            "instructions": "Ask the map before reading files. Every link carries a tier: extracted (literal), inferred (name match) or ambiguous."}}
    if method == "ping":
        return {"jsonrpc": "2.0", "id": rid, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": [
            {"name": n, "description": d, "inputSchema": {"type": "object", "properties": p, "required": r, "additionalProperties": False}}
            for n, (d, p, r) in TOOLS.items()]}}
    if method == "tools/call":
        params = req.get("params") or {}
        name, args = params.get("name"), params.get("arguments") or {}
        if name not in TOOLS:
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32602, "message": f"unknown tool {name!r}"}}
        try:
            missing = [k for k in TOOLS[name][2] if k not in args]
            if missing:
                raise ValueError(f"missing argument(s): {', '.join(missing)}")
            return _ok(rid, _run(name, args, Path(root).resolve()))
        except FileNotFoundError:
            return _ok(rid, "no map yet: call kmap_build (or run `kmap build`) first", True)
        except (guard.GuardError, kbuild.BuildRefused, LookupError, ValueError, TypeError, KeyError) as exc:
            return _ok(rid, f"{type(exc).__name__}: {exc}", True)
    return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"method not found: {method}"}}


def serve(root: Path) -> None:
    """Read one JSON-RPC message per line from stdin and answer on stdout until stdin closes."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            reply = handle(json.loads(line), root)
        except json.JSONDecodeError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
