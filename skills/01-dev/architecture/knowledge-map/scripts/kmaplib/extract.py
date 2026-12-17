"""Per-file fact extraction. Python uses `ast`; JS/TS/PHP use patterns; Markdown uses headings and links.

Facts are plain JSON-able dicts so they can be cached by content hash. Cross-file resolution is
done later (resolve.py), so one changed file never needs its neighbours re-parsed.

Input is hostile: lines are capped, regexes are bounded or linear, and any extractor failure turns
into `parse_error` for that one file instead of stopping the build.
"""
from __future__ import annotations

import ast
import re

from . import tsadapt
from . import guard, langs
from .links import LineIndex, blank_fences, extract_links

BODY_MAX = 600
MAX_LINE = 1000


def _base(lang: str, text: str) -> dict:
    return {"lang": lang, "lines": text.count("\n") + 1, "defs": [], "imports": [], "calls": [], "bases": [],
            "headings": [], "links": [], "refs": [], "body": "", "parse_error": False, "routes": [], "route_calls": []}


def _cap_lines(text: str) -> str:
    if len(text) < MAX_LINE or max(map(len, text.split("\n"))) <= MAX_LINE:
        return text
    return "\n".join(l[:MAX_LINE] for l in text.split("\n"))


# ---------------------------------------------------------------- python
_LEAF = frozenset(
    [ast.Name, ast.Constant, ast.Pass, ast.Break, ast.Continue, ast.Global, ast.Nonlocal]
    + [getattr(ast, n) for n in dir(ast) if isinstance(getattr(ast, n), type)
       and issubclass(getattr(ast, n), (ast.expr_context, ast.operator, ast.boolop, ast.unaryop, ast.cmpop))
       and getattr(ast, n) not in (ast.expr_context, ast.operator, ast.boolop, ast.unaryop, ast.cmpop)])


def _dotted(node: ast.AST) -> str | None:
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
    elif parts:
        parts.append("?")
    else:
        return None
    return ".".join(reversed(parts))

_HTTP = {"get", "post", "put", "delete", "patch", "head", "options"}


def _const_str(node: ast.AST) -> str | None:
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def _py_routes(func: ast.AST, qual: str) -> list[list]:
    """@app.get('/x'), @router.post('/x'), @app.route('/x', methods=[...]): [method, path, handler, line, controller]."""
    out: list[list] = []
    for dec in func.decorator_list:
        if not (isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute) and dec.args):
            continue
        verb, path = dec.func.attr.lower(), _const_str(dec.args[0])
        if path is None:
            continue
        if verb in _HTTP:
            methods = [verb.upper()]
        elif verb == "route":
            methods = []
            for kw in dec.keywords:
                if kw.arg == "methods" and isinstance(kw.value, (ast.List, ast.Tuple)):
                    methods = [_const_str(x).upper() for x in kw.value.elts if _const_str(x)]
            methods = methods or ["GET"]
        else:
            continue
        out += [[m, path, qual, func.lineno, ""] for m in methods]
    return out


def _py_http_call(call: ast.Call, caller: str | None) -> list | None:
    chain = _dotted(call.func) or ""
    head, _, verb = chain.rpartition(".")
    if head.split(".")[0] in ("requests", "httpx", "session", "client") and verb in _HTTP and call.args:
        url = _const_str(call.args[0])
        if url and "/" in url:
            return [verb.upper(), url, call.lineno, caller]
    return None


