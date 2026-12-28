# Building and trusting a corpus map

Contents: record shape, build, query, semantic extraction, proving value.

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

## Proving value

Write 8 to 12 questions with expected files chosen by reading the corpus, not by running the map. Compare with plain search on correctness, tool calls and tokens, several runs each. One run on one corpus is an example, not a result.
