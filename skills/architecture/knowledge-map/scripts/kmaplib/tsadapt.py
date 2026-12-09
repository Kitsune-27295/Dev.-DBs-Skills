"""Optional syntax-tree extraction for JavaScript, TypeScript and PHP through tree-sitter.

The skill works without it. When the `tree_sitter` package and a grammar are installed, `refine` replaces the pattern-based
definitions, base classes and calls of a file with ones read from a real syntax tree, so every call knows the function or method
that contains it. Imports, routes and links still come from the patterns. Set KMAP_TREE_SITTER=0 to turn it off."""
from __future__ import annotations

import importlib
import os

# extension -> (python module, grammar function, family)
GRAMMARS = {
    "ts": ("tree_sitter_typescript", "language_typescript", "js"),
    "tsx": ("tree_sitter_typescript", "language_tsx", "js"),
    "js": ("tree_sitter_javascript", "language", "js"),
    "jsx": ("tree_sitter_javascript", "language", "js"),
    "mjs": ("tree_sitter_javascript", "language", "js"),
    "cjs": ("tree_sitter_javascript", "language", "js"),
    "php": ("tree_sitter_php", "language_php", "php"),
}
MAX_NODES = 400_000
MAX_CALLS = 5000
_parsers: dict[str, object] = {}
_missing: set[str] = set()


def enabled() -> bool:
    return os.environ.get("KMAP_TREE_SITTER", "1") != "0"


def _parser(ext: str):
    if ext in _parsers:
        return _parsers[ext]
    if ext in _missing or ext not in GRAMMARS:
        return None
    mod, fn, _ = GRAMMARS[ext]
    try:
        import tree_sitter
        lang = tree_sitter.Language(getattr(importlib.import_module(mod), fn)())
        _parsers[ext] = tree_sitter.Parser(lang)
    except Exception:  # not installed, or a grammar that does not fit this tree_sitter version
        _missing.add(ext)
        return None
    return _parsers[ext]


def status() -> dict[str, bool]:
    """extension -> usable now. Part of the build signature, so installing or removing a grammar rebuilds the map."""
    return {ext: enabled() and _parser(ext) is not None for ext in sorted(GRAMMARS)}


def signature() -> str:
    return ",".join(ext for ext, ok in status().items() if ok)


def _text(n) -> str:
    return n.text.decode("utf-8", "replace") if n is not None else ""


def _last_name(n) -> str:
    """Last identifier of `a`, `a.b` or `a\\b`: the property of a member chain, else the identifier itself."""
    if n is None:
        return ""
    if n.type in ("member_expression", "member_access_expression", "scoped_property_access_expression"):
        return _text(n.child_by_field_name("property") or n.child_by_field_name("name"))
    if n.type in ("identifier", "name", "type_identifier", "property_identifier", "variable_name"):
        return _text(n).lstrip("$")
    if n.type in ("qualified_name", "namespace_name"):
        return _text(n).replace("\\", "/").rsplit("/", 1)[-1]
    return ""


_WRAPPERS = ("parenthesized_expression", "as_expression", "satisfies_expression", "non_null_expression", "type_assertion")


def _unwrap(n):
    """The expression inside parentheses and type casts: `(() => 1) as T` is the arrow function."""
    while n is not None and n.type in _WRAPPERS:
        n = next((c for c in n.children if c.is_named and c.type != "type_annotation"), None)
    return n


def _owner(obj, types: dict[str, str]) -> str:
    if obj is None:
        return "?"
    t = obj.type
    if t in ("this", "variable_name") and _text(obj).lstrip("$") in ("this", "self", "static", "parent"):
        return "self"
    if t in ("relative_scope",):
        return "self"
    name = _last_name(obj)
    if not name:
        return "?"
    if name in types:
        return types[name]
    return name if (name[0].isupper() or t in ("identifier", "name", "variable_name")) else "?"