def extract_python(text: str) -> dict:
    facts = _base("py", text)
    try:
        tree = ast.parse(text)

        def doc_of(node) -> str:
            d = ast.get_docstring(node) or ""
            return d.strip().splitlines()[0][:160] if d.strip() else ""

        def walk(node: ast.AST, scope: list[str], caller: str | None, in_class: bool) -> None:
            for child in ast.iter_child_nodes(node):
                if type(child) in _LEAF:
                    continue  # names, constants, operators and contexts hold no definitions, imports or calls
                if isinstance(child, ast.ClassDef):
                    qual = ".".join(scope + [child.name])
                    facts["defs"].append([qual, "class", child.lineno, doc_of(child)])
                    for b in child.bases:
                        chain = _dotted(b)
                        if chain:
                            facts["bases"].append([qual, chain, child.lineno])
                    walk(child, scope + [child.name], qual, True)
                elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    qual = ".".join(scope + [child.name])
                    facts["defs"].append([qual, "method" if in_class else "function", child.lineno, doc_of(child)])
                    facts["routes"].extend(_py_routes(child, qual))
                    walk(child, scope + [child.name], qual, False)
                elif isinstance(child, ast.Import):
                    for a in child.names:
                        facts["imports"].append([a.name, child.lineno, [], 0, a.asname])
                elif isinstance(child, ast.ImportFrom):
                    facts["imports"].append([child.module or "", child.lineno, [[a.name, a.asname] for a in child.names],
                                             child.level or 0, None])
                else:
                    if isinstance(child, ast.Call):
                        chain = _dotted(child.func)
                        if chain:
                            facts["calls"].append([caller, chain, child.lineno])
                        rc = _py_http_call(child, caller)
                        if rc:
                            facts["route_calls"].append(rc)
                    walk(child, scope, caller, False)

        walk(tree, [], None, False)
        facts["body"] = " ".join((ast.get_docstring(tree) or "").split())[:240]
    except (SyntaxError, ValueError, RecursionError, MemoryError):
        bad = _base("py", text)
        bad["parse_error"] = True
        return bad
    return facts


# ---------------------------------------------------------------- comments and strings (linear scan)
def blank_comments(text: str, hash_comments: bool = False) -> str:
    """Blank `//`, `/* */` (and `#` for PHP) comments, leaving string literals and line numbers intact."""
    out: list[str] = []
    i, n, last = 0, len(text), 0
    while i < n:
        c = text[i]
        if c in "\"'`":
            j = i + 1
            while j < n and text[j] != c and (c == "`" or text[j] != "\n"):
                j += 2 if text[j] == "\\" else 1
            i = min(j + 1, n)
            continue
        end = -1
        if c == "/" and text.startswith("/*", i):
            end = text.find("*/", i + 2)
            end = n if end == -1 else end + 2
        elif (c == "/" and text.startswith("//", i)) or (hash_comments and c == "#" and not text.startswith("#[", i)):
            end = text.find("\n", i)
            end = n if end == -1 else end
        if end == -1:
            i += 1
            continue
        out.append(text[last:i])
        out.append(re.sub(r"[^\n]", " ", text[i:end]))
        i = last = end
    out.append(text[last:])
    return "".join(out)


def head_comment(text: str, limit: int = 240) -> str:
    """First comment block at the top of a source file (after <?php / shebang): what the file says it is for."""
    out: list[str] = []
    for line in text.split("\n")[:40]:
        st = line.strip()
        if not st:
            if out:
                break
            continue
        if not out and st.startswith(("<?php", "<?", "#!", "?>")):
            continue
        if st.startswith(("//", "#", "/*", "*")):
            body = st.lstrip("/#* ").rstrip("*/ ").strip(" =-_")
            if body:
                out.append(body)
        else:
            break
    return " ".join(" ".join(out).split())[:limit]


# ---------------------------------------------------------------- js / php
_JS_IMPORT = re.compile(
    r"""(?:import|export)\s+(?:[^'";]{0,400}?\sfrom\s+)?['"]([^'"\n]{1,300})['"]|require\(\s*['"]([^'"\n]{1,300})['"]\s*\)|import\(\s*['"]([^'"\n]{1,300})['"]\s*\)""")
_JS_IMPORT_NAMES = re.compile(r"""import\s+([^'";]{1,300}?)\s+from\s+['"]([^'"\n]{1,300})['"]""")
_JS_REQUIRE_DESTR = re.compile(r"""(?:const|let|var)\s+\{([^}]{1,300})\}\s*=\s*require\(\s*['"]([^'"\n]{1,300})['"]\s*\)""")
_JS_REQUIRE_NS = re.compile(r"""(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*require\(\s*['"]([^'"\n]{1,300})['"]\s*\)""")


def _js_bindings(clause: str) -> list[list[str]]:
    """`d, { a, b as c }` or `* as ns` -> [[original, local], ...]; default is ['default', local], namespace ['*', local]."""
    out: list[list[str]] = []
    ns = re.search(r"\*\s+as\s+([\w$]+)", clause)
    if ns:
        out.append(["*", ns.group(1)])
    braces = re.search(r"\{([^}]*)\}", clause)
    if braces:
        for part in braces.group(1).split(","):
            bits = part.replace("type ", "").split(" as ")
            if bits[0].strip():
                out.append([bits[0].strip(), (bits[1] if len(bits) > 1 else bits[0]).strip()])
    head = clause.split("{")[0].split("*")[0].strip().rstrip(",").strip()
    if head and re.fullmatch(r"[\w$]+", head):
        out.append(["default", head])
    return out


