"""Definitions and imports for more languages, by pattern. Every edge built from these facts is tiered by the resolver
(`inferred` for definitions and name matches, `extracted` only for an include or require that names an existing file).

Table driven: a language is a row. Adding one is data, not code.
"""
from __future__ import annotations

import re

from .links import LineIndex

EXT = {".go": "go", ".java": "java", ".kt": "kotlin", ".kts": "kotlin", ".cs": "csharp", ".rs": "rust", ".rb": "ruby",
       ".swift": "swift", ".c": "c", ".h": "c", ".cpp": "cpp", ".cc": "cpp", ".cxx": "cpp", ".hpp": "cpp", ".scala": "scala",
       ".dart": "dart", ".lua": "lua"}
SOURCE_EXT = tuple(EXT)
_MODS = r"(?:(?:public|protected|private|internal|static|final|abstract|sealed|partial|open|override|virtual|async|suspend|inline|data|readonly|unsafe|extern|new|synchronized|native|default|case|implicit|const|fileprivate|mutating|operator|infix)\s+)"
_KEYWORDS = {"if", "while", "for", "switch", "return", "sizeof", "else", "catch", "do", "new", "delete", "case"}


def _r(p: str) -> re.Pattern:
    return re.compile(p, re.M)


# language -> (class patterns, function patterns, import patterns as (regex, style, group))
SPECS: dict[str, tuple[list, list, list]] = {
    "go": ([_r(r"^\s*type\s+(\w+)\s+(?:struct|interface)\b")], [_r(r"^\s*func\s+(?:\([^)]*\)\s*)?(\w+)\s*\(")],
           [(_r(r"^\s*import\s+\"([^\"]+)\""), "go", 1)]),
    "java": ([_r(r"^\s*" + _MODS + r"*(?:class|interface|enum|record)\s+(\w+)")],
             [_r(r"(?:^|[{;])[ \t]*" + _MODS + r"+(?:<[^>]+>\s+)?[\w<>\[\],.?]+\s+(\w+)\s*\(")], [(_r(r"^\s*import\s+(?:static\s+)?([\w.]+?)(?:\.\*)?\s*;"), "cls", 1)]),
    "kotlin": ([_r(r"^\s*" + _MODS + r"*(?:class|interface|object)\s+(\w+)")],
               [_r(r"(?:^|[{;])[ \t]*" + _MODS + r"*fun\s+(?:<[^>]+>\s+)?(?:[\w.<>?]+\.)?(\w+)\s*\(")], [(_r(r"^\s*import\s+([\w.]+)"), "cls", 1)]),
    "csharp": ([_r(r"^\s*" + _MODS + r"*(?:class|interface|struct|enum|record)\s+(\w+)")],
               [_r(r"(?:^|[{;])[ \t]*" + _MODS + r"+[\w<>\[\],.?]+\s+(\w+)\s*\(")], [(_r(r"^\s*using\s+(?:static\s+)?([\w.]+)\s*;"), "cls", 1)]),
    "rust": ([_r(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:struct|enum|trait|union)\s+(\w+)")],
             [_r(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?(?:const\s+)?(?:unsafe\s+)?fn\s+(\w+)")],
             [(_r(r"^\s*(?:pub\s+)?mod\s+(\w+)\s*;"), "mod", 1), (_r(r"^\s*(?:pub\s+)?use\s+([\w:]+)"), "rust", 1)]),
    "ruby": ([_r(r"^\s*(?:class|module)\s+([A-Z]\w*)")], [_r(r"^\s*def\s+(?:self\.)?(\w+[?!=]?)")],
             [(_r(r"require_relative\s+['\"]([^'\"]+)['\"]"), "relrb", 1), (_r(r"^\s*require\s+['\"]([^'\"]+)['\"]"), "ext", 1)]),
    "swift": ([_r(r"^\s*" + _MODS + r"*(?:class|struct|enum|protocol|extension|actor)\s+(\w+)")],
              [_r(r"(?:^|[{;])[ \t]*" + _MODS + r"*func\s+(\w+)")], [(_r(r"^\s*import\s+(\w+)"), "ext", 1)]),
    "c": ([_r(r"^\s*(?:typedef\s+)?(?:struct|union|enum)\s+(\w+)\s*(?:\{|$)")],
          [_r(r"^[A-Za-z_][\w\s\*&]*?[\s\*&](\w+)\s*\([^;{)]*\)\s*\{")],
          [(_r(r"^\s*#\s*include\s+\"([^\"]+)\""), "rel", 1), (_r(r"^\s*#\s*include\s+<([^>]+)>"), "ext", 1)]),
    "cpp": ([_r(r"^\s*(?:typedef\s+)?(?:struct|class|union|enum)\s+(\w+)\s*(?:[:{]|$)")],
            [_r(r"^[A-Za-z_][\w:<>,\*&\s]*?[\s\*&]((?:\w+::)*~?\w+)\s*\([^;{)]*\)\s*(?:const\s*)?(?:noexcept\s*)?\{")],
            [(_r(r"^\s*#\s*include\s+\"([^\"]+)\""), "rel", 1), (_r(r"^\s*#\s*include\s+<([^>]+)>"), "ext", 1)]),
    "scala": ([_r(r"^\s*" + _MODS + r"*(?:class|object|trait)\s+(\w+)")], [_r(r"(?:^|[{;])[ \t]*" + _MODS + r"*def\s+(\w+)")],
              [(_r(r"^\s*import\s+([\w.]+)"), "cls", 1)]),
    "dart": ([_r(r"^\s*(?:abstract\s+)?(?:class|mixin|enum|extension)\s+(\w+)")],
             [_r(r"^\s*(?:static\s+)?(?:Future<[^>]*>|Stream<[^>]*>|void|int|double|bool|String|num|dynamic|[A-Z]\w*(?:<[^>]*>)?\??)\s+(\w+)\s*\([^;{}]*\)\s*(?:async\*?\s*)?(?:\{|=>)")],
             [(_r(r"^\s*import\s+['\"]([^'\"]+)['\"]"), "dart", 1)]),
    "lua": ([], [_r(r"^\s*(?:local\s+)?function\s+(?:[\w.]+[.:])?(\w+)\s*\(")], [(_r(r"require\s*\(?\s*['\"]([^'\"]+)['\"]\s*\)?"), "lua", 1)]),
}


def _blank(text: str, lang: str) -> str:
    from .extract import blank_comments
    if lang == "lua":
        return re.sub(r"--[^\n]*", lambda m: " " * len(m.group(0)), text)
    return blank_comments(text, hash_comments=(lang == "ruby"))


def extract_generic(ext: str, text: str) -> dict:
    from .extract import _base, _plain_calls, head_comment
    lang = EXT[ext]
    facts = _base("gen", text)
    facts["body"] = head_comment(text)
    clean = _blank(text, lang)
    ln = LineIndex(clean)
    classes, funcs, imports = SPECS[lang]
    seen: set[tuple[str, int]] = set()
    for kind, pats in (("class", classes), ("function", funcs)):
        for rx in pats:
            for m in rx.finditer(clean):
                name = m.group(1)
                if (lang in ("c", "cpp") and name.split("::")[-1] in _KEYWORDS) or (name, ln.of(m.start(1))) in seen:
                    continue
                seen.add((name, ln.of(m.start(1))))
                facts["defs"].append([name, kind, ln.of(m.start(1)), ""])
    for rx, style, grp in imports:
        for m in rx.finditer(clean):
            facts["imports"].append([_encode(lang, style, m.group(grp)), ln.of(m.start()), [], 0, None])
    if lang == "go":  # import ( "a" "b" ) blocks
        for block in re.finditer(r"^\s*import\s*\(([^)]*)\)", clean, re.M):
            for q in re.finditer(r"\"([^\"]+)\"", block.group(1)):
                facts["imports"].append([_encode(lang, "go", q.group(1)), ln.of(block.start(1)), [], 0, None])
    _plain_calls(clean, ln, facts)
    return facts


def _encode(lang: str, style: str, spec: str) -> str:
    """Imports are stored as `style:value`; the resolver decides what exists."""
    if style == "dart":
        return f"ext:{spec.split(':', 1)[1].split('/')[0]}" if spec.startswith(("package:", "dart:")) else f"rel:{spec}"
    return f"{style}:{spec}"
