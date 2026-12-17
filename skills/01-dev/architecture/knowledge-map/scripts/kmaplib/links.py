"""Wikilink and Markdown-link parsing plus Obsidian-style target resolution. All scans are linear."""
from __future__ import annotations

import bisect
import posixpath
import re
import urllib.parse
from dataclasses import dataclass
from pathlib import PurePosixPath

_WIKI_RE = re.compile(r"(!?)\[\[([^\[\]\n]{1,300}?)\]\]")
_MD_RE = re.compile(r"""(!?)\[([^\]\n]{0,200})\]\((?:<([^>\n]{1,400})>|([^)\s]{1,400}))(?:\s+(?:"[^"\n]{0,200}"|'[^'\n]{0,200}'))?\)""")
_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
_BLANK = re.compile(r"[^\n]")


@dataclass(frozen=True)
class Link:
    target: str
    anchor: str
    kind: str  # wiki | markdown
    line: int


@dataclass(frozen=True)
class Resolution:
    status: str  # resolved | ambiguous | unresolved
    path: str | None = None
    candidates: tuple[str, ...] = ()


class LineIndex:
    """Offset to 1-based line number in O(log n), built once per text."""

    def __init__(self, text: str) -> None:
        self.nl = [i for i, c in enumerate(text) if c == "\n"]

    def of(self, pos: int) -> int:
        return bisect.bisect_left(self.nl, pos) + 1


def _blank(s: str) -> str:
    return _BLANK.sub(" ", s)


def blank_fences(text: str) -> str:
    """Blank fenced code blocks line by line (keeps offsets and line numbers)."""
    out, in_fence, mark = [], False, ""
    for line in text.split("\n"):
        m = line.lstrip()[:3]
        if m in ("```", "~~~"):
            if not in_fence:
                in_fence, mark = True, m
            elif m == mark:
                in_fence = False
            out.append(_blank(line))
        else:
            out.append(_blank(line) if in_fence else line)
    return "\n".join(out)


def _blank_inline(line: str) -> str:
    n, i, parts, last = len(line), 0, [], 0
    while i < n:
        if line[i] != "`":
            i += 1
            continue
        k = 1
        while i + k < n and line[i + k] == "`":
            k += 1
        run = "`" * k
        j = line.find(run, i + k)
        while j != -1 and ((j > 0 and line[j - 1] == "`") or (j + k < n and line[j + k] == "`")):
            j = line.find(run, j + 1)
        if j == -1:
            i += k
            continue
        parts.append(line[last:i])
        parts.append(_blank(line[i:j + k]))
        i = last = j + k
    parts.append(line[last:])
    return "".join(parts)


def strip_code(text: str) -> str:
    """Blank fenced blocks and inline code with spaces, keeping offsets and line numbers."""
    return "\n".join(_blank_inline(l) for l in blank_fences(text).split("\n"))


def normalize_target(target: str) -> str:
    cleaned = urllib.parse.unquote(target).replace("\\", "/").strip()
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    cleaned = cleaned.lstrip("/")
    if cleaned.lower().endswith(".md"):
        cleaned = cleaned[:-3]
    return cleaned.casefold()


def _split_anchor(raw: str) -> tuple[str, str]:
    return tuple(raw.split("#", 1)) if "#" in raw else (raw, "")  # type: ignore[return-value]


def extract_links(text: str) -> list[Link]:
    """Links outside code, each with its 1-based line."""
    clean = strip_code(text)
    ln = LineIndex(clean)
    out: list[Link] = []
    for m in _WIKI_RE.finditer(clean):
        body = m.group(2).replace("\\|", "|").split("|", 1)[0]
        target, anchor = _split_anchor(body.strip())
        out.append(Link(target, anchor, "wiki", ln.of(m.start())))
    for m in _MD_RE.finditer(clean):
        href = (m.group(3) or m.group(4) or "").strip()
        if not href or _SCHEME_RE.match(href) or href.startswith("#"):
            continue
        target, anchor = _split_anchor(href)
        out.append(Link(urllib.parse.unquote(target), urllib.parse.unquote(anchor), "markdown", ln.of(m.start())))
    return out


class LinkIndex:
    """Case-insensitive path/name resolver (full path, then relative, then bare name)."""

    def __init__(self, paths) -> None:
        self.paths = tuple(sorted(p.replace("\\", "/") for p in paths))
        self._full: dict[str, list[str]] = {}
        self._name: dict[str, list[str]] = {}
        for p in self.paths:
            self._full.setdefault(normalize_target(p), []).append(p)
            self._name.setdefault(normalize_target(PurePosixPath(p).name), []).append(p)

    @staticmethod
    def _best(cands: list[str], from_path: str | None) -> str:
        from_dir = PurePosixPath(from_path).parent.as_posix() if from_path else ""
        return min(cands, key=lambda p: (0 if from_dir and PurePosixPath(p).parent.as_posix() == from_dir else 1, len(p), p))

    def _hit(self, hits: list[str], from_path: str | None) -> Resolution | None:
        if len(hits) == 1:
            return Resolution("resolved", hits[0], tuple(hits))
        if len(hits) > 1:
            return Resolution("ambiguous", self._best(hits, from_path), tuple(hits))
        return None

    def resolve(self, target: str, from_path: str | None = None) -> Resolution:
        raw = urllib.parse.unquote(target).replace("\\", "/").strip()
        if not raw:
            return Resolution("resolved", from_path, (from_path,)) if from_path else Resolution("unresolved")
        base = PurePosixPath(from_path).parent.as_posix() if from_path else ""
        if raw.startswith(("./", "../")):
            if not from_path:
                return Resolution("unresolved")
            joined = posixpath.normpath(f"{base}/{raw}" if base != "." else raw)
            if joined.startswith(".."):
                return Resolution("unresolved")
            raw = joined
        elif from_path and "/" in raw and base not in ("", "."):
            rel = self._hit(self._full.get(normalize_target(posixpath.normpath(f"{base}/{raw}")), []), from_path)
            if rel:
                return rel
        keys = [normalize_target(raw)] + ([normalize_target(raw + ".md")] if raw.lower().endswith(".md") else [])
        for table in (self._full, self._name):
            for key in keys:
                hit = self._hit(table.get(key, []), from_path)
                if hit:
                    return hit
        return Resolution("unresolved")