_JS_FUNC = re.compile(r"(?m)^[ \t]*(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s*\*?\s*([A-Za-z_$][\w$]{0,100})\s*\(")
_JS_CLASS = re.compile(r"(?m)^[ \t]*(?:export\s+)?(?:default\s+)?(?:abstract\s+)?class\s+([A-Za-z_$][\w$]{0,100})(?:\s+extends\s+([\w$.]{1,100}))?")
_JS_ARROW = re.compile(r"(?m)^[ \t]*(?:export\s+)?(?:const|let|var)\s+([A-Za-z_$][\w$]{0,100})\s*=\s*(?:async\s*)?(?:\([^)\n]{0,200}\)|[\w$]{1,100})\s*=>")
_PHP_CLASS = re.compile(r"(?mi)^[ \t]*(?:(?:abstract|final)\s+)?(?:class|interface|trait)\s+([A-Za-z_]\w{0,100})(?:\s+extends\s+([\\\w]{1,200}))?")
_PHP_FUNC = re.compile(r"(?mi)^[ \t]*(?:(?:public|protected|private|static|final|abstract)\s+)*function\s+&?([A-Za-z_]\w{0,100})\s*\(")
_PHP_INCLUDE = re.compile(r"""(?i)\b(?:require|include)(?:_once)?\s*\(?\s*(?:__DIR__\s*\.\s*)?['"]([^'"\n]{1,300})['"]""")
_PHP_USE = re.compile(r"(?m)^\s*use\s+([\\\w]{1,200})(?:\s+as\s+\w+)?\s*;")
_WEB_LINK = re.compile(r"""(?i)(?:href|action|src)\s*=\s*['"]([^'"#?\s]{1,300}\.(?:php|js|html?))(?:[?#][^'"]{0,300})?['"]|header\(\s*['"]Location:\s*([^'"#?\s]{1,300}\.(?:php|html?))""")


def _web_links(clean: str, ln: LineIndex, facts: dict) -> None:
    for m in _WEB_LINK.finditer(clean):
        target = m.group(1) or m.group(2)
        if target and "://" not in target and not target.startswith(("//", "$")):
            facts["links"].append([target, "", ln.of(m.start()), "html"])


_CALL = re.compile(r"(?<![\w$.>:\\])(?<!function )(?<!new )([A-Za-z_$][\w$]{1,60})\s*\(")
_DOTTED_CALL = re.compile(r"(?<![\w$.>:\\])([A-Za-z_$][\w$]{0,40}\.[A-Za-z_$][\w$]{1,60})\s*\(")


_MEMBER_CALL = re.compile(r"(?:(\$?[A-Za-z_][\w$]{0,40})\s*)?(?:->|\?->|::|(?<=[\w$)\]])\.)\s*([A-Za-z_$][\w$]{1,60})\s*\(")


_TYPE_NEW = re.compile(r"(?:this\.|\$this->)?\$?([A-Za-z_]\w{0,40})\s*=\s*new\s+\\?([A-Z]\w{0,60})")
_TYPE_ANNOT = re.compile(r"(?<![\w$.])([a-z_]\w{0,40})\s*\??:\s*([A-Z]\w{0,60})\b")
_TYPE_PHP_PARAM = re.compile(r"(?<![\w$])([A-Z]\w{0,60})\s+&?\$([A-Za-z_]\w{0,40})")


def _receiver_types(clean: str) -> dict[str, str]:
    """variable or property name -> class, from `x = new C`, `x: C` and PHP `C $x`. A name bound to two classes is dropped."""
    found: dict[str, set[str]] = {}
    for m in _TYPE_NEW.finditer(clean):
        found.setdefault(m.group(1), set()).add(m.group(2))
    for m in _TYPE_ANNOT.finditer(clean):
        found.setdefault(m.group(1), set()).add(m.group(2))
    for m in _TYPE_PHP_PARAM.finditer(clean):
        found.setdefault(m.group(2), set()).add(m.group(1))
    return {k: next(iter(v)) for k, v in found.items() if len(v) == 1}


