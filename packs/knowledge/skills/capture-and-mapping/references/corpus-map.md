# Building and trusting a corpus map

Contents: record shape, build, query, semantic extraction, cluster quality, merging duplicates, history, proving value.

## Record shape

`source | relation | target | tier | file:line`. Relations: `defines`, `imports`, `calls`, `inherits`, `links_to`, `references`, plus domain ones in lowercase snake_case. Ids: relative POSIX path, `path::name` for symbols, `path#slug` for headings.

A minimal import list for Python, resolved by name only:

```python
import ast, pathlib

def imports(root):
    for f in pathlib.Path(root).rglob("*.py"):
        tree = ast.parse(f.read_text(encoding="utf-8-sig"), filename=str(f))
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                for a in n.names:
                    yield f.as_posix(), n.lineno, a.name
            elif isinstance(n, ast.ImportFrom):
                yield f.as_posix(), n.lineno, "." * n.level + (n.module or "")
```

`rglob` also walks virtual environments and vendored code: filter them.

## Build

- Exclude dependency, build and VCS folders, links and junctions, binaries, and sensitive names (`.env`, keys, credential files). Redact secret-like text before indexing.
- A standard-library name must not resolve to a local file of the same name.
- Refuse to replace a map with an empty one or one less than half the size without a confirmed deletion.
- Store a content hash per file; rebuild only what changed, then re-resolve all links.
- Write only inside one ignored output folder.

## Query

- Say which files changed since the build, and re-read them.
- Concept questions match documentation pages before code: once a candidate name appears, look up the definition.
- Near-identical hits usually mean duplicate trees (an archive copy): read the path before choosing.
- No match means "the map has no evidence", then search the files.

## Semantic links from prose

Delegate batches to a subagent with a fresh context. Require a node list, an edge list and `coverage` (lines or pages read per file). Reject the whole batch if a file was only partly read, an endpoint does not exist, or a tier is missing. Discard its links when the file changes.

## Cluster quality

- Score each cluster's cohesion (for example internal edges over possible internal edges). A low score means the cluster
  groups unrelated things: distrust or split it.
- List "god nodes" (the most connected) only after removing structural hubs such as index notes, maps of content and
  tables of contents, then apply a percentile cut. Otherwise the list reports the folder structure back.
- Key a cached partition on an order-independent topology hash (sorted node ids and sorted edges), so reading the files in
  another order does not invalidate it.

## Merging duplicates without a model

A fuzzy name match only proposes a merge. Block it, at no model cost, when:

- numeric tokens differ (`ADR 0011` and `ADR 0013`);
- the pair differs only by a short variant suffix (a version or SKU);
- the label is short (under 12 characters) and the difference is more than one character of the same length;
- one word is the other with an opposite prefix (`sync`, `async`).

Normalize Unicode in a way that keeps combining marks (category `M*`), or accented words collapse into different words.

## History

Keep an append-only record of nodes and edges with valid time and transaction time. A change that only moves
`file:line` is not a new version: store it as a `loc[]` move overlay on the existing one. A change to the relation,
target, tier or content is a new version. Without the split, every edit above a line shifts all the lines below and
mints duplicate versions.

(From `graphify` at `ceb04c7`, `cluster.py`, `analyze.py`, `dedup.py` and `bitemporal.py`; second-hand reading.)

## Proving value

Write 8 to 12 questions with expected files chosen by reading the corpus, not by running the map. Compare with plain search on correctness, tool calls and tokens, several runs each. One run on one corpus is an example, not a result.
