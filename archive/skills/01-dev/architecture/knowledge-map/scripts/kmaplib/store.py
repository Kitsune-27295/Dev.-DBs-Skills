"""SQLite store: schema, connection, tokenizer shared by build and query."""
from __future__ import annotations

import functools
import re
import sqlite3
import unicodedata
from pathlib import Path

from . import SCHEMA_VERSION

DB_NAME = "kmap.db"
STOP = frozenset("""a an the of to in on for and or is are was be do does did how what where which who why when with from by at as it this that
these those i me my we you your de da do das dos o os as um uma que como onde qual quais para por com em no na nos nas se ao e ou pela pelo pelas pelos num numa sobre entre""".split())
TIERS = ("extracted", "inferred", "ambiguous")
CONFIDENCE = {"extracted": {1.0}, "inferred": {0.6, 0.7, 0.8, 0.9}, "ambiguous": {0.3, 0.4}}

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS files(path TEXT PRIMARY KEY, hash TEXT NOT NULL, kind TEXT, size INTEGER, facts TEXT NOT NULL,
  mtime_ns INTEGER DEFAULT 0, generated INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS nodes(id TEXT PRIMARY KEY, kind TEXT NOT NULL, label TEXT NOT NULL, file TEXT, line INTEGER,
  community INTEGER DEFAULT -1, degree INTEGER DEFAULT 0, body TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS edges(source TEXT NOT NULL, relation TEXT NOT NULL, target TEXT NOT NULL,
  tier TEXT NOT NULL CHECK (tier IN ('extracted','inferred','ambiguous')),
  confidence REAL NOT NULL CHECK (confidence >= 0 AND confidence <= 1),
  file TEXT, line INTEGER, origin TEXT, note TEXT DEFAULT '', PRIMARY KEY(source, relation, target));
CREATE INDEX IF NOT EXISTS edges_t ON edges(target);
CREATE TABLE IF NOT EXISTS unresolved(file TEXT, line INTEGER, target TEXT, reason TEXT);
CREATE TABLE IF NOT EXISTS vocab(token TEXT PRIMARY KEY, df INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS assoc(token TEXT NOT NULL, other TEXT NOT NULL, w REAL NOT NULL, PRIMARY KEY(token, other)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS sem_files(file TEXT PRIMARY KEY, hash TEXT NOT NULL, lines_read INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS sem_nodes(id TEXT PRIMARY KEY, kind TEXT, label TEXT, file TEXT, line INTEGER, body TEXT);
CREATE TABLE IF NOT EXISTS sem_edges(source TEXT, relation TEXT, target TEXT, tier TEXT, confidence REAL, file TEXT,
  line INTEGER, note TEXT, PRIMARY KEY(source, relation, target));
"""


@functools.lru_cache(maxsize=262144)
def fold(text: str) -> str:
    if text.isascii():  # no accents to strip: plain lowercase is identical and much cheaper
        return text.lower()
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c)).lower()


_SPLIT = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+")
_CHUNKS = re.compile(r"[^0-9A-Za-zÀ-ÿ]+")


@functools.lru_cache(maxsize=131072)
def _tokens(text: str, keep_stop: bool) -> tuple[str, ...]:
    out: list[str] = []
    for chunk in _CHUNKS.split(text):
        if not chunk:
            continue
        parts = _SPLIT.findall(chunk) if chunk.isascii() else [chunk]
        for p in parts + ([chunk] if len(parts) > 1 else []):
            t = fold(p)
            if len(t) >= 2 and (keep_stop or t not in STOP):
                out.append(t)
    return tuple(out)


def tokenize(text: str, keep_stop: bool = False) -> list[str]:
    """Split identifiers and prose into folded lowercase tokens (snake_case, camelCase, paths)."""
    return list(_tokens(text, keep_stop))


def est_tokens(text: str) -> int:
    return max(1, (len(text) + 2) // 3)


def db_path(out: Path) -> Path:
    return Path(out) / DB_NAME


def connect(path: Path, create: bool = False) -> sqlite3.Connection:
    if not create and not Path(path).is_file():
        raise FileNotFoundError(f"no map at {path}: run `kmap build` first")
    conn = sqlite3.connect(str(path), timeout=15)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    if create:
        conn.executescript(SCHEMA)
        have = {r[1] for r in conn.execute("PRAGMA table_info(files)")}
        for col in ("mtime_ns", "generated"):  # maps written by an earlier version of the tool
            if col not in have:
                conn.execute(f"ALTER TABLE files ADD COLUMN {col} INTEGER DEFAULT 0")
        try:
            conn.execute("CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(tokens, body, node_id UNINDEXED)")
            conn.execute("INSERT OR REPLACE INTO meta VALUES('fts','1')")
        except sqlite3.OperationalError:
            conn.execute("INSERT OR REPLACE INTO meta VALUES('fts','0')")
        conn.execute("INSERT OR IGNORE INTO meta VALUES('schema', ?)", (str(SCHEMA_VERSION),))
        conn.commit()
    return conn


def meta(conn: sqlite3.Connection, key: str, default: str = "") -> str:
    row = conn.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
    return row[0] if row else default
