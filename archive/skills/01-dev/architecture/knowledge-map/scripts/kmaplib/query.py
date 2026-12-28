"""Read side: budgeted query, path, explain, callers/callees/importers/tests/impact, health, eval, curation."""
from __future__ import annotations

import fnmatch
import heapq
import json
import math
import re
import sqlite3
from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path

from . import dense as dense_search, detect, guard, store, tsadapt

STRUCTURAL = ("defines", "contains")
TEST_RE = re.compile(r"(^|/)(tests?|__tests__|spec)/|(^|/)test_[^/]*$|_test\.\w+$|\.(spec|test)\.\w+$")
CURATION = "curation.tsv"


@dataclass
class Result:
    text: str
    abstained: bool
    tokens: int
    items: list = field(default_factory=list)


def _fit(text: str, budget: int) -> str:
    return text if store.est_tokens(text) <= budget else text[: max(0, 3 * budget - 2)]


# ---------------------------------------------------------------- curation overlay
def _curation_path(root: Path, out_name: str = "kmap-out") -> Path:
    return guard.safe_file(guard.safe_out_dir(root, out_name), CURATION)


def _read_rows(path: Path) -> list[str]:
    try:
        return path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    except (UnicodeDecodeError, OSError):
        return []  # a corrupt or hostile curation file is ignored, never fatal


def read_curation(path: Path) -> tuple[set, set]:
    hidden, pinned = set(), set()
    if guard._is_link(path):
        return hidden, pinned
    for line in _read_rows(path):
        parts = line.split("\t")
        if len(parts) == 4 and parts[0] in ("hide", "pin"):
            (hidden if parts[0] == "hide" else pinned).add(tuple(parts[1:]))
    return hidden, pinned


def curate(root: Path, state: str, source: str, relation: str, target: str, out_name: str = "kmap-out") -> str:
    """hide | pin | clear one edge. Human attribution only: never changes tier or confidence."""
    if state not in ("hide", "pin", "clear"):
        raise ValueError("state must be hide, pin or clear")
    if any(c in s for s in (source, relation, target) for c in "\t\r\n"):
        raise ValueError("source, relation and target must not contain tabs or line breaks")
    path = _curation_path(Path(root).resolve(), out_name)
    rows = [l for l in _read_rows(path) if l.split("\t")[1:] != [source, relation, target]]
    if state != "clear":
        rows.append("\t".join((state, source, relation, target)))
    path.write_text("\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")
    return f"{state}: {source} --{relation}--> {target}"


_PASSIVE = {"imports": "imported by", "calls": "called by", "inherits": "inherited by", "links_to": "linked from", "references": "referenced by"}
_ACTIVE = {"links_to": "links to"}


def phrase(relation: str, other_is_source: bool) -> str:
    """How a neighbour relates to the node we came from, in words: 'imports X' or 'imported by X'."""
    if other_is_source:
        return _ACTIVE.get(relation, relation.replace("_", " "))
    return _PASSIVE.get(relation, relation.replace("_", " ") + " (incoming)")


