"""Build (incremental) and semantic ingest. Writes only inside <root>/kmap-out/."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from . import EXTRACTOR_VERSION, SCHEMA_VERSION, analyze, detect, extract, guard, report, resolve, store, tsadapt

SHRINK_RATIO = 0.5
SHRINK_MIN_NODES = 20
MAX_FRAGMENT_ITEMS = 5000
MAX_LABEL, MAX_BODY, MAX_NOTE = 200, 600, 200
TEXT_EXT = detect.CODE_EXT | detect.DOC_EXT


class BuildRefused(Exception):
    """A build guard refused to replace the map (empty corpus, or the map would shrink a lot)."""


class IngestRejected(Exception):
    """A semantic fragment failed validation; nothing was stored."""


@dataclass
class BuildResult:
    nodes: int
    edges: int
    files: int
    reused: int
    report_path: Path
    summary: dict


def _hash(data: bytes) -> str:
    return hashlib.blake2b(data, digest_size=16).hexdigest()


def _open_db(out: Path):
    for name in ("kmap.db", "kmap.db-wal", "kmap.db-shm"):  # a hostile repo may ship any of these as a link
        guard.safe_file(out, name)
    return store.connect(store.db_path(out), create=True)


def _load_prev(conn, root: Path) -> dict[str, tuple]:
    """Reuse cached facts only from a map this tool wrote for this exact folder and version.
    Value: (hash, facts, size, mtime_ns, generated)."""
    if (store.meta(conn, "extractor") != _engine() or store.meta(conn, "schema") != str(SCHEMA_VERSION)
            or store.meta(conn, "root") != str(root)):
        return {}
    return {r["path"]: (r["hash"], json.loads(r["facts"]), r["size"], r["mtime_ns"] or 0, r["generated"] or 0)
            for r in conn.execute("SELECT path, hash, facts, size, mtime_ns, generated FROM files")}


def _disk_hash(root: Path, rel: str) -> str | None:
    p = root / rel
    try:
        if guard._is_link(p) or not p.is_file():
            return None
        return _hash(p.read_bytes())
    except OSError:
        return None


def _engine() -> str:
    """Extractor version plus the syntax-tree grammars in use: installing or removing one re-reads every file of that kind."""
    return f"{EXTRACTOR_VERSION}+{tsadapt.signature()}"


def build(root: Path, out_name: str = "kmap-out", full: bool = False, force: bool = False) -> BuildResult:
    root = Path(root).resolve()
    out = guard.safe_out_dir(root, out_name)
    with guard.lock(guard.safe_file(out, ".lock")) as held:
        det = detect.detect(root, out_name)
        if not det.files:
            raise BuildRefused(f"no mappable files under {root} (excluded: {det.excluded or 'nothing found'}); check the path")
        conn = _open_db(out)
        try:
            prev_nodes = int(store.meta(conn, "nodes", "0") or 0)
            prev = {} if full else _load_prev(conn, root)
            facts: dict[str, dict] = {}
            hashes: dict[str, str] = {}
            meta_f: dict[str, tuple[int, int]] = {}  # path -> (mtime_ns, generated)
            reused = 0
            for n, fi in enumerate(det.files):
                if n % 200 == 0:
                    held.touch()
                try:
                    st = (root / fi.path).stat()
                except OSError:
                    continue
                pv = prev.get(fi.path)
                if pv and pv[3] and pv[2] == st.st_size and pv[3] == st.st_mtime_ns:
                    # same size and modification time as the last build: skip reading and hashing (use --full to force)
                    hashes[fi.path], facts[fi.path], meta_f[fi.path] = pv[0], pv[1], (pv[3], pv[4])
                    reused += 1
                    continue
                try:
                    data = (root / fi.path).read_bytes()
                except OSError:
                    continue
                h = hashes[fi.path] = _hash(data)
                gen = int(detect.is_generated(fi.path, data[:400].decode("utf-8", errors="ignore")))
                meta_f[fi.path] = (st.st_mtime_ns, gen)
                if pv and pv[0] == h:
                    facts[fi.path] = pv[1]
                    reused += 1
                    continue
                fx = extract.extract_file(fi.path, data.decode("utf-8", errors="replace"))
                if fx is not None:
                    facts[fi.path] = fx
            sig = _inputs_sig(det, hashes, conn)
            report_file = out / "GRAPH_REPORT.md"
            if not full and reused == len(det.files) and len(facts) == len(det.files) and sig == store.meta(conn, "inputs_sig") and report_file.is_file():
                # nothing changed since the last build: the graph, analysis and report are already current
                stats = json.loads(store.meta(conn, "stats", "{}"))
                return BuildResult(stats["nodes"], stats["edges"], len(det.files), reused, report_file, json.loads(store.meta(conn, "analysis", "{}")))
            graph = resolve.assemble(facts, [f.path for f in det.files] + det.needs_semantic + det.others)
            nodes, edges = list(graph.nodes), list(graph.edges)
            have = {n[0] for n in nodes}
            sem = {r["file"]: r["hash"] for r in conn.execute("SELECT file, hash FROM sem_files")}
            # semantic facts stay valid only while their file exists and its bytes are unchanged
            live, stale_sem = set(), 0
            for f, h in sem.items():
                if _disk_hash(root, f) == h:
                    live.add(f)
                else:
                    stale_sem += 1
            for n in conn.execute("SELECT id, kind, label, file, line, body FROM sem_nodes").fetchall():
                if n["file"] in live and n["id"] not in have:
                    nodes.append(tuple(n))
                    have.add(n["id"])
            known = {e[:3] for e in edges}
            for e in conn.execute("SELECT * FROM sem_edges").fetchall():
                if e["file"] in live and e["source"] in have and e["target"] in have and (e["source"], e["relation"], e["target"]) not in known:
                    edges.append((e["source"], e["relation"], e["target"], e["tier"], e["confidence"], e["file"], e["line"], "semantic", e["note"]))
            nodes.sort()
            if len(nodes) == 0:
                raise BuildRefused("extraction produced zero nodes; refusing to replace the map")
            if not force and prev_nodes >= SHRINK_MIN_NODES and len(nodes) < prev_nodes * SHRINK_RATIO:
                raise BuildRefused(f"map would shrink from {prev_nodes} to {len(nodes)} nodes; if files were really removed, rerun with --force")
            held.touch()
            an = analyze.analyze(nodes, edges)
            stats = {"files": len(det.files), "code": sum(f.kind == "code" for f in det.files), "docs": sum(f.kind == "doc" for f in det.files),
                     "nodes": len(nodes), "edges": len(edges), "excluded": det.excluded, "sensitive": len(det.sensitive),
                     "needs_semantic": len(det.needs_semantic), "unresolved": len(graph.unresolved),
                     "parse_errors": sum(1 for f in facts.values() if f["parse_error"]), "stale_semantic": stale_sem}
            _write(conn, det, hashes, facts, meta_f, nodes, edges, graph.unresolved, an, stats, str(root), sig)
        finally:
            conn.close()
        rp = guard.safe_file(out, "GRAPH_REPORT.md")
        tmp = guard.safe_file(out, "GRAPH_REPORT.md.tmp")
        tmp.write_text(report.render(root.name, stats, an.summary), encoding="utf-8")
        os.replace(tmp, rp)
        return BuildResult(len(nodes), len(edges), len(det.files), reused, rp, an.summary)


def _inputs_sig(det, hashes: dict[str, str], conn) -> str:
    """Fingerprint of everything the graph is computed from; equal fingerprints mean an identical graph."""
    h = hashlib.blake2b(digest_size=16)
    parts = (_engine(), SCHEMA_VERSION, sorted(det.excluded.items()), sorted(det.sensitive), sorted(det.needs_semantic),
             sorted(det.others), sorted(hashes.items()),
             sorted(tuple(r) for r in conn.execute("SELECT file, hash, lines_read FROM sem_files")),
             tuple(conn.execute("SELECT (SELECT count(*) FROM sem_nodes), (SELECT count(*) FROM sem_edges)").fetchone()))
    for part in parts:
        h.update(repr(part).encode())
    return h.hexdigest()


def _associations(file_tokens: dict[str, set[str]], keep: int = 4) -> list[tuple[str, str, float]]:
    """Words that keep appearing in the same files (names, comments, headings) become associated: the meaning-based part of
    retrieval, learned from the corpus itself. A pair needs at least two files and must be nearly inseparable."""
    n = len(file_tokens)
    if n < 2:
        return []
    fdf = Counter(t for ts in file_tokens.values() for t in ts)
    lim = max(5, int(0.2 * n))
    usable = {t for t, c in fdf.items() if 2 <= c <= max(lim, int(0.5 * n)) and len(t) >= 3}
    pair: Counter = Counter()
    for ts in file_tokens.values():
        pick = sorted((t for t in ts if t in usable), key=lambda t: (fdf[t], t))[:40]
        pair.update(itertools.combinations(sorted(pick), 2))
    best: dict[str, list[tuple[float, str]]] = defaultdict(list)
    for (a, c_b), c in pair.items():
        if c < 2:
            continue
        overlap = c / min(fdf[a], fdf[c_b])
        if overlap < 0.6:
            continue
        short = min(a, c_b, key=len)
        related = len(short) >= 4 and (a.startswith(c_b) or c_b.startswith(a))
        if not related and (fdf[a] > lim or fdf[c_b] > lim):
            continue  # two common words that merely share files say nothing; a word and its longer form do
        # a word and its longer form (admin, administracao) are the strongest bridge, and the one prefix matching cannot reach
        w = overlap * math.log(1 + c) + (1.0 if related else 0.0)
        best[a].append((w, c_b))
        best[c_b].append((w, a))
    return [(t, o, round(w, 3)) for t, lst in best.items() for w, o in sorted(lst, reverse=True)[:keep]]


def _write(conn, det, hashes, facts, meta_f, nodes, edges, unresolved, an, stats, root, sig) -> None:
    with conn:
        for t in ("files", "nodes", "edges", "unresolved", "vocab", "assoc"):
            conn.execute(f"DELETE FROM {t}")
        conn.execute("DELETE FROM fts")
        conn.executemany("INSERT INTO files(path, hash, kind, size, facts, mtime_ns, generated) VALUES(?,?,?,?,?,?,?)",
                         [(f.path, hashes[f.path], f.kind, f.size, json.dumps(facts[f.path]), meta_f[f.path][0], meta_f[f.path][1])
                          for f in det.files if f.path in facts])
        df: Counter = Counter()
        file_tokens: dict[str, set[str]] = {}
        fts_rows = []
        node_rows = []
        syms: dict[str, list[str]] = {}
        for _, kind, label, file, *_ in nodes:
            if kind in ("function", "class"):
                syms.setdefault(file, []).append(label)
        for nid, kind, label, file, line, body in nodes:
            body = guard.scrub(body or "")[0]
            label = guard.scrub(label)[0]
            node_rows.append((nid, kind, label, file, line, an.community.get(nid, -1), an.degree.get(nid, 0), body))
            toks = store.tokenize(label if kind != "file" and kind != "doc" else label.replace("/", " "))
            if kind == "file":  # a file is findable by what it defines
                toks += store.tokenize(" ".join(syms.get(nid, [])[:60]))
            df.update(set(toks) | set(store.tokenize(body)))  # the vocabulary covers what the text says, not only names
            fts_rows.append((" ".join(toks), body, nid))
            file_tokens.setdefault(file, set()).update(toks, store.tokenize(body))
        conn.executemany("INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?)", node_rows)
        if store.meta(conn, "fts") == "1":
            conn.executemany("INSERT INTO fts(tokens, body, node_id) VALUES(?,?,?)", fts_rows)
        conn.executemany("INSERT INTO vocab VALUES(?,?)", list(df.items()))
        conn.executemany("INSERT INTO assoc VALUES(?,?,?)", _associations(file_tokens))
        conn.executemany("INSERT INTO edges VALUES(?,?,?,?,?,?,?,?,?)",
                         [e[:8] + (guard.scrub(e[8] or "")[0],) for e in edges])
        conn.executemany("INSERT INTO unresolved VALUES(?,?,?,?)",
                         [(f, ln, guard.scrub(t)[0], r) for f, ln, t, r in unresolved])
        for k, v in {"extractor": _engine(), "schema": str(SCHEMA_VERSION), "root": root, "nodes": str(stats["nodes"]),
                     "edges": str(stats["edges"]), "stats": json.dumps(stats), "analysis": json.dumps(an.summary),
                     "sensitive": json.dumps(det.sensitive), "needs_semantic": json.dumps(det.needs_semantic), "inputs_sig": sig}.items():
            conn.execute("INSERT OR REPLACE INTO meta VALUES(?,?)", (k, v))


# ---------------------------------------------------------------- semantic ingest
_REL = re.compile(r"[a-z][a-z_]{1,29}")


@dataclass
class IngestResult:
    nodes_added: int
    edges_added: int
    build: BuildResult


def _rel_file(root: Path, f) -> Path:
    """A fragment file must be a plain relative path to an existing, non-link file inside root."""
    if not isinstance(f, str) or not f or f.startswith(("/", "\\")) or ".." in Path(f.replace("\\", "/")).parts or ":" in f:
        raise IngestRejected(f"file {f!r} must be a relative path inside the folder")
    p = root / f
    try:
        p.resolve().relative_to(root)
    except ValueError:
        raise IngestRejected(f"file {f!r} resolves outside the folder") from None
    if guard._is_link(p) or not p.is_file():
        raise IngestRejected(f"file {f!r} does not exist (emit nothing for files you did not read)")
    return p


def _check(fragment, root: Path, conn) -> dict[str, str]:
    """Validate the whole fragment before anything is stored; returns {file: on-disk hash}."""
    try:
        if not isinstance(fragment, dict) or not {"nodes", "edges", "coverage"} <= set(fragment):
            raise IngestRejected("fragment must be an object with keys nodes, edges, coverage")
        nodes, edges, cov = fragment["nodes"], fragment["edges"], fragment["coverage"]
        if not isinstance(nodes, list) or not isinstance(edges, list) or not isinstance(cov, dict):
            raise IngestRejected("nodes and edges must be lists; coverage must map each file to the lines (or pages) read")
        if len(nodes) > MAX_FRAGMENT_ITEMS or len(edges) > MAX_FRAGMENT_ITEMS:
            raise IngestRejected(f"fragment too large (limit {MAX_FRAGMENT_ITEMS} nodes and edges); split it by files")
        if not all(isinstance(x, dict) for x in nodes + edges):
            raise IngestRejected("every node and edge must be an object")
        if not nodes and not edges:
            raise IngestRejected("empty fragment: nothing to store")
        for f, v in cov.items():  # every coverage value must be a count, even for files the fragment does not use
            if isinstance(v, bool) or not isinstance(v, int):
                raise IngestRejected(f"coverage[{f!r}] must be an integer number of lines or pages, got {v!r}")
        known = {r[0] for r in conn.execute("SELECT id FROM nodes")} | {n.get("id") for n in nodes}
        files = {n.get("file") for n in nodes} | {e.get("file") for e in edges}
        hashes: dict[str, str] = {}
        for f in files:
            p = _rel_file(root, f)
            lines = int(cov.get(f, 0))
            if lines < 1:
                raise IngestRejected(f"no coverage for {f}: report the lines read for every file you used")
            if os.path.splitext(f)[1].lower() in TEXT_EXT:
                total = p.read_bytes().decode("utf-8", errors="replace").count("\n") + 1
                if lines < total:
                    raise IngestRejected(f"partial read of {f}: {lines} of {total} lines; read it fully and resubmit")
            hashes[f] = _hash(p.read_bytes())
        for n in nodes:
            nid, f = str(n.get("id", "")), n.get("file")
            if not nid.startswith(f"{f}::") or not n.get("label") or not n.get("kind"):
                raise IngestRejected(f"node {nid!r}: id must be '<file>::<name>' and kind and label are required")
            int(n.get("line") or 0)
        for e in edges:
            tier, conf = e.get("tier"), e.get("confidence")
            if not isinstance(tier, str) or tier not in store.CONFIDENCE or not isinstance(conf, (int, float)) or float(conf) not in store.CONFIDENCE[tier]:
                raise IngestRejected(f"edge {e.get('source')}->{e.get('target')}: tier={tier!r} confidence={conf!r}; allowed {store.CONFIDENCE}")
            if not isinstance(e.get("relation"), str) or not _REL.fullmatch(e["relation"]):
                raise IngestRejected(f"relation {e.get('relation')!r} must match {_REL.pattern}")
            if e.get("source") not in known or e.get("target") not in known:
                raise IngestRejected(f"edge endpoint missing: {e.get('source')!r} -> {e.get('target')!r} (nodes must exist in the map or the fragment)")
            int(e.get("line") or 0)
        return hashes
    except IngestRejected:
        raise
    except (TypeError, ValueError, AttributeError, KeyError, OverflowError) as exc:
        raise IngestRejected(f"malformed fragment: {type(exc).__name__}: {exc}") from None


def _clip(s, n: int) -> str:
    return guard.scrub(str(s))[0][:n]


def ingest(root: Path, fragment: dict, out_name: str = "kmap-out") -> IngestResult:
    root = Path(root).resolve()
    out = guard.safe_out_dir(root, out_name)
    with guard.lock(guard.safe_file(out, ".lock")):
        conn = _open_db(out)
        try:
            hashes = _check(fragment, root, conn)
            cov = fragment["coverage"]
            with conn:
                for f in hashes:
                    conn.execute("DELETE FROM sem_nodes WHERE file=?", (f,))
                    conn.execute("DELETE FROM sem_edges WHERE file=?", (f,))
                    conn.execute("INSERT OR REPLACE INTO sem_files VALUES(?,?,?)", (f, hashes[f], int(cov[f])))
                for n in fragment["nodes"]:
                    conn.execute("INSERT OR REPLACE INTO sem_nodes VALUES(?,?,?,?,?,?)",
                                 (n["id"], _clip(n["kind"], 40), _clip(n["label"], MAX_LABEL), n["file"], int(n.get("line") or 0), _clip(n.get("body", ""), MAX_BODY)))
                for e in fragment["edges"]:
                    conn.execute("INSERT OR REPLACE INTO sem_edges VALUES(?,?,?,?,?,?,?,?)",
                                 (e["source"], e["relation"], e["target"], e["tier"], float(e["confidence"]), e["file"], int(e.get("line") or 0), _clip(e.get("note", ""), MAX_NOTE)))
        finally:
            conn.close()
    res = build(root, out_name)
    return IngestResult(len(fragment["nodes"]), len(fragment["edges"]), res)