def _plain_calls(clean: str, ln: LineIndex, facts: dict) -> None:
    """`name(` and `ns.name(` candidates. Resolved later, and only to definitions that exist (a dotted call only through an import)."""
    seen: dict[str, int] = {}
    types = _receiver_types(clean)
    for rx in (_CALL, _DOTTED_CALL):
        for m in rx.finditer(clean):
            if len(seen) >= 5000:
                break
            if "." in m.group(1) and m.group(1).split(".")[0] in types:
                continue  # the receiver's class is known: the typed form below replaces the name-only guess
            seen.setdefault(m.group(1), ln.of(m.start(1)))
    for m in _MEMBER_CALL.finditer(clean):
        if len(seen) >= 5000:
            break
        owner, name = m.group(1), m.group(2)
        if owner and owner.lstrip("$") in types:
            owner = types[owner.lstrip("$")]
        if owner in ("this", "$this", "self", "static", "parent"):
            chain = f"self.{name}"
        elif owner and owner[0].isupper():
            chain = f"{owner}.{name}"  # Class::method / Class.method
        else:
            chain = f"?.{name}"  # receiver unknown: only a unique method name can match
        seen.setdefault(chain, ln.of(m.start(2)))
    facts["calls"] = [[None, name, line] for name, line in seen.items()]


_EXPRESS = re.compile(r"""(?<![\w$])[\w$]*(?:app|App|router|Router|server|Server|routes)\.(get|post|put|delete|patch|all|head|options)\(\s*(['"`])([^'"`\n]{1,200})\2([^;\n]{0,300})""")
_FETCH = re.compile(r"""(?<![\w$.])fetch\(\s*(['"`])([^'"`\n]{1,300})\1([^;\n]{0,120})""")
_AXIOS = re.compile(r"""(?<![\w$])(?:axios|\$|http|apiClient|httpClient)\.(get|post|put|delete|patch)\(\s*(['"`])([^'"`\n]{1,300})\2""")
_METHOD_OPT = re.compile(r"""method\s*:\s*['"`](\w+)['"`]""", re.I)
_LARAVEL = re.compile(r"""Route::(get|post|put|delete|patch|any)\(\s*['"]([^'"]+)['"]\s*,\s*(?:\[\s*(\w+)::class\s*,\s*['"](\w+)['"]\s*\]|['"](\w+)@(\w+)['"])""")
_NOT_HANDLER = {"async", "await", "req", "res", "next", "request", "response", "function", "return"}


def _js_routes(clean: str, ln: LineIndex, facts: dict) -> None:
    for m in _EXPRESS.finditer(clean):
        rest = m.group(4)
        handler = ""
        if "=>" not in rest and "function" not in rest:
            ids = [x for x in re.findall(r"[A-Za-z_$][\w$]*", rest) if x not in _NOT_HANDLER]
            handler = ids[-1] if ids else ""
        facts["routes"].append([m.group(1).upper(), m.group(3), handler, ln.of(m.start()), ""])
    for m in _FETCH.finditer(clean):
        opt = _METHOD_OPT.search(m.group(3))
        facts["route_calls"].append([(opt.group(1) if opt else "GET").upper(), m.group(2), ln.of(m.start()), None])
    for m in _AXIOS.finditer(clean):
        facts["route_calls"].append([m.group(1).upper(), m.group(3), ln.of(m.start()), None])


_JS_METHOD = re.compile(r"(?m)^[ \t]*(?:(?:static|async|public|private|protected|get|set)\s+)*\*?([A-Za-z_$][\w$]{0,100})\s*\([^)\n]{0,200}\)\s*(?::\s*[\w<>\[\]|., ]{1,60}\s*)?\{")
_NOT_METHOD = frozenset("if for while switch catch function return else do with".split())


def _class_span(clean: str, start: int) -> tuple[int, int]:
    """Offsets of the `{...}` body that follows a class header; (start, start) when there is none."""
    i = clean.find("{", start)
    if i < 0 or i - start > 400:
        return start, start
    depth, j = 0, i
    while j < len(clean) and j - i < 400_000:
        c = clean[j]
        depth += (c == "{") - (c == "}")
        j += 1
        if depth == 0:
            return i, j
    return i, min(j, len(clean))