class Kmap:
    ASSOC_CREDIT = 0.5  # share of a word's weight earned by a node that only has a learned or stem-related word

    def __init__(self, conn, root: Path, out: Path) -> None:
        self.conn, self.root, self.out = conn, root, out
        self.hidden, self.pinned = read_curation(out / CURATION)
        self._nodes: dict[str, dict] = {}
        try:
            self.generated = {r[0] for r in conn.execute("SELECT path FROM files WHERE generated=1")}
        except sqlite3.OperationalError:  # map written by an earlier version
            self.generated = set()

    @classmethod
    def open(cls, root: Path, out_name: str = "kmap-out") -> "Kmap":
        root = Path(root).resolve()
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", out_name) or out_name in (".", ".."):
            raise guard.GuardError(f"unsafe output dir name {out_name!r}: use a single plain folder name")
        out = root / out_name
        return cls(store.connect(store.db_path(out)), root, out)

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> "Kmap":
        return self

    def __exit__(self, *_) -> None:
        self.close()

    # ---- helpers
    def node(self, nid: str) -> dict | None:
        if nid not in self._nodes:
            r = self.conn.execute("SELECT * FROM nodes WHERE id=?", (nid,)).fetchone()
            self._nodes[nid] = dict(r) if r else None
        return self._nodes[nid]

    def where(self, nid: str) -> str:
        n = self.node(nid)
        if not n:
            return nid
        return f"{n['file']}:{n['line'] or 1}" if n["file"] else n["label"]

    def edges_for(self, nid: str, structural: bool = False) -> list[dict]:
        rows = self.conn.execute(
            "SELECT * FROM edges WHERE source=? OR target=?", (nid, nid)).fetchall()
        out = []
        for r in rows:
            e = dict(r)
            if (e["source"], e["relation"], e["target"]) in self.hidden:
                continue
            if not structural and e["relation"] in STRUCTURAL:
                continue
            e["pinned"] = (e["source"], e["relation"], e["target"]) in self.pinned
            out.append(e)
        return out

    def find(self, name: str) -> list[dict]:
        name = name.strip()
        c = self.conn
        esc = name.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")  # names are literal, not LIKE patterns
        rows = c.execute("SELECT * FROM nodes WHERE id=? OR label=? OR label LIKE ? ESCAPE '\\' OR id LIKE ? ESCAPE '\\'",
                         (name, name, f"%.{esc}", f"%/{esc}")).fetchall()
        if not rows:
            rows = c.execute("SELECT * FROM nodes WHERE lower(label)=lower(?)", (name,)).fetchall()
        pref = {"function": 0, "class": 1, "method": 0, "file": 2, "doc": 2, "heading": 3, "external": 4}
        return [dict(r) for r in sorted(rows, key=lambda r: (pref.get(r["kind"], 5), len(r["id"]), r["id"]))]

    def _need(self, name: str) -> list[dict]:
        hits = self.find(name)
        if not hits:
            raise LookupError(f"no node named {name!r}; try `kmap query \"{name}\"` to search")
        return hits

    # ---- query
    def _expand(self, toks: list[str]) -> list[str]:
        keep: list[str] = []
        for t in toks:
            if self.conn.execute("SELECT 1 FROM vocab WHERE token=?", (t,)).fetchone():
                keep.append(t)
            elif len(t) >= 4:
                rows = self.conn.execute(
                    "SELECT token FROM vocab WHERE (token LIKE ? AND length(token)>=4) OR (? LIKE token || '%' AND length(token)>=4) ORDER BY df DESC LIMIT 6",
                    (t + "%", t)).fetchall()
                # only morphological variants (plural, tense, suffix): within 3 characters of the word typed
                variants = [r[0] for r in rows if abs(len(r[0]) - len(t)) <= 3][:3]
                keep += variants
        return list(dict.fromkeys(keep))

    def _assoc(self, token: str) -> list[str]:
        out: list[str] = []
        try:
            out = [r[0] for r in self.conn.execute("SELECT other FROM assoc WHERE token=? ORDER BY w DESC LIMIT 2", (token,))]
        except sqlite3.OperationalError:  # map written by an earlier version
            pass
        if len(out) < 2 and len(token) >= 6:  # a shorter stem present in the corpus (admin for administracao), most common first
            for (stem,) in self.conn.execute(
                    "SELECT token FROM vocab WHERE ? LIKE token || '%' AND length(token) >= 5 AND token != ? ORDER BY df DESC, token LIMIT 2", (token, token)):
                if stem not in out and len(out) < 2:
                    out.append(stem)
        return out

    def _idf(self, toks: list[str]) -> dict[str, tuple[float, bool]]:
        """token -> (idf weight, is_informative). Rare words weigh more; very common ones are dropped."""
        total = max(1, int(store.meta(self.conn, "nodes", "1") or 1))
        out = {}
        for t in toks:
            r = self.conn.execute("SELECT df FROM vocab WHERE token=?", (t,)).fetchone()
            df = r[0] if r else 1
            out[t] = (1.0, df / total <= 0.3)  # idf weighting was tried and lowered recall on both sets; only the common-word drop stays
        return out

    def _search(self, toks: list[str], limit: int = 40) -> list[tuple[str, float]]:
        if store.meta(self.conn, "fts") == "1":
            q = " OR ".join(f'"{re.sub(r"[^0-9a-z]", "", t)}"*' for t in toks if re.sub(r"[^0-9a-z]", "", t))
            if not q:
                return []
            rows = self.conn.execute("SELECT node_id, bm25(fts, 4.0, 1.0) AS s FROM fts WHERE fts MATCH ? ORDER BY s LIMIT ?", (q, limit)).fetchall()
            found = [(r[0], r[1]) for r in rows]
            seen = {f[0] for f in found}
            for t in toks:  # compound names such as criarreserva.php: FTS prefixes miss the second word
                if len(t) >= 4 and t.isalnum():
                    for r in self.conn.execute("SELECT id FROM nodes WHERE kind IN ('file','function','class','method','doc') AND lower(label) LIKE ? LIMIT 15", (f"%{t}%",)):
                        if r[0] not in seen:
                            seen.add(r[0])
                            found.append((r[0], 0.0))
            return found
        rows = []
        for n in self.conn.execute("SELECT id, label, body FROM nodes").fetchall():
            hay = fold_text(n["label"] + " " + n["body"])
            hits = sum(1 for t in toks if t in hay)
            if hits:
                rows.append((n["id"], -float(hits)))
        return sorted(rows, key=lambda x: x[1])[:limit]

    def query(self, text: str, budget: int = 1500, dfs: bool = False, top: int = 5, depth: int = 2, min_cov: float = 0.4, code: int = 10,
              dense: bool | None = None, dense_url: str = dense_search.DEFAULT_URL) -> Result:
        if budget < 1:
            raise ValueError("budget must be at least 1 token")
        ok, why = guard.query_safety(text)
        if not ok:
            raise guard.GuardError(f"query refused: {why}")
        dhits, dnote = [], ""
        if dense is None:
            dense = bool(store.meta(self.conn, "dense_model"))  # a map that was embedded is searched by meaning too
        if dense:  # a local embedding model widens the search; when it cannot answer, the plain search still does
            try:
                dhits, dnote = dense_search.search(self.conn, text, dense_url)
            except dense_search.DenseError as exc:
                dnote = f"dense unavailable ({exc})"
        raw = store.tokenize(text)
        toks = self._expand(raw)
        if not toks and not dhits:
            return self._abstain("no query word appears in this map's vocabulary" + (f"; {dnote}" if dnote else ""), budget)
        idf = self._idf(toks)
        informative = [t for t in toks if idf[t][1]]  # words that appear in more than ~30% of nodes say nothing
        if informative:
            toks = informative
        weight = {t: idf[t][0] for t in toks}
        alts = {t: self._assoc(t) for t in toks}
        cands = []
        for nid, bm in self._search(list(dict.fromkeys(toks + [a for v in alts.values() for a in v]))):
            n = self.node(nid)
            if not n or n["kind"] == "external":
                continue
            hay = set(store.tokenize(f"{n['label']} {n['body']} {n['file']}", keep_stop=True))
            row = self.conn.execute("SELECT tokens FROM fts WHERE node_id=?", (nid,)).fetchone() if store.meta(self.conn, "fts") == "1" else None
            if row:
                hay |= set(row[0].split())
            def has(w: str) -> bool:
                return w in hay or (len(w) >= 4 and any(w in h for h in hay))

            # a word the node lacks still earns partial credit through a learned association (0.7)
            cov = sum(weight[t] * (1.0 if has(t) else self.ASSOC_CREDIT if any(has(a) for a in alts[t]) else 0.0) for t in toks) / sum(weight.values())
            if cov >= min_cov:
                if n["file"] in self.generated:
                    cov *= 0.7  # generated stubs rank after the hand-written code that shares their names
                cands.append((cov, bm, nid))
        known = {c[2] for c in cands}
        for nid, sim in dhits:
            n = self.node(nid)
            if n and n["kind"] != "external" and nid not in known:
                cands.append((min(1.0, sim), 0.0, nid))  # found by meaning only
        if not cands:
            return self._abstain("matches are too weak (fewer than 40% of the query words co-occur)" + (f"; {dnote}" if dnote else ""), budget)
        defs = ("function", "class", "method")  # ties go to the definition, not to the file or page that mentions it
        cands.sort(key=lambda x: (-round(x[0], 2), 0 if self.node(x[2])["kind"] in defs else 1, x[1], x[2]))
        if dhits:
            # meaning reorders the word matches (reciprocal rank fusion) and fills the slots after them; it never displaces one
            sem = {nid: i for i, (nid, _) in enumerate(dhits)}
            words = [c for c in cands if c[2] in known]
            rank = {c[2]: i for i, c in enumerate(words)}
            words.sort(key=lambda c: (-(1 / (60 + rank[c[2]]) + (1 / (60 + sem[c[2]]) if c[2] in sem else 0.0)), rank[c[2]]))
            cands = words + sorted((c for c in cands if c[2] not in known), key=lambda c: sem[c[2]])
        seeds = cands[:top]
        score: dict[str, float] = {}
        why: dict[str, str] = {}
        for rank, (cov, _, nid) in enumerate(seeds):
            score[nid] = cov / (1 + 0.25 * rank)
            why[nid] = "match"
        if dfs:
            self._dfs(seeds[0][2], score, why, depth=max(depth, 4))
        else:
            self._bfs([s[2] for s in seeds], score, why, depth)
        order = sorted(score, key=lambda k: (-score[k], k))
        stale = self._stale(list(dict.fromkeys(self.node(k)["file"] for k in order[:25] if self.node(k)["file"])))
        lines = [f"# kmap | tokens: {', '.join(t + (' (~' + '/'.join(alts[t]) + ')' if alts[t] else '') for t in toks)}" + (" | dfs" if dfs else "") + (f" | {dnote}" if dnote else "")]
        if stale:
            lines.append(f"! changed since the map was built: {', '.join(sorted(stale)[:6])} (line numbers may be off; run `kmap build` or read the file)")
        used = store.est_tokens("\n".join(lines))
        items = []
        omitted = 0
        with_code = 0
        for nid in order:
            n = self.node(nid)
            head = f"{self.where(nid)} {n['kind']} {n['label']} [{why[nid]}]"
            if n["body"] and n["kind"] != "file":
                head += f"\n    {n['body'][:110]}"
            block = head
            if code and with_code < 3 and n["kind"] in ("function", "class", "method") and n["file"] not in stale:
                snippet = self._code(n, code)
                if snippet:
                    block = head + "\n" + snippet
                    with_code += 1  # source for the first three symbols only: more would bury the answer
            cost = store.est_tokens(block) + 1
            if used + cost > budget and block is not head:
                block, cost = head, store.est_tokens(head) + 1  # keep the item, drop its code, when the code does not fit
            if used + cost > budget:
                if not items and budget - used > 4:
                    block = block[: 3 * (budget - used) - 4]
                    items.append({"id": nid, "file": n["file"], "line": n["line"], "kind": n["kind"], "label": n["label"], "score": score[nid]})
                    lines.append(block)
                    used = store.est_tokens("\n".join(lines))
                omitted = len(order) - len(items)
                break
            items.append({"id": nid, "file": n["file"], "line": n["line"], "kind": n["kind"], "label": n["label"], "score": score[nid]})
            lines.append(block)
            used += cost
        text_out = "\n".join(lines)
        if omitted and store.est_tokens(text_out + f"\n-- {omitted} more, raise --budget") <= budget:
            text_out += f"\n-- {omitted} more, raise --budget"
        text_out = _fit(text_out, budget)
        return Result(text_out, False, store.est_tokens(text_out), items)

    # ---- freshness and verbatim code
    def _stale(self, files: list[str]) -> set[str]:
        """Files whose bytes differ from the map (changed or deleted). A touched-only file is not stale."""
        stale: set[str] = set()
        for f in files[:50]:
            row = self.conn.execute("SELECT hash, size, mtime_ns FROM files WHERE path=?", (f,)).fetchone()
            if not row:
                continue
            p = self.root / f
            try:
                st = p.stat()
                if row["mtime_ns"] and st.st_size == row["size"] and st.st_mtime_ns == row["mtime_ns"]:
                    continue
                import hashlib
                if hashlib.blake2b(p.read_bytes(), digest_size=16).hexdigest() != row["hash"]:
                    stale.add(f)
            except OSError:
                stale.add(f)
        return stale

    def _code(self, n: dict, lines: int) -> str:
        """Verbatim source of a symbol, clipped at the next symbol of the same file."""
        p = self.root / n["file"]
        try:
            p.resolve().relative_to(self.root)
            if guard._is_link(p) or not p.is_file():
                return ""
            src = p.read_text(encoding="utf-8", errors="replace").split("\n")
        except (OSError, ValueError):
            return ""
        start = max(1, n["line"] or 1)
        nxt = self.conn.execute("SELECT MIN(line) FROM nodes WHERE file=? AND line>? AND kind IN ('function','class','method')", (n["file"], start)).fetchone()[0]
        end = min(start + lines - 1, (nxt - 1) if nxt else len(src), len(src))
        return "\n".join("    | " + l.rstrip()[:160] for l in src[start - 1:end])

    # ---- structure commands
    def cycles(self) -> list[list[str]]:
        return json.loads(store.meta(self.conn, "analysis", "{}")).get("cycles", [])

    def implementations(self, name: str) -> list[str]:
        return self._rel_lines(name, "inherits", True)

    def affected(self, files: list[str], depth: int = 5, filt: str | None = None) -> tuple[list[str], list[str]]:
        """Test files that depend on the given files (reverse walk over imports, calls, inheritance)."""
        known = {r[0] for r in self.conn.execute("SELECT DISTINCT file FROM nodes WHERE file<>''")}
        start = [f.replace("\\", "/").lstrip("./") if f.startswith(".\\") or f.startswith("./") else f.replace("\\", "/") for f in files]
        unknown = [f for f in start if f not in known]
        file_of = {r[0]: r[1] for r in self.conn.execute("SELECT id, file FROM nodes")}
        radj: dict[str, set[str]] = defaultdict(set)
        for r in self.conn.execute("SELECT source, relation, target FROM edges WHERE relation IN ('imports','calls','inherits')"):
            if (r[0], r[1], r[2]) in self.hidden:
                continue
            a, b = file_of.get(r[0]), file_of.get(r[2])
            if a and b and a != b:
                radj[b].add(a)
        seen = {f: 0 for f in start if f in known}
        q = deque(seen)
        while q:
            cur = q.popleft()
            if seen[cur] >= depth:
                continue
            for src in radj.get(cur, ()):
                if src not in seen:
                    seen[src] = seen[cur] + 1
                    q.append(src)
        return sorted(f for f in seen if _is_test(f, filt)), unknown

    @staticmethod
    def _abstain(reason: str, budget: int) -> Result:
        t = _fit(f"ABSTAIN: {reason}. The map has no evidence for this question; search the files directly.", budget)
        return Result(t, True, store.est_tokens(t))

    def _bfs(self, start: list[str], score: dict, why: dict, depth: int) -> None:
        frontier = list(start)
        for _ in range(depth):
            nxt = []
            for nid in frontier:
                es = sorted(self.edges_for(nid), key=lambda e: (not e["pinned"], -e["confidence"], e["source"], e["target"]))
                taken = 0
                for e in es:
                    if taken >= 8 and not e["pinned"]:
                        continue
                    other = e["target"] if e["source"] == nid else e["source"]
                    n = self.node(other)
                    if not n or n["kind"] == "external":
                        continue
                    s = score[nid] * 0.5 * e["confidence"] * (1.5 if e["pinned"] else 1.0)
                    if s > score.get(other, 0):
                        if other not in score:
                            nxt.append(other)
                        score[other] = s
                        why[other] = f"{phrase(e['relation'], e['source'] == other)} {self.node(nid)['label']} {e['tier']} {e['confidence']}"
                    taken += 1
            frontier = nxt

    def _dfs(self, start: str, score: dict, why: dict, depth: int) -> None:
        cur, seen = start, {start}
        for _ in range(depth):
            es = [e for e in self.edges_for(cur) if (e["target"] if e["source"] == cur else e["source"]) not in seen]
            es = [e for e in es if (self.node(e["target"] if e["source"] == cur else e["source"]) or {"kind": "external"})["kind"] != "external"]
            if not es:
                return
            e = max(es, key=lambda e: (e["pinned"], e["confidence"], e["source"], e["target"]))
            other = e["target"] if e["source"] == cur else e["source"]
            score[other] = score[cur] * 0.8 * e["confidence"]
            why[other] = f"{phrase(e['relation'], e['source'] == other)} {self.node(cur)['label']} {e['tier']} {e['confidence']}"
            seen.add(other)
            cur = other

    # ---- terse structural lookups (file:line output)
    def definition(self, name: str) -> list[str]:
        return [f"{self.where(n['id'])} {n['kind']} {n['label']}" for n in self._need(name) if n["kind"] != "external"]

    def _rel_lines(self, name: str, relation: str, incoming: bool) -> list[str]:
        out = []
        for n in self._need(name)[:3]:
            for e in self.edges_for(n["id"]):
                if e["relation"] != relation or (e["target"] if incoming else e["source"]) != n["id"]:
                    continue
                s, t = self.node(e["source"]), self.node(e["target"])
                out.append(f"{e['file']}:{e['line']} {s['label']} -> {t['label']} [{e['tier']} {e['confidence']}]")
        return sorted(dict.fromkeys(out))

    def callers(self, name: str) -> list[str]:
        return self._rel_lines(name, "calls", True)

    def callees(self, name: str) -> list[str]:
        return self._rel_lines(name, "calls", False)

    def importers(self, name: str) -> list[str]:
        return self._rel_lines(name, "imports", True)

    def _reverse(self, name: str, depth: int) -> dict[str, tuple]:
        """file -> (hops, relation, tier, confidence, evidence file, evidence line) for the edge that first reached it."""
        start: set[str] = set()
        for n in self._need(name)[:3]:
            start.add(n["id"])
            if n["kind"] in ("file", "doc"):
                start |= {r[0] for r in self.conn.execute("SELECT id FROM nodes WHERE file=?", (n["file"],))}
        seen = {s: 0 for s in start}
        q = deque(start)
        files: dict[str, tuple] = {}
        own = {self.node(s)["file"] for s in start if self.node(s)}
        while q:
            cur = q.popleft()
            if seen[cur] >= depth:
                continue
            for e in self.edges_for(cur):
                if e["target"] != cur:
                    continue
                src = e["source"]
                if src in seen:
                    continue
                seen[src] = seen[cur] + 1
                q.append(src)
                n = self.node(src)
                if n and n["file"] and n["file"] not in own:
                    old = files.get(n["file"])
                    if old is None or seen[src] < old[0]:
                        files[n["file"]] = (seen[src], e["relation"], e["tier"], e["confidence"], e["file"], e["line"])
        return files

    def _reverse_files(self, name: str, depth: int) -> dict[str, int]:
        return {f: v[0] for f, v in self._reverse(name, depth).items()}

    def tests(self, name: str) -> list[str]:
        return sorted(f for f in self._reverse_files(name, 3) if TEST_RE.search(f))

    def impact(self, name: str, depth: int = 3) -> str:
        found = self._reverse(name, depth)
        kinds = {r["path"]: r["kind"] for r in self.conn.execute("SELECT path, kind FROM files")}
        groups: dict[str, list[tuple[str, tuple]]] = defaultdict(list)
        for f, v in found.items():
            groups["Tests" if TEST_RE.search(f) else ("Docs" if kinds.get(f) == "doc" else "Code")].append((f, v))
        head = f"impact of {name}: {len(found)} files reach it within {depth} hops ({', '.join(f'{k.lower()} {len(v)}' for k, v in sorted(groups.items())) or 'none'})"
        out = [head]
        for k in ("Code", "Tests", "Docs"):
            for f, (hops, rel, tier, conf, ef, el) in sorted(groups.get(k, []), key=lambda x: (x[1][0], x[0]))[:12]:
                out.append(f"  {k}: {f} ({hops}) {phrase(rel, True)} {tier} {conf} at {ef}:{el}")
        return "\n".join(out)

    def outline(self, file: str) -> list[str]:
        rows = self.conn.execute("SELECT line, kind, label FROM nodes WHERE file=? AND kind NOT IN ('file','doc') ORDER BY line, id", (file,)).fetchall()
        if not rows:
            raise LookupError(f"no symbols for {file!r}; use the path exactly as `kmap detect` lists it")
        return [f"{r['line']} {r['kind']} {r['label']}" for r in rows]

    def path(self, a: str, b: str, max_nodes: int = 5000) -> str:
        na, nb = self._need(a)[0], self._need(b)[0]
        dist, prev = {na["id"]: 0.0}, {}
        heap = [(0.0, na["id"])]
        while heap and len(dist) < max_nodes:
            d, cur = heapq.heappop(heap)
            if cur == nb["id"]:
                break
            if d > dist.get(cur, 1e9):
                continue
            for e in self.edges_for(cur):
                other = e["target"] if e["source"] == cur else e["source"]
                nd = d + 1.0 / max(e["confidence"], 0.1) - (0.2 if e["pinned"] else 0.0)
                if nd < dist.get(other, 1e9):
                    dist[other], prev[other] = nd, (cur, e)
                    heapq.heappush(heap, (nd, other))
        if nb["id"] not in prev and na["id"] != nb["id"]:
            return f"no path between {na['label']} and {nb['label']} in this map"
        chain, cur = [], nb["id"]
        while cur != na["id"]:
            p, e = prev[cur]
            s, t = self.node(e["source"]), self.node(e["target"])
            chain.append(f"{s['label']} --{e['relation']}--> {t['label']} [{e['tier']} {e['confidence']}] {e['file']}:{e['line']}")
            cur = p
        return "\n".join(reversed(chain))

    def explain(self, name: str) -> str:
        hits = self._need(name)
        n = hits[0]
        out = [f"{self.where(n['id'])} {n['kind']} {n['label']} | community {n['community']} | degree {n['degree']}"]
        if len(hits) > 1:
            out.append(f"also matches: {', '.join(h['id'] for h in hits[1:4])}")
        if n["body"]:
            out.append(f"  {n['body'][:200]}")
        by: dict[str, list[str]] = defaultdict(list)
        for e in self.edges_for(n["id"], structural=True):
            outgoing = e["source"] == n["id"]
            other = self.node(e["target"] if outgoing else e["source"])
            by[f"{e['relation']} {'->' if outgoing else '<-'}"].append(f"{other['label']} [{e['tier']}]")
        for k in sorted(by):
            v = by[k]
            out.append(f"  {k} ({len(v)}): " + ", ".join(v[:6]) + (" ..." if len(v) > 6 else ""))
        return "\n".join(out)

    # ---- health
    def health(self) -> dict:
        c = self.conn
        stats = json.loads(store.meta(c, "stats", "{}"))
        analysis = json.loads(store.meta(c, "analysis", "{}"))
        stale, deleted = [], []
        import hashlib
        for r in c.execute("SELECT path, hash FROM files"):
            p = self.root / r["path"]
            if not p.is_file():
                deleted.append(r["path"])
            elif hashlib.blake2b(p.read_bytes(), digest_size=16).hexdigest() != r["hash"]:
                stale.append(r["path"])
        known = {r[0] for r in c.execute("SELECT path FROM files")}
        new = sorted(f.path for f in detect.detect(self.root).files if f.path not in known)
        built_with = store.meta(c, "extractor").partition("+")[2]
        return {"syntax_trees": built_with, "syntax_trees_now": tsadapt.signature(),
                "nodes": stats.get("nodes"), "edges": stats.get("edges"), "tiers": analysis.get("tiers", {}),
                "stale_files": sorted(stale), "deleted_files": sorted(deleted), "new_files": new,
                "unresolved": [dict(r) for r in c.execute("SELECT file, line, target, reason FROM unresolved LIMIT 15")],
                "unresolved_total": stats.get("unresolved", 0), "ambiguous_edges": analysis.get("tiers", {}).get("ambiguous", 0),
                "orphan_files": analysis.get("orphan_count", 0), "cycles": analysis.get("cycles", []),
                "parse_errors": stats.get("parse_errors", 0), "stale_semantic": stats.get("stale_semantic", 0),
                "search_mode": "fts5+graph" if store.meta(c, "fts") == "1" else "like+graph (FTS5 unavailable)"}


