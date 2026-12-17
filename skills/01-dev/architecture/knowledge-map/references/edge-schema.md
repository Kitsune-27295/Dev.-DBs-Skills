# Node and edge schema (single owner)

Read when you read raw output, write a semantic fragment, or edit `curation.tsv`.

## Node ids

| Kind | Id | Example |
|---|---|---|
| `file` (code), `doc` (md, txt), `asset` (exists, not parsed) | relative posix path | `pkg/util.py` |
| `function`, `class`, `method` | `<file>::<qualified name>` | `pkg/service.py::UserService.get_user` |
| `heading` | `<file>#<slug>`, repeated slugs get `-2`, `-3` | `docs/guide.md#extra` |
| `external` | `ext::<package>` | `ext::requests` |
| `route` | `route::<METHOD> <path>` | `route::GET /users/{id}` |

Fields: `kind`, `label`, `file`, `line`, `community`, `degree`, `body` (docstring, header comment or section text, secret-redacted).

## Edges

Primary key `(source, relation, target)`. Fields: `tier`, `confidence`, `file`, `line` (where the evidence is), `origin` (`ast`, `regex`, `link`, `ref`, `semantic`), `note` (for example "3 candidates").

| Tier | Confidence | Meaning |
|---|---|---|
| `extracted` | 1.0 | Literal in the source and resolved to a node |
| `inferred` | 0.6, 0.7, 0.8, 0.9 | Matched by name or pattern. 0.5 is not allowed |
| `ambiguous` | 0.3, 0.4 | Several candidates; the best guess is kept and `note` counts them |

Built-in relations: `defines`, `contains` (structure, ignored by degree, communities and queries), `imports`, `calls`, `inherits`, `links_to`, `references`, `handled_by` (route to its handler), `calls_route` (client call to a route). Semantic fragments may add any relation matching `^[a-z][a-z_]{1,29}$`.

In JS and TS a call to a name bound by an import is `extracted`. In every other pattern-based language a plain `name(` call becomes a `calls` edge from the calling file to a function of that name, `inferred` 0.7 (0.9 when the definition is in the same file). With tree-sitter installed, a JS, TS or PHP `calls` edge starts at the function or method that contains the call (`file::Class.method`); without it, at the file. Methods inside a JS, TS or PHP class are `method` nodes named `Class.name`. A call through `->`, `::` or a dotted chain becomes a `calls` edge: `Class::name` to that class's method (`inferred` 0.8), a receiver whose class the same file shows (`x = new C`, `this.x = new C`, `x: C`, PHP `C $x`; a name bound to two classes is ignored) to that class's method (0.8), any other receiver to a method of that name only when one to three exist (0.6, or `ambiguous` 0.4). Types are read from the one file, not inferred across calls, returns or imports. A fixed list of names every library defines (`push`, `get`, `map`, `join`...) never makes a method edge. `new` and the definition line itself are skipped, and a name that matches no definition produces no edge.

Rules of thumb used by the builder: a call resolved through an import or `self.` is `extracted`; a unique name elsewhere is `inferred` 0.7 (functions) or 0.6 (methods); two or three same-name candidates are `ambiguous`; more than three are skipped. A backticked name in a doc that matches one definition is `references`, `inferred` 0.7; a backticked path that matches one file is 0.8. A wikilink matching several notes is `ambiguous`.

## curation.tsv

One tab-separated row per edge: `hide|pin<TAB>source<TAB>relation<TAB>target`. `hide` removes the edge from every query; `pin` ranks it first and exempts it from the neighbour cap. Written by `curate`; survives rebuilds; never changes `tier` or `confidence`.