def refine(ext: str, text: str, facts: dict, types: dict[str, str]) -> bool:
    """Replace defs, bases and calls in `facts` with ones from the syntax tree. False when it could not (facts untouched)."""
    parser = _parser(ext) if enabled() else None
    if parser is None:
        return False
    fam = GRAMMARS[ext][2]
    try:
        tree = parser.parse(text.encode("utf-8", "replace"))
    except Exception:
        return False
    defs: list = []
    bases: list = []
    calls: dict[str, tuple[str | None, int]] = {}
    count = 0
    # iterative walk: (node, enclosing class, enclosing function, exit marker)
    stack: list = [(tree.root_node, None, None)]
    while stack:
        node, cls, fn = stack.pop()
        count += 1
        if count > MAX_NODES:
            return False
        t = node.type
        new_cls, new_fn = cls, fn
        if fam == "js":
            if t in ("class_declaration", "abstract_class_declaration", "class"):
                name = _text(node.child_by_field_name("name"))
                if name:
                    defs.append([name, "class", node.child_by_field_name("name").start_point[0] + 1, ""])
                    for ch in node.children:
                        if ch.type == "class_heritage":
                            ext_node = next((x for x in ch.children if x.type == "extends_clause"), None)
                            base = ext_node.child_by_field_name("value") if ext_node is not None else (ch.children[-1] if ch.children else None)
                            if ext_node is not None and base is None:
                                base = next((x for x in ext_node.children if x.type not in ("extends", ",")), None)
                            if base is not None and _last_name(base):
                                bases.append([name, _last_name(base), node.child_by_field_name("name").start_point[0] + 1])
                    new_cls = name
            elif t == "method_definition" and cls:
                nm = node.child_by_field_name("name")
                name = _text(nm)
                if nm is not None and name and name != "constructor" and nm.type in ("property_identifier", "private_property_identifier", "identifier"):
                    new_fn = f"{cls}.{name}"
                    defs.append([new_fn, "method", nm.start_point[0] + 1, ""])
                elif name == "constructor":
                    new_fn = f"{cls}.constructor"
            elif t in ("function_declaration", "generator_function_declaration"):
                nm = node.child_by_field_name("name")
                if nm is not None:
                    new_fn = _text(nm)
                    defs.append([new_fn, "function", nm.start_point[0] + 1, ""])
            elif t in ("variable_declarator", "public_field_definition", "field_definition"):
                nm = node.child_by_field_name("name") or node.child_by_field_name("property")
                val = _unwrap(node.child_by_field_name("value"))
                if nm is not None and val is not None and val.type in ("arrow_function", "function_expression", "function", "generator_function"):
                    name = _text(nm)
                    if t == "variable_declarator" and nm.type == "identifier":
                        new_fn = name
                        defs.append([name, "function", nm.start_point[0] + 1, ""])
                    elif t != "variable_declarator" and cls:
                        new_fn = f"{cls}.{name}"
                        defs.append([new_fn, "method", nm.start_point[0] + 1, ""])
            elif t == "call_expression":
                f = node.child_by_field_name("function")
                chain = ""
                if f is not None and f.type == "identifier":
                    chain = _text(f)
                elif f is not None and f.type == "member_expression":
                    prop = _text(f.child_by_field_name("property"))
                    if prop:
                        chain = f"{_owner(f.child_by_field_name('object'), types)}.{prop}"
                if chain and len(calls) < MAX_CALLS:
                    calls.setdefault(f"{fn or ''}\0{chain}", (fn, node.start_point[0] + 1, chain))
        else:  # php
            if t in ("class_declaration", "interface_declaration", "trait_declaration"):
                nm = node.child_by_field_name("name")
                name = _text(nm)
                if name:
                    defs.append([name, "class", nm.start_point[0] + 1, ""])
                    for ch in node.children:
                        if ch.type == "base_clause":
                            for b in ch.children:
                                if b.type in ("name", "qualified_name"):
                                    bases.append([name, _last_name(b), nm.start_point[0] + 1])
                    new_cls = name
            elif t == "method_declaration" and cls:
                nm = node.child_by_field_name("name")
                name = _text(nm)
                if name:
                    new_fn = f"{cls}.{name}"
                    if name != "__construct":
                        defs.append([new_fn, "method", nm.start_point[0] + 1, ""])
            elif t == "function_definition":
                nm = node.child_by_field_name("name")
                if nm is not None:
                    new_fn = _text(nm)
                    defs.append([new_fn, "function", nm.start_point[0] + 1, ""])
            elif t in ("function_call_expression", "member_call_expression", "nullsafe_member_call_expression", "scoped_call_expression"):
                chain = ""
                if t == "function_call_expression":
                    f = node.child_by_field_name("function")
                    if f is not None and f.type in ("name", "qualified_name"):
                        chain = _last_name(f)
                else:
                    prop = _text(node.child_by_field_name("name"))
                    obj = node.child_by_field_name("object") or node.child_by_field_name("scope")
                    if prop:
                        chain = f"{_owner(obj, types)}.{prop}"
                if chain and len(calls) < MAX_CALLS:
                    calls.setdefault(f"{fn or ''}\0{chain}", (fn, node.start_point[0] + 1, chain))
        for ch in reversed(node.children):
            stack.append((ch, new_cls, new_fn))
    if tree.root_node.has_error:  # broken or hostile input: the tree may have lost whole regions, so keep what the patterns found there
        known = {d[0] for d in defs}
        defs += [d for d in facts["defs"] if d[0] not in known]
    facts["defs"] = defs
    facts["bases"] = bases
    facts["calls"] = [[caller, chain, line] for caller, line, chain in calls.values()]
    facts["engine"] = "tree-sitter"
    return True
