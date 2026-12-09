"""Command line for kmap. Exit codes: 0 ok, 1 no evidence / strict check failed, 2 bad input or unknown name,
3 build or ingest refused, 4 query refused by the safety gate, 5 no map built yet."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import build as kbuild
from . import dense, detect, guard, query as kq


def _out(text: str) -> None:
    sys.stdout.write(text.rstrip("\n") + "\n")


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="kmap", description="Persistent, auditable knowledge map of a folder (code, docs, notes). "
                                "Run `build` once, then ask with `query`, `path`, `explain`, `impact`. Output goes to <root>/kmap-out/.")
    p.add_argument("--root", default=".", help="folder to map (default: current directory)")
    p.add_argument("--out", default="kmap-out", help="output folder name inside root")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="build or incrementally update the map")
    b.add_argument("--full", action="store_true", help="ignore the cache and re-extract everything")
    b.add_argument("--force", action="store_true", help="allow the map to shrink a lot (files really were removed)")
    sub.add_parser("detect", help="show what would be mapped and what is left out")
    q = sub.add_parser("query", help="answer a question from the map within a token budget")
    q.add_argument("text")
    q.add_argument("--budget", type=int, default=1500)
    q.add_argument("--dfs", action="store_true", help="follow one chain instead of the wide neighbourhood")
    q.add_argument("--top", type=int, default=5)
    q.add_argument("--depth", type=int, default=2)
    q.add_argument("--dense", action=argparse.BooleanOptionalAction, default=None, help="search by meaning with the embeddings made by `kmap embed`; default: on when the map has them. Needs the local embedding service; falls back to the plain search if it is down")
    q.add_argument("--dense-url", default=None, help="local embedding service (default http://127.0.0.1:11434; loopback only)")
    q.add_argument("--code", type=int, default=10, metavar="N", help="verbatim source lines for each of the first 3 function/class hits (default 10; 0 = locations only)")
    q.add_argument("--json", action="store_true")
    af = sub.add_parser("affected", help="test files that depend on the given files (reads names from args or stdin, e.g. git diff --name-only)")
    af.add_argument("files", nargs="*")
    af.add_argument("--stdin", action="store_true")
    af.add_argument("--depth", type=int, default=5)
    af.add_argument("--filter", default=None, help="glob for what counts as a test: name (*_test.go), folder (e2e/*.ts) or /anchored")
    af.add_argument("--json", action="store_true")
    sub.add_parser("cycles", help="circular imports between files; exit 1 when there are any")
    ex = sub.add_parser("export", help="write the graph to kmap-out/ as json, graphml, cypher, dot or a self-contained html view")
    ex.add_argument("format", choices=["json", "graphml", "cypher", "dot", "html"])
    ex.add_argument("--max-nodes", type=int, default=800, help="html only: keep the most connected nodes")
    w = sub.add_parser("watch", help="rebuild the map when files change (polling; stop with Ctrl+C)")
    w.add_argument("--interval", type=float, default=2.0)
    w.add_argument("--debounce", type=float, default=1.0)
    sub.add_parser("mcp", help="serve the map to an MCP client over stdio")
    for name, help_ in (("path", "shortest evidence path between two names"),):
        s = sub.add_parser(name, help=help_)
        s.add_argument("a")
        s.add_argument("b")
    for name in ("explain", "def", "callers", "callees", "importers", "implementations", "tests", "impact", "outline"):
        s = sub.add_parser(name)
        s.add_argument("name")
        if name == "impact":
            s.add_argument("--depth", type=int, default=3)
    em = sub.add_parser("embed", help="embed the map's nodes with a local embedding model (optional; only changed nodes are sent)")
    em.add_argument("--model", required=True, help="embedding model name known to the local service, e.g. bge-m3")
    em.add_argument("--url", default=None, help="local embedding service (default http://127.0.0.1:11434; loopback only)")
    em.add_argument("--batch", type=int, default=16)
    em.add_argument("--limit", type=int, default=None, help="embed at most this many nodes in this run")
    h = sub.add_parser("health", help="stale files, unresolved links, ambiguous edges, cycles")
    h.add_argument("--strict", action="store_true", help="exit 1 when the map is out of date")
    h.add_argument("--json", action="store_true")
    sub.add_parser("report", help="print GRAPH_REPORT.md")
    i = sub.add_parser("ingest", help="validate and store a semantic fragment (JSON file or - for stdin)")
    i.add_argument("file")
    c = sub.add_parser("curate", help="hide, pin or clear one edge (human attribution; never changes tier)")
    c.add_argument("state", choices=["hide", "pin", "clear"])
    c.add_argument("source")
    c.add_argument("relation")
    c.add_argument("target")
    e = sub.add_parser("eval", help="compare the map with plain grep on a golden TSV: question<TAB>file1,file2")
    e.add_argument("golden")
    e.add_argument("--k", type=int, default=5)
    e.add_argument("--budget", type=int, default=1500)
    e.add_argument("--json", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    a = _parser().parse_args(argv)
    root = Path(a.root)
    try:
        return _run(a, root)
    except FileNotFoundError as exc:
        sys.stderr.write(f"error: {exc}\n")
        return 5
    except (LookupError, ValueError, json.JSONDecodeError) as exc:  # unknown name, bad value, unreadable JSON
        sys.stderr.write(f"error: {exc}\n")
        return 2
    except (kbuild.BuildRefused, kbuild.IngestRejected, guard.LockTimeout) as exc:
        sys.stderr.write(f"refused: {exc}\n")
        return 3
    except guard.GuardError as exc:
        sys.stderr.write(f"refused: {exc}\n")
        return 4 if "query" in str(exc) else 3
    except dense.DenseError as exc:
        sys.stderr.write(f"error: the embedding service did not answer ({exc}); is it running on this machine?\n")
        return 6


def _run(a: argparse.Namespace, root: Path) -> int:
    if a.cmd == "build":
        r = kbuild.build(root, a.out, full=a.full, force=a.force)
        t = r.summary["tiers"]
        _out(f"mapped {r.files} files ({r.reused} reused): {r.nodes} nodes, {r.edges} edges "
             f"[extracted {t.get('extracted', 0)}, inferred {t.get('inferred', 0)}, ambiguous {t.get('ambiguous', 0)}]")
        _out(f"report: {r.report_path}")
        return 0
    if a.cmd == "detect":
        d = detect.detect(root, a.out)
        kinds = {k: sum(1 for f in d.files if f.kind == k) for k in ("code", "doc")}
        _out(f"files: code {kinds['code']}, docs {kinds['doc']}; left out: {d.excluded or 'nothing'}")
        if d.sensitive:
            _out("sensitive (skipped, names only): " + ", ".join(d.sensitive[:10]))
        if d.needs_semantic:
            _out(f"need semantic extraction ({len(d.needs_semantic)}): " + ", ".join(d.needs_semantic[:10]))
        return 0
    if a.cmd == "export":
        from . import export as kexport
        _out(f"wrote {kexport.export(root, a.format, a.out, max_nodes=a.max_nodes)}")
        return 0
    if a.cmd == "watch":
        from . import watch as kwatch
        _out(f"watching {Path(root).resolve()} (every {a.interval}s, debounce {a.debounce}s); Ctrl+C to stop")
        try:
            kwatch.watch(root, a.interval, a.debounce, on_build=lambda r: _out(f"rebuilt: {r.nodes} nodes, {r.edges} edges"), out_name=a.out)
        except KeyboardInterrupt:
            pass
        return 0
    if a.cmd == "mcp":
        from . import mcp as kmcp
        kmcp.serve(Path(root))
        return 0
    if a.cmd == "curate":
        _out(kq.curate(root, a.state, a.source, a.relation, a.target, a.out))
        return 0
    if a.cmd == "ingest":
        frag = json.load(sys.stdin if a.file == "-" else open(a.file, encoding="utf-8"))
        r = kbuild.ingest(root, frag, a.out)
        _out(f"stored {r.nodes_added} nodes, {r.edges_added} edges; map now {r.build.nodes} nodes, {r.build.edges} edges")
        return 0
    if a.cmd == "eval":
        golden = []
        for line in Path(a.golden).read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                q, _, files = line.partition("\t")
                golden.append((q.strip(), [f.strip() for f in files.split(",") if f.strip()]))
        rep = kq.evaluate(root, golden, a.k, a.budget, a.out)
        if a.json:
            _out(json.dumps(rep, indent=1))
        else:
            _out(f"n={rep['n']} k={rep['k']} budget={rep['budget']}")
            for name in ("kmap", "grep"):
                r = rep[name]
                _out(f"{name:5} recall@{rep['k']}={r['recall']}  mrr={r['mrr']}  avg tokens/answer={r['tokens']}")
        return 0
    with kq.Kmap.open(root, a.out) as km:
        if a.cmd == "query":
            res = km.query(a.text, a.budget, a.dfs, a.top, a.depth, code=a.code, dense=a.dense, dense_url=a.dense_url or dense.DEFAULT_URL)
            _out(json.dumps({"abstained": res.abstained, "tokens": res.tokens, "items": res.items, "text": res.text}) if a.json else res.text)
            return 1 if res.abstained else 0
        if a.cmd == "embed":
            r = dense.index(km.conn, a.model, a.url or dense.DEFAULT_URL, a.batch, a.limit)
            _out(f"embedded {r['embedded']} nodes ({r['reused']} already current, {r['removed']} removed) with {r['model']}")
            return 0
        if a.cmd == "health":
            h = km.health()
            if a.json:
                _out(json.dumps(h, indent=1))
            else:
                _out(f"map: {h['nodes']} nodes, {h['edges']} edges, tiers {h['tiers']}, search {h['search_mode']}")
                _out(f"syntax trees (tree-sitter) used for: {h['syntax_trees'] or 'nothing, patterns only'}"
                     + ("" if h["syntax_trees"] == h["syntax_trees_now"] else f"  -> installed now: {h['syntax_trees_now'] or 'nothing'}; run `kmap build` to use it"))
                _out(f"changed since build: {len(h['stale_files'])}; deleted: {len(h['deleted_files'])}; new: {len(h['new_files'])}"
                     + ("  -> run `kmap build`" if h["stale_files"] or h["deleted_files"] or h["new_files"] else ""))
                _out(f"unresolved: {h['unresolved_total']}; ambiguous edges: {h['ambiguous_edges']}; files with no links: {h['orphan_files']}; "
                     f"parse errors: {h['parse_errors']}; stale semantic files: {h['stale_semantic']}; import cycles: {len(h['cycles'])}")
                for u in h["unresolved"][:8]:
                    _out(f"  {u['file']}:{u['line']} {u['target']} ({u['reason']})")
            dirty = h["stale_files"] or h["deleted_files"] or h["new_files"]
            return 1 if a.strict and dirty else 0
        if a.cmd == "affected":
            names = list(a.files)
            if a.stdin:
                names += [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
            files, unknown = km.affected(names, a.depth, a.filter)
            if a.json:
                _out(json.dumps({"affected": files, "unknown": unknown}))
            else:
                _out("\n".join(files) if files else "none")
                if unknown:
                    sys.stderr.write(f"not in the map (new, ignored or not parsed): {', '.join(unknown[:10])}\n")
            return 0
        if a.cmd == "cycles":
            cyc = km.cycles()
            _out("\n".join(" -> ".join(c) for c in cyc) if cyc else "none")
            return 1 if cyc else 0
        if a.cmd == "report":
            _out((km.out / "GRAPH_REPORT.md").read_text(encoding="utf-8"))
            return 0
        if a.cmd == "path":
            _out(km.path(a.a, a.b))
            return 0
        if a.cmd == "explain":
            _out(km.explain(a.name))
            return 0
        if a.cmd == "impact":
            _out(km.impact(a.name, a.depth))
            return 0
        if a.cmd == "outline":
            _out("\n".join(km.outline(a.name)))
            return 0
        lines = {"def": km.definition, "callers": km.callers, "callees": km.callees, "importers": km.importers,
                 "implementations": km.implementations, "tests": km.tests}[a.cmd](a.name)
        more = f"\n... {len(lines) - 100} more (narrow the name or use query)" if len(lines) > 100 else ""
        _out("\n".join(lines[:100]) + more if lines else "none")
        return 0 if lines else 1
    return 2