def extract_js(text: str) -> dict:
    facts = _base("js", text)
    facts["body"] = head_comment(text)
    clean = blank_comments(text)
    ln = LineIndex(clean)
    seen: set[tuple[str, int]] = set()
    bound = [(m.group(2), ln.of(m.start()), _js_bindings(m.group(1))) for m in _JS_IMPORT_NAMES.finditer(clean)]
    bound += [(m.group(2), ln.of(m.start()), [[x.split(":")[0].strip(), x.split(":")[-1].strip()] for x in m.group(1).split(",") if x.strip()])
              for m in _JS_REQUIRE_DESTR.finditer(clean)]
    bound += [(m.group(2), ln.of(m.start()), [["*", m.group(1)]]) for m in _JS_REQUIRE_NS.finditer(clean)]
    for spec, line, names in bound:
        facts["imports"].append([spec, line, names, 0, None])
        seen.add((spec, line))
    for m in _JS_IMPORT.finditer(clean):
        spec, line = m.group(1) or m.group(2) or m.group(3), ln.of(m.start())
        if (spec, line) not in seen:
            facts["imports"].append([spec, line, [], 0, None])
    for m in _JS_FUNC.finditer(clean):
        facts["defs"].append([m.group(1), "function", ln.of(m.start(1)), ""])
    for m in _JS_ARROW.finditer(clean):
        facts["defs"].append([m.group(1), "function", ln.of(m.start(1)), ""])
    for m in _JS_CLASS.finditer(clean):
        facts["defs"].append([m.group(1), "class", ln.of(m.start(1)), ""])
        if m.group(2):
            facts["bases"].append([m.group(1), m.group(2).split(".")[-1], ln.of(m.start(1))])
        a, b = _class_span(clean, m.end())
        for mm in _JS_METHOD.finditer(clean, a + 1, b):
            if mm.group(1) not in _NOT_METHOD and mm.group(1) != "constructor":
                facts["defs"].append([f"{m.group(1)}.{mm.group(1)}", "method", ln.of(mm.start(1)), ""])
    _web_links(clean, ln, facts)
    _plain_calls(clean, ln, facts)
    _js_routes(clean, ln, facts)
    return facts


def extract_php(text: str) -> dict:
    facts = _base("php", text)
    facts["body"] = head_comment(text)
    clean = blank_comments(text, hash_comments=True)
    ln = LineIndex(clean)
    for m in _PHP_INCLUDE.finditer(clean):
        facts["imports"].append([m.group(1), ln.of(m.start()), [], 0, None])
    for m in _PHP_USE.finditer(clean):
        facts["imports"].append(["use:" + m.group(1), ln.of(m.start()), [], 0, None])
    for m in _PHP_CLASS.finditer(clean):
        facts["defs"].append([m.group(1), "class", ln.of(m.start(1)), ""])
        if m.group(2):
            facts["bases"].append([m.group(1), m.group(2).split("\\")[-1], ln.of(m.start(1))])
    spans = [(*_class_span(clean, m.end()), m.group(1)) for m in _PHP_CLASS.finditer(clean)]
    for m in _PHP_FUNC.finditer(clean):
        owner = next((c for a, b, c in spans if a < m.start() < b), None)
        if owner and m.group(1) != "__construct":
            facts["defs"].append([f"{owner}.{m.group(1)}", "method", ln.of(m.start(1)), ""])
        else:
            facts["defs"].append([m.group(1), "function", ln.of(m.start(1)), ""])
    _web_links(clean, ln, facts)
    _plain_calls(clean, ln, facts)
    for m in _LARAVEL.finditer(clean):
        controller, method = (m.group(3), m.group(4)) if m.group(3) else (m.group(5), m.group(6))
        facts["routes"].append([m.group(1).upper() if m.group(1) != "any" else "ANY", m.group(2), method, ln.of(m.start()), controller])
    return facts


# ---------------------------------------------------------------- markdown
_HEADING = re.compile(r"^(#{1,6})\s+(.+)$")
_SPAN = re.compile(r"(?<!`)`([^`\n]{2,80})`(?!`)")
_PATHISH = re.compile(r"^[\w./\\-]{1,200}\.\w{1,5}$")
_IDENT = re.compile(r"^[A-Za-z_]\w{3,80}$")


def slugify(title: str) -> str:
    s = re.sub(r"[^\w\s-]", "", title.lower(), flags=re.U).strip()
    return re.sub(r"\s+", "-", s)


