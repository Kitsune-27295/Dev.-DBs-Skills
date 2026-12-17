"""Turn per-file facts into one graph. Every edge carries a tier: extracted (literal and resolved),
inferred (name-matched, with a confidence), or ambiguous (several candidates, best guess kept).

Node:  (id, kind, label, file, line, body)
Edge:  (source, relation, target, tier, confidence, file, line, origin, note)
"""
from __future__ import annotations

import bisect
import posixpath
import re
import sys
from dataclasses import dataclass, field

from .extract import slugify
from .links import LinkIndex

EXTRACTED, INFERRED, AMBIGUOUS = "extracted", "inferred", "ambiguous"
_COMMON_METHODS = frozenset(
    "push pop shift unshift map filter reduce forEach find some every join split slice splice concat sort reverse includes indexOf "
    "get set has add delete remove clear keys values entries append insert "
    "then catch finally toString valueOf trim replace match test exec call apply bind emit on off log error warn info debug "
    "min max sum count len size next init start stop run".split()
)
JS_EXT = (".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs")


@dataclass
class Graph:
    nodes: list[tuple] = field(default_factory=list)
    edges: list[tuple] = field(default_factory=list)
    unresolved: list[tuple] = field(default_factory=list)  # (file, line, target, reason)


def assemble(facts: dict[str, dict], all_paths: list[str]) -> Graph:
    nodes: dict[str, tuple] = {}
    edges: dict[tuple, tuple] = {}
    unresolved: list[tuple] = []
    pathset = set(all_paths)
    index = LinkIndex(all_paths)

    def add_node(nid, kind, label, file, line, body=""):
        nodes.setdefault(nid, (nid, kind, label, file, line, body))

    def add_edge(s, r, t, tier, conf, file, line, origin, note=""):
        if s == t:
            return
        cur = edges.get((s, r, t))
        if cur is None or conf > cur[4]:
            edges[(s, r, t)] = (s, r, t, tier, conf, file, line, origin, note)

    def ext(name: str) -> str:
        add_node(f"ext::{name}", "external", name, "", 0)
        return f"ext::{name}"

    # ---- pass 1: nodes, defs, headings
    file_defs: dict[str, dict[str, str]] = {}
    kinds: dict[str, str] = {}
    defs_by_name: dict[str, list[tuple[str, str]]] = {}
    heading_ids: dict[str, dict[str, str]] = {}
    heading_lines: dict[str, list[tuple[int, str]]] = {}
    for rel in sorted(facts):
        f = facts[rel]
        add_node(rel, "doc" if f["lang"] == "md" else "file", rel, rel, 1, f["body"])
        kinds[rel] = "file"
        fd: dict[str, str] = {}
        file_defs[rel] = fd
        tier, conf, origin = (EXTRACTED, 1.0, "ast") if f["lang"] == "py" else (INFERRED, 0.9, "regex")
        for qual, kind, line, doc in f["defs"]:
            nid = f"{rel}::{qual}"
            add_node(nid, kind, qual, rel, line, doc)
            fd[qual] = nid
            kinds[nid] = kind
            defs_by_name.setdefault(qual.rsplit(".", 1)[-1], []).append((nid, kind))
        for qual, nid in fd.items():
            parent = fd.get(qual.rsplit(".", 1)[0]) if "." in qual else None
            add_edge(parent or rel, "defines", nid, tier, conf, rel, nodes[nid][4], origin)
        used: dict[str, int] = {}
        stack: list[tuple[int, str]] = []
        hid: dict[str, str] = {}
        hl: list[tuple[int, str]] = []
        for slug, text, line, level, body in f["headings"]:
            n = used.get(slug, 0)
            used[slug] = n + 1
            nid = f"{rel}#{slug}" + (f"-{n + 1}" if n else "")
            add_node(nid, "heading", text, rel, line, body)
            hid.setdefault(slug, nid)
            while stack and stack[-1][0] >= level:
                stack.pop()
            add_edge(stack[-1][1] if stack else rel, "contains", nid, EXTRACTED, 1.0, rel, line, "ast")
            stack.append((level, nid))
            hl.append((line, nid))
        heading_ids[rel] = hid
        heading_lines[rel] = hl

    # ---- python module map
    exact: dict[str, str] = {}
    suffix: dict[str, list[str]] = {}
    for rel in facts:
        if facts[rel]["lang"] != "py":
            continue
        parts = rel[:-3].split("/")
        if parts[-1] == "__init__":
            parts = parts[:-1]
        if not parts:
            continue
        exact[".".join(parts)] = rel
        for i in range(1, len(parts)):
            suffix.setdefault(".".join(parts[i:]), []).append(rel)

    def py_lookup(dotted: str):
        if dotted in exact:
            return exact[dotted], EXTRACTED, 1.0, ""
        c = suffix.get(dotted)
        if c and dotted.split(".")[0] in sys.stdlib_module_names:
            return None  # `import logging` means the standard library, not app/logging.py
        if c and len(c) == 1:
            return c[0], INFERRED, 0.8, ""
        if c:
            return min(c, key=lambda p: (len(p), p)), AMBIGUOUS, 0.4, f"{len(c)} candidates"
        top, _, rest = dotted.partition(".")
        if rest and top in pkg_prefix and rest in exact:
            return exact[rest], INFERRED, 0.8, "package-prefixed"
        return None

    # A folder that is itself the package: its imports say `graphify.detect` while the file is `detect.py`.
    # Trust such a prefix only when it resolves at least twice and never less often than it fails.
    votes: dict[str, list[int]] = {}
    for f in facts.values():
        if f["lang"] != "py":
            continue
        for spec, _, names, level, _a in f["imports"]:
            top, _, rest = spec.partition(".")
            if level or not spec or top in sys.stdlib_module_names or top in exact:
                continue
            ok = (rest in exact) if rest else any(n in exact for n, _b in names)
            votes.setdefault(top, [0, 0])[0 if ok else 1] += 1
    pkg_prefix = {t for t, (ok, bad) in votes.items() if ok >= 2 and ok >= bad}

    mod_alias: dict[str, dict[str, str]] = {r: {} for r in facts}
    ext_names: dict[str, set[str]] = {r: set() for r in facts}  # local names bound to modules outside the corpus
    name_bind: dict[str, dict[str, tuple[str, str]]] = {r: {} for r in facts}

    def py_relative(rel: str, spec: str, level: int, name: str = ""):
        base = rel.split("/")[:-1]
        up = level - 1
        if up > len(base):
            return None
        base = base[: len(base) - up]
        parts = base + (spec.split(".") if spec else []) + ([name] if name else [])
        stem = "/".join(parts)
        for cand in (f"{stem}.py", f"{stem}/__init__.py"):
            if cand in pathset:
                return cand
        return None

    def py_imports(rel: str, f: dict) -> None:
        for spec, line, names, level, alias in f["imports"]:
            if level:
                tgt = py_relative(rel, spec, level)
                if tgt:
                    add_edge(rel, "imports", tgt, EXTRACTED, 1.0, rel, line, "ast")
                for n, asn in names:
                    sub = py_relative(rel, spec, level, n)
                    if sub:
                        add_edge(rel, "imports", sub, EXTRACTED, 1.0, rel, line, "ast")
                        mod_alias[rel][asn or n] = sub
                    elif tgt and n != "*":
                        name_bind[rel][asn or n] = (tgt, n)
                continue
            hit = py_lookup(spec) if spec else None
            if hit is None:
                resolved_any = False
                for n, asn in names:  # `from pkg import module`: the submodule may resolve even if `pkg` does not
                    sub = py_lookup(f"{spec}.{n}") if spec and n != "*" else None
                    if sub:
                        add_edge(rel, "imports", sub[0], sub[1], sub[2], rel, line, "ast", sub[3])
                        mod_alias[rel][asn or n] = sub[0]
                        resolved_any = True
                if spec and not resolved_any:
                    add_edge(rel, "imports", ext(spec.split(".")[0]), EXTRACTED, 1.0, rel, line, "ast")
                    ext_names[rel].add(alias or spec.split(".")[0])
                    ext_names[rel].update(asn or n for n, asn in names)
                continue
            tgt, tier, conf, note = hit
            add_edge(rel, "imports", tgt, tier, conf, rel, line, "ast", note)
            if not names:
                mod_alias[rel][alias or spec.split(".")[0]] = tgt if alias or "." not in spec else (py_lookup(spec.split(".")[0]) or (tgt,))[0]
            for n, asn in names:
                sub = py_lookup(f"{spec}.{n}")
                if sub:
                    add_edge(rel, "imports", sub[0], sub[1], sub[2], rel, line, "ast", sub[3])
                    mod_alias[rel][asn or n] = sub[0]
                elif n != "*":
                    name_bind[rel][asn or n] = (tgt, n)

    # ---- js / php imports
    def js_target(rel: str, spec: str) -> str | None:
        base = posixpath.normpath(posixpath.join(posixpath.dirname(rel), spec))
        for cand in [base] + [base + e for e in JS_EXT] + [f"{base}/index{e}" for e in JS_EXT]:
            if cand in pathset:
                return cand
        return None

    def php_target(rel: str, spec: str) -> str | None:
        bare = spec.lstrip("/")  # `__DIR__ . '/x.php'` arrives as '/x.php': relative to the including file
        for cand in (posixpath.normpath(posixpath.join(posixpath.dirname(rel), bare)), posixpath.normpath(bare)):
            if cand in pathset:
                return cand
        return None

    def uniq_class(name: str):
        c = [d for d in defs_by_name.get(name, []) if d[1] == "class"]
        return c[0][0] if len(c) == 1 else None

    def gen_imports(rel: str, f: dict) -> None:
        here = posixpath.dirname(rel)
        for raw, line, *_ in f["imports"]:
            style, _, val = raw.partition(":")
            if style in ("rel", "relrb"):
                base = posixpath.normpath(posixpath.join(here, val))
                tgt = next((c for c in (base, base + ".rb") if c in pathset and (style == "relrb" or c == base)), None)
                if tgt:
                    add_edge(rel, "imports", tgt, EXTRACTED, 1.0, rel, line, "regex")
                else:
                    unresolved.append((rel, line, val, "include not found"))
            elif style == "ext":
                add_edge(rel, "imports", ext(val), EXTRACTED, 1.0, rel, line, "regex")
            elif style == "cls":
                cid = uniq_class(val.split(".")[-1])
                if cid and nodes[cid][3] != rel:
                    add_edge(rel, "imports", nodes[cid][3], INFERRED, 0.8, rel, line, "regex")
                else:
                    add_edge(rel, "imports", ext(val.split(".")[0]), EXTRACTED, 1.0, rel, line, "regex")
            elif style == "mod":
                tgt = next((c for c in (posixpath.join(here, val + ".rs"), posixpath.join(here, val, "mod.rs")) if c in pathset), None)
                if tgt:
                    add_edge(rel, "imports", tgt, EXTRACTED, 1.0, rel, line, "regex")
            elif style in ("rust", "lua", "go"):
                found = None
                if style == "rust":
                    segs = [s for s in val.split("::") if s not in ("crate", "self", "super")]
                    for k in range(len(segs), 0, -1):
                        p = "/".join(segs[:k])
                        hits = [c for c in sorted(pathset) if c.endswith((f"/{p}.rs", f"/{p}/mod.rs")) or c in (f"{p}.rs", f"{p}/mod.rs")]
                        if len(hits) == 1 and hits[0] != rel:
                            found = hits[0]
                            break
                    first = segs[0] if segs else val.split("::")[0]
                elif style == "lua":
                    p = val.replace(".", "/")
                    hits = [c for c in sorted(pathset) if c in (f"{p}.lua", f"{p}/init.lua") or c.endswith((f"/{p}.lua", f"/{p}/init.lua"))]
                    found = hits[0] if len(hits) == 1 and hits[0] != rel else None
                    first = val.split(".")[0]
                else:
                    last = val.split("/")[-1]
                    hits = [c for c in sorted(pathset) if c.endswith(".go") and c != rel and posixpath.basename(posixpath.dirname(c)) == last]
                    found = hits[0] if hits else None
                    first = val.split("/")[0]
                if found:
                    add_edge(rel, "imports", found, INFERRED, 0.8, rel, line, "regex", "matched by package path")
                else:
                    add_edge(rel, "imports", ext(first), EXTRACTED, 1.0, rel, line, "regex")

    for rel in sorted(facts):
        f = facts[rel]
        lang = f["lang"]
        if lang == "py":
            py_imports(rel, f)
        elif lang == "gen":
            gen_imports(rel, f)
        elif lang == "js":
            for spec, line, names, *_ in f["imports"]:
                if spec.startswith("."):
                    tgt = js_target(rel, spec)
                    if tgt:
                        add_edge(rel, "imports", tgt, EXTRACTED, 1.0, rel, line, "regex")
                        for orig, local in names:  # bindings make `local(...)` and `local.x(...)` resolvable
                            if orig == "*":
                                mod_alias[rel][local] = tgt
                            elif orig != "default":
                                name_bind[rel][local] = (tgt, orig)
                    else:
                        unresolved.append((rel, line, spec, "import not found"))
                else:
                    pkg = "/".join(spec.removeprefix("node:").split("/")[: 2 if spec.startswith("@") else 1])
                    add_edge(rel, "imports", ext(pkg), EXTRACTED, 1.0, rel, line, "regex")
        elif lang == "php":
            for spec, line, *_ in f["imports"]:
                if spec.startswith("use:"):
                    cid = uniq_class(spec.split("\\")[-1])
                    if cid:
                        add_edge(rel, "imports", nodes[cid][3], INFERRED, 0.8, rel, line, "regex")
                elif re.search(r"\.\w{2,4}$", spec):
                    tgt = php_target(rel, spec)
                    if tgt:
                        add_edge(rel, "imports", tgt, EXTRACTED, 1.0, rel, line, "regex")
                    else:
                        unresolved.append((rel, line, spec, "include not found"))

    # ---- calls and inheritance
    def unique(name: str, want: tuple[str, ...], conf: float):
        c = sorted(d for d in defs_by_name.get(name, []) if d[1] in want)
        if len(c) == 1:
            return c[0][0], INFERRED, conf, ""
        if 2 <= len(c) <= 3:
            return c[0][0], AMBIGUOUS, 0.4, f"{len(c)} candidates"
        return None

    def resolve_name(rel: str, caller: str | None, chain: str, want: tuple[str, ...], conf: float):
        parts = chain.split(".")
        name, fd = parts[-1], file_defs[rel]
        if len(parts) == 1:
            if name in fd and kinds[fd[name]] in want:
                return fd[name], EXTRACTED, 1.0, ""
            b = name_bind[rel].get(name)
            if b and file_defs.get(b[0], {}).get(b[1]):
                return file_defs[b[0]][b[1]], EXTRACTED, 1.0, ""
            return unique(name, want, conf)
        head = parts[0]
        if head in ext_names[rel]:
            return None  # os.path.join(...) is the standard library, whatever local methods are called join
        if head in ("self", "cls") and caller and len(parts) == 2:
            enclosing = caller.split(".")[:-1]
            while enclosing and kinds.get(fd.get(".".join(enclosing), "")) != "class":
                enclosing.pop()  # innermost enclosing class, not the outermost
            cls = ".".join(enclosing)
            if cls and fd.get(f"{cls}.{name}"):
                return fd[f"{cls}.{name}"], EXTRACTED, 1.0, ""
        elif head in mod_alias[rel]:
            tid = file_defs.get(mod_alias[rel][head], {}).get(".".join(parts[1:]))
            if tid:
                return tid, EXTRACTED, 1.0, ""
        elif head in name_bind[rel]:
            tgt, orig = name_bind[rel][head]
            tid = file_defs.get(tgt, {}).get(f"{orig}.{'.'.join(parts[1:])}")
            if tid:
                return tid, EXTRACTED, 1.0, ""
        if "method" in want:
            if name in _COMMON_METHODS:
                return None  # push, get, map...: a name every library defines says nothing about this corpus
            owned = sorted(d[0] for d in defs_by_name.get(name, []) if d[1] == "method" and (d[0].endswith(f"::{head}.{name}") or d[0].endswith(f".{head}.{name}")))
            if len(owned) == 1:
                return owned[0], INFERRED, 0.8, ""
        return unique(name, want, conf) if "method" in want or want == ("class",) else None

    for rel in sorted(facts):
        f = facts[rel]
        origin = "ast" if f["lang"] == "py" else "regex"
        for caller, chain, line in f["calls"]:
            src = f"{rel}::{caller}" if caller and f"{rel}::{caller}" in nodes else rel
            want = ("function", "class") if "." not in chain else ("method",)
            hit = resolve_name(rel, caller, chain, want, 0.7 if "." not in chain else 0.6)
            if hit:
                tier, conf = hit[1], hit[2]
                if f["lang"] != "py":  # pattern-based: a name match, never a resolved call
                    tgt = nodes[hit[0]]
                    if tgt[3] == rel and tgt[4] == line:
                        continue  # the definition line itself
                    if tier == EXTRACTED and chain.split(".")[0] not in name_bind[rel] and chain.split(".")[0] not in mod_alias[rel]:
                        tier, conf = INFERRED, 0.9  # a name match; an explicit import binding stays extracted
                add_edge(src, "calls", hit[0], tier, conf, rel, line, origin, hit[3])
        for cls, chain, line in f["bases"]:
            hit = resolve_name(rel, None, chain, ("class",), 0.8)
            if hit:
                tier, conf = (hit[1], hit[2]) if f["lang"] == "py" or hit[1] != EXTRACTED else (INFERRED, 0.9)
                add_edge(f"{rel}::{cls}", "inherits", hit[0], tier, conf, rel, line, origin, hit[3])

    # ---- links (markdown, and literal page links in php/js)
    def container(rel: str, line: int) -> str:
        hl = heading_lines.get(rel, [])
        i = bisect.bisect_right([h[0] for h in hl], line) - 1
        return hl[i][1] if i >= 0 else rel

    for rel in sorted(facts):
        f = facts[rel]
        for target, anchor, line, kind in f["links"]:
            src = container(rel, line) if f["lang"] == "md" else rel
            if kind == "html":
                exact_t = php_target(rel, target)
                if exact_t:
                    add_edge(rel, "links_to", exact_t, EXTRACTED, 1.0, rel, line, "regex")
                    continue
                res = index.resolve(target, rel)
                if res.status == "unresolved":
                    unresolved.append((rel, line, target, "link target not found"))
                elif res.status == "resolved":
                    add_edge(rel, "links_to", res.path, INFERRED, 0.8, rel, line, "regex", "matched by file name")
                else:
                    add_edge(rel, "links_to", res.path, AMBIGUOUS, 0.4, rel, line, "regex", f"{len(res.candidates)} candidates")
                continue
            res = index.resolve(target, rel)
            if res.status == "unresolved" or res.path is None:
                unresolved.append((rel, line, target, "link target not found"))
                continue
            tgt = res.path
            if anchor and tgt in heading_ids:
                hid = heading_ids[tgt].get(slugify(anchor))
                if hid:
                    tgt = hid
                else:
                    unresolved.append((rel, line, f"{target}#{anchor}", "anchor not found"))
            if res.status == "ambiguous":
                add_edge(src, "links_to", tgt, AMBIGUOUS, 0.4, rel, line, "link", f"{len(res.candidates)} candidates")
            else:
                add_edge(src, "links_to", tgt, EXTRACTED, 1.0, rel, line, "link")
        # backticked mentions in docs -> code
        if f["lang"] == "md":
            for tok, line in f["refs"]:
                src = container(rel, line)
                if "/" in tok or "." in tok:
                    t = tok.replace("\\", "/")
                    c = [p for p in all_paths if p == t or p.endswith("/" + t)]
                    if len(c) == 1:
                        add_edge(src, "references", c[0], INFERRED, 0.8, rel, line, "ref")
                else:
                    c = sorted(d[0] for d in defs_by_name.get(tok, []))
                    if len(c) == 1:
                        add_edge(src, "references", c[0], INFERRED, 0.7, rel, line, "ref")
                    elif 2 <= len(c) <= 3:
                        add_edge(src, "references", c[0], AMBIGUOUS, 0.4, rel, line, "ref", f"{len(c)} candidates")


    # ---- framework routes and cross-tier calls (HTTP client call -> server route)
    def norm_path(p: str) -> str:
        p = re.sub(r"^https?://[^/]+", "", p.strip()).split("?")[0].split("#")[0]
        p = re.sub(r"\$\{[^}]*\}|\{[^}]*\}|\[\.\.\.[^\]]*\]|\[[^\]]*\]|(?<=/):[\w-]+|<[^>]*>", ":p", p)
        return re.sub(r"/{2,}", "/", "/" + p.strip("/"))

    route_index: dict[str, list[tuple[str, str]]] = {}

    def add_route(method: str, raw: str, rel: str, line: int) -> str:
        rid = f"route:{method} {norm_path(raw)}"
        add_node(rid, "route", f"{method} {raw}", rel, line)
        route_index.setdefault(norm_path(raw), []).append((method, rid))
        return rid

    http_names = {"GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"}
    for rel in sorted(facts):
        f = facts[rel]
        for method, raw, handler, line, controller in f.get("routes", []):
            rid = add_route(method, raw, rel, line)
            if f["lang"] == "py":
                add_edge(rid, "handled_by", f"{rel}::{handler}", EXTRACTED, 1.0, rel, line, "ast")
                continue
            target = None
            if controller:
                cid = uniq_class(controller)
                target = file_defs.get(nodes[cid][3], {}).get(handler) if cid else None
            elif handler:
                hit = resolve_name(rel, None, handler, ("function",), 0.9)
                target = hit[0] if hit else None
            add_edge(rid, "handled_by", target or rel, INFERRED, 0.9 if target else 0.7, rel, line, "regex")
        m = re.search(r"(?:^|/)app/(.*)/?route\.(?:ts|js|tsx|jsx|mjs)$", rel) if f["lang"] == "js" else None
        if m:
            segs = [s for s in m.group(1).split("/") if s and not (s.startswith("(") and s.endswith(")"))]
            for name in sorted(n for n in file_defs[rel] if n in http_names):
                add_edge(add_route(name, "/" + "/".join(segs), rel, nodes[file_defs[rel][name]][4]), "handled_by", file_defs[rel][name], INFERRED, 0.9, rel, 1, "regex")
        m = re.search(r"(?:^|/)pages/(api(?:/.*)?)\.(?:ts|js|tsx|jsx)$", rel) if f["lang"] == "js" else None
        if m:
            path = re.sub(r"/index$", "", "/" + m.group(1))
            add_edge(add_route("ANY", path, rel, 1), "handled_by", rel, INFERRED, 0.9, rel, 1, "regex")
    for rel in sorted(facts):
        for method, url, line, caller in facts[rel].get("route_calls", []):
            cands = [rid for mm, rid in route_index.get(norm_path(url), []) if mm in (method, "ANY")]
            if cands:
                src = f"{rel}::{caller}" if caller and f"{rel}::{caller}" in nodes else rel
                one = len(set(cands)) == 1
                add_edge(src, "calls_route", sorted(set(cands))[0], INFERRED if one else AMBIGUOUS, 0.8 if one else 0.4, rel, line,
                         "ast" if facts[rel]["lang"] == "py" else "regex", "" if one else f"{len(set(cands))} candidates")

    for e in edges.values():  # targets that exist on disk but are not parsed (html, css, images...) become asset nodes
        if e[2] not in nodes and e[2] in pathset:
            add_node(e[2], "asset", e[2], e[2], 1)
    return Graph(sorted(nodes.values()), sorted(edges.values()), sorted(unresolved))
