"""Optional dense embeddings from a local embedding service (an Ollama-style `/api/embed` on the loopback interface).

Nothing here runs unless the user asks (`kmap embed`, `query --dense`). The service is never remote: any address that is not
127.0.0.1, localhost or ::1 is refused before a connection is made. Vectors live next to the map, one per node, keyed by a
hash of the node's text, so a node whose text changed is ignored until it is embedded again."""
from __future__ import annotations

import hashlib
import json
import math
import sqlite3
import urllib.error
import urllib.parse
import urllib.request
from operator import mul

from . import guard, store

DEFAULT_URL = "http://127.0.0.1:11434"
KINDS = ("file", "doc", "heading", "class", "function", "method")
LOOPBACK = {"127.0.0.1", "localhost", "::1"}
MIN_SIMILARITY = 0.45
TOP = 20
TEXT_CHARS = 700

def pack(v: list[float]) -> bytes:
    """Unit length, one signed byte per dimension: a quarter of the space of 32-bit floats and the same ranking."""
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return bytes((max(-127, min(127, round(x / n * 127))) & 0xFF) for x in v)


SCHEMA = "CREATE TABLE IF NOT EXISTS nvec(id TEXT PRIMARY KEY, h TEXT NOT NULL, vec BLOB NOT NULL) WITHOUT ROWID"


class DenseError(Exception):
    """The embedding service could not answer."""


def check_url(url: str) -> str:
    """The address to call. `localhost` is pinned to 127.0.0.1 so a changed hosts file or DNS answer cannot send it elsewhere."""
    p = urllib.parse.urlparse(url)
    if p.scheme != "http" or (p.hostname or "") not in LOOPBACK:
        raise guard.GuardError(f"embedding service {url!r} refused: only http on 127.0.0.1, localhost or ::1 is allowed")
    host = "127.0.0.1" if p.hostname == "localhost" else p.hostname
    if ":" in host:
        host = f"[{host}]"
    return f"http://{host}" + (f":{p.port}" if p.port else "") + p.path.rstrip("/")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # an answer that points elsewhere is an error, never a second request


def embed_texts(texts: list[str], model: str, url: str = DEFAULT_URL, timeout: float = 300.0) -> list[list[float]]:
    base = check_url(url)
    req = urllib.request.Request(f"{base}/api/embed", data=json.dumps({"model": model, "input": texts}).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect)  # no system proxy, no redirects
    try:
        with opener.open(req, timeout=timeout) as r:
            data = json.loads(r.read(64_000_000))
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise DenseError(f"{type(exc).__name__}: {exc}") from exc
    vecs = data.get("embeddings") if isinstance(data, dict) else None
    if not isinstance(vecs, list) or len(vecs) != len(texts) or not all(isinstance(v, list) and v for v in vecs):
        raise DenseError("the service returned an unexpected shape")
    return vecs


def node_text(n) -> str:
    return f"{n['label']}\n{(n['body'] or '')[:TEXT_CHARS]}\n{n['file'] or ''}"


def text_hash(text: str) -> str:
    return hashlib.blake2b(text.encode("utf-8"), digest_size=8).hexdigest()


def index(conn: sqlite3.Connection, model: str, url: str = DEFAULT_URL, batch: int = 16, limit: int | None = None) -> dict:
    """Embed every node whose text has no current vector; drop vectors of nodes that no longer exist."""
    conn.execute(SCHEMA)
    marks = ",".join("?" * len(KINDS))
    nodes = conn.execute(f"SELECT id, label, body, file FROM nodes WHERE kind IN ({marks}) ORDER BY id", KINDS).fetchall()
    have = {r[0]: r[1] for r in conn.execute("SELECT id, h FROM nvec")}
    todo = []
    for n in nodes:
        text = node_text(n)
        h = text_hash(text)
        if have.get(n["id"]) != h:
            todo.append((n["id"], h, text))
    if limit is not None:
        todo = todo[:limit]
    prior = store.meta(conn, "dense_model")
    if prior and prior != model:  # vectors of two models are not comparable
        conn.execute("DELETE FROM nvec")
        todo = [(n["id"], text_hash(node_text(n)), node_text(n)) for n in nodes][: limit or len(nodes)]
    done = 0
    for i in range(0, len(todo), batch):
        part = todo[i:i + batch]
        vecs = embed_texts([t for _, _, t in part], model, url)
        with conn:
            conn.executemany("INSERT OR REPLACE INTO nvec VALUES(?,?,?)", [(nid, h, pack(v)) for (nid, h, _), v in zip(part, vecs)])
            conn.execute("INSERT OR REPLACE INTO meta VALUES('dense_model', ?)", (model,))
        done += len(part)
    live = {n["id"] for n in nodes}
    gone = [(i,) for i in have if i not in live]
    with conn:
        conn.executemany("DELETE FROM nvec WHERE id=?", gone)
        conn.execute("INSERT OR REPLACE INTO meta VALUES('dense_model', ?)", (model,))
    return {"embedded": done, "reused": len(nodes) - len(todo), "removed": len(gone), "model": model}


def search(conn: sqlite3.Connection, text: str, url: str = DEFAULT_URL, top: int = TOP) -> tuple[list[tuple[str, float]], str]:
    """(node id, cosine) best first, and a note for the answer header. Raises DenseError when it cannot answer."""
    model = store.meta(conn, "dense_model")
    if not model:
        raise DenseError("no embeddings in this map: run `kmap embed --model <name>` first")
    try:
        rows = conn.execute("SELECT id, h, vec FROM nvec").fetchall()
    except sqlite3.OperationalError as exc:
        raise DenseError("no embeddings in this map: run `kmap embed --model <name>` first") from exc
    if not rows:
        raise DenseError("no embeddings in this map: run `kmap embed --model <name>` first")
    q = memoryview(pack(embed_texts([text], model, url)[0])).cast("b")
    qn = math.sqrt(sum(x * x for x in q)) or 1.0
    scored = []
    for nid, h, vec in rows:
        b = memoryview(vec).cast("b")
        if len(b) != len(q):
            raise DenseError("the stored vectors and the model's answer differ in size: embed again")
        bn = math.sqrt(sum(x * x for x in b)) or 1.0
        s = sum(map(mul, q, b)) / (qn * bn)
        if s >= MIN_SIMILARITY:
            scored.append((s, nid, h))
    scored.sort(key=lambda x: (-x[0], x[1]))
    out = []
    for s, nid, h in scored[: top * 3]:
        n = conn.execute("SELECT id, label, body, file FROM nodes WHERE id=?", (nid,)).fetchone()
        if n and text_hash(node_text(n)) == h:  # a node edited since it was embedded is not trusted
            out.append((nid, s))
        if len(out) >= top:
            break
    return out, f"dense: {model}, {len(rows)} vectors"