def extract_markdown(text: str, with_structure: bool = True) -> dict:
    facts = _base("md", text)
    lines = text.splitlines()
    i = 0
    if lines and lines[0].strip() == "---":
        for j in range(1, min(len(lines), 60)):
            if lines[j].strip() == "---":
                i = j + 1
                break
    in_fence, fence_mark = False, ""
    cur: dict | None = None
    buf: list[str] = []

    def flush() -> None:
        if cur is not None:
            cur["body"] = re.sub(r"\s+", " ", " ".join(buf)).strip()[:BODY_MAX]
            facts["headings"].append([cur["slug"], cur["text"], cur["line"], cur["level"], cur["body"]])

    for idx in range(i, len(lines)):
        line = lines[idx]
        mark = line.lstrip()[:3]
        if mark in ("```", "~~~"):
            if not in_fence:
                in_fence, fence_mark = True, mark
            elif mark == fence_mark:
                in_fence = False
            continue
        if in_fence:
            continue
        h = _HEADING.match(line) if with_structure else None
        if h:
            flush()
            buf = []
            title = guard.scrub(h.group(2).strip().rstrip("#").strip())[0]  # the slug becomes a node id: scrub first
            cur = {"slug": slugify(title), "text": title, "line": idx + 1, "level": len(h.group(1))}
        elif cur is not None:
            buf.append(line)
        else:
            facts["body"] += " " + line
    flush()
    facts["body"] = re.sub(r"\s+", " ", facts["body"]).strip()[:BODY_MAX]
    for lk in extract_links(text):
        facts["links"].append([lk.target, lk.anchor, lk.line, lk.kind])
    nofence = blank_fences(text)
    ln = LineIndex(nofence)
    for m in _SPAN.finditer(nofence):
        tok = m.group(1).strip()
        bare = tok[:-2] if tok.endswith("()") else tok
        if _PATHISH.match(bare) or (_IDENT.match(bare) and ("_" in bare or tok.endswith("()") or (bare != bare.lower() and bare != bare.upper()))):
            facts["refs"].append([bare, ln.of(m.start())])
    return facts


# ---------------------------------------------------------------- dispatch
def _scrub_facts(facts: dict) -> dict:
    """Secret-like text never reaches the cache or the index."""
    facts["body"] = guard.scrub(facts["body"])[0]
    facts["defs"] = [[q, k, ln, guard.scrub(doc)[0]] for q, k, ln, doc in facts["defs"]]
    facts["headings"] = [[s, guard.scrub(t)[0], ln, lv, guard.scrub(b)[0]] for s, t, ln, lv, b in facts["headings"]]
    # a reference or link target that looks like a secret is dropped, never stored
    facts["refs"] = [r for r in facts["refs"] if guard.scrub(r[0])[1] == 0]
    facts["links"] = [k for k in facts["links"] if guard.scrub(k[0])[1] == 0 and guard.scrub(k[1])[1] == 0]
    return facts


def extract_file(rel: str, text: str) -> dict | None:
    ext = rel.rsplit(".", 1)[-1].lower() if "." in rel.rsplit("/", 1)[-1] else ""
    try:
        if ext == "py":
            facts = extract_python(text)
        elif ext in ("js", "jsx", "mjs", "cjs", "ts", "tsx"):
            facts = extract_js(_cap_lines(text))
        elif ext == "php":
            facts = extract_php(_cap_lines(text))
        elif ext in ("md", "markdown"):
            facts = extract_markdown(_cap_lines(text))
        elif ext == "txt":
            facts = extract_markdown(_cap_lines(text), with_structure=False)
        elif "." + ext in langs.EXT:
            facts = langs.extract_generic("." + ext, _cap_lines(text))
        else:
            return None
        if ext in tsadapt.GRAMMARS and tsadapt.enabled():
            src = _cap_lines(text)
            tsadapt.refine(ext, src, facts, _receiver_types(blank_comments(src, hash_comments=(ext == "php"))))
        return _scrub_facts(facts)
    except Exception:  # one hostile file must not stop the build
        lang = {"py": "py", "php": "php", "md": "md", "markdown": "md", "txt": "md"}.get(ext, "gen" if "." + ext in langs.EXT else "js")
        bad = _base(lang, text)
        bad["parse_error"] = True
        return bad