def _is_test(path: str, filt: str | None) -> bool:
    """Test-file predicate: a glob given by the user (name at any depth, folder at any depth, or /anchored), else the default rule."""
    if not filt:
        return bool(TEST_RE.search(path))
    if filt.startswith("/"):
        return fnmatch.fnmatchcase(path, filt.lstrip("/"))
    if "/" in filt:
        return fnmatch.fnmatchcase(path, filt) or fnmatch.fnmatchcase(path, "*/" + filt)
    return fnmatch.fnmatchcase(path.rsplit("/", 1)[-1], filt)


def fold_text(s: str) -> str:
    return store.fold(s)


# ---------------------------------------------------------------- evaluation
def evaluate(root: Path, golden: list[tuple[str, list[str]]], k: int = 5, budget: int = 1500, out_name: str = "kmap-out") -> dict:
    with Kmap.open(root, out_name) as km:
        return _evaluate(km, golden, k, budget)


def _evaluate(km: "Kmap", golden: list[tuple[str, list[str]]], k: int, budget: int) -> dict:
    files = [(r["path"]) for r in km.conn.execute("SELECT path FROM files")]
    texts = {f: (km.root / f).read_text(encoding="utf-8", errors="replace").splitlines() for f in files if (km.root / f).is_file()}

    def score(ranked: list[str], expected: list[str]) -> tuple[float, float]:
        top = ranked[:k]
        rec = sum(1 for e in expected if e in top) / len(expected)
        rr = next((1.0 / (i + 1) for i, f in enumerate(ranked) if f in expected), 0.0)
        return rec, rr

    agg = {"kmap": [0.0, 0.0, 0], "grep": [0.0, 0.0, 0]}
    cases = []
    for question, expected in golden:
        res = km.query(question, budget=budget)
        ranked = list(dict.fromkeys(i["file"] for i in res.items if i["file"]))
        kr, km_rr = score(ranked, expected)
        words = [w for w in store.tokenize(question) if len(w) >= 3]
        counts: dict[str, int] = defaultdict(int)
        cost = 0
        for f, lines in texts.items():
            for n, line in enumerate(lines, 1):
                fl = store.fold(line)
                if any(w in fl for w in words):
                    counts[f] += 1
                    cost += store.est_tokens(f"{f}:{n}:{line}")
        gr, g_rr = score(sorted(counts, key=lambda f: (-counts[f], f)), expected)
        agg["kmap"][0] += kr; agg["kmap"][1] += km_rr; agg["kmap"][2] += res.tokens
        agg["grep"][0] += gr; agg["grep"][1] += g_rr; agg["grep"][2] += cost
        cases.append({"question": question, "expected": expected, "kmap_files": ranked[:k], "kmap_tokens": res.tokens,
                      "grep_files_matched": len(counts), "grep_tokens": cost, "abstained": res.abstained})
    n = max(1, len(golden))
    return {"n": len(golden), "k": k, "budget": budget,
            "kmap": {"recall": round(agg["kmap"][0] / n, 3), "mrr": round(agg["kmap"][1] / n, 3), "tokens": round(agg["kmap"][2] / n)},
            "grep": {"recall": round(agg["grep"][0] / n, 3), "mrr": round(agg["grep"][1] / n, 3), "tokens": round(agg["grep"][2] / n)},
            "cases": cases}
