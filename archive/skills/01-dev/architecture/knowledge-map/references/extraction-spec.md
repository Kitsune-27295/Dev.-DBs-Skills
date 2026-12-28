# Semantic extraction (optional, step 4)

Read when prose, PDFs or images hold links the parser cannot see. Cost control: extract only files that matter, in batches of 15 to 25, and skip files whose hash did not change (a fragment goes stale when its file changes; `health` reports it).

## Dispatch

Start one subagent per batch with a **fresh context window** and an explicit model (the cheapest one that can read files and emit JSON). It must read every listed file completely before emitting anything for it. The host agent is the extractor: never ask the user for an API key.

## Prompt for the subagent

> Read each listed file completely (page through long files until you have seen the last line; for a PDF count pages). Output only one JSON object with `nodes`, `edges`, `coverage`. Never emit nodes or edges for a file you did not read; report `coverage[file] = lines or pages read` for every file you used.
> Nodes: `{"id": "<file>::<short name>", "kind": "concept|decision|requirement|entity", "label": "...", "file": "<file>", "line": N, "body": "one sentence of why"}`. The id must start with the file path and `::`.
> Edges: `{"source", "relation", "target", "tier", "confidence", "file", "line", "note"}`. Endpoints must be ids already in the map (code and doc nodes, headings) or nodes in this same fragment. Relation: lowercase, snake_case.
> Tiers: `extracted` (the text says it; confidence 1.0), `inferred` (reasonable reading; confidence exactly one of 0.6, 0.7, 0.8, 0.9), `ambiguous` (unsure; 0.3 or 0.4). Never use 0.5. Prefer rationale (why a decision was made) as a node `body`, not as a separate node. Add at most 3 cross-cutting groupings per batch.

## Store

```bash
python scripts/kmap.py --root <folder> ingest fragment.json     # or - for stdin
```

Rejected, with nothing stored: missing keys; a file without coverage or with fewer lines read than the file has; a node id not starting with `<file>::`; a tier and confidence pair outside the table in `edge-schema.md`; an endpoint that does not exist. A stored fragment replaces earlier semantic rows of the same files and triggers a rebuild.
