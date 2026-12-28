---
name: knowledge-map
description: "Give an AI agent a persistent, auditable map of a folder (code, docs, notes) so it answers structural questions without crawling files: where X is defined, who calls or imports it, what breaks if it changes, which tests to run, how A connects to B. Every link carries a provenance tier (extracted, inferred, ambiguous), and every answer cites file:line inside a token budget. Not for context-window curation (`principle-guard-the-context-window`), chat-history catch-up (`recall`), narrative walkthroughs (`how`, `why`), pre-edit impact proof (`blast-radius`, which can consume this map), or a single pointed lookup of one known name or file (one grep or read is cheaper than a map). Use when a codebase or note vault is large or unfamiliar and many questions will hit it, when asked for a knowledge graph, dependency map, central files, import cycles or 'what connects X to Y', or when a kmap-out/ folder already exists."
---

# Knowledge Map

One idea: **ask a prebuilt map before reading files, and say how sure each link is.** The map is a SQLite graph that `scripts/kmap.py` builds with Python 3.11+ and the standard library: no install, no network, no API key. Paths such as `scripts/kmap.py` are relative to this skill's folder; run the commands from there and pass the target folder with `--root`. `python scripts/kmap.py --help` lists every command; this file covers the decisions.

## 1. Decide: map or plain search

- `kmap-out/kmap.db` exists in the target folder: go to step 3.
- No map and one pointed lookup in a small repo (a few hundred files, where a measured run showed no gain over grep): search directly, and mention a map can be built.
- Many questions ahead, a large or unfamiliar corpus, or a structural question (who imports, what breaks, cycles, doc to code links): build the map.

Done when you can name which of the three paths you are on.

## 2. Build or refresh

```bash
python scripts/kmap.py --root <folder> build
```

The build is incremental (measured at about 1,100 files: roughly 10 s cold, under a second when nothing changed), writes only `<folder>/kmap-out/`, skips sensitive files by name and redacts secret-like text. Suggest adding `kmap-out/` to `.gitignore`. It maps Python (syntax tree); JS/TS, PHP, Go, Java, Kotlin, C#, Rust, Ruby, Swift, C and C++, Scala, Dart and Lua (patterns); Markdown and text; and web routes (FastAPI, Flask, Express, Next.js, Laravel) with the client calls that reach them. PDFs and images are listed, not read. With `tree-sitter` installed (`pip install tree-sitter tree-sitter-typescript tree-sitter-javascript tree-sitter-php`), JS, TS and PHP are read from real syntax trees; `kmap health` says which engine built the map.

No Python available: keep `kmap-notes.md` by hand with the same discipline. For each link record `source -> relation -> target @ file:line` and tag it `extracted` (literal in the source), `inferred` (matched by name) or `ambiguous` (several candidates). Query the notes first, search second.

Done when the build prints a node and edge count, or the notes file exists.

## 3. Ask with one strong call

```bash
python scripts/kmap.py --root <folder> query "<question in the corpus' own words>"
```

The answer includes the source of the first three matching symbols (`--code 0` gives locations only). Other outputs: `export json|graphml|cypher|dot|html` (the html is one self-contained file), `watch` (rebuild on change) `mcp` (serve the map to an MCP client over stdio) and, optionally, `embed --model <name>` (store meaning vectors made by a local embedding model, so `query` also searches by meaning).

Read `kmap-out/GRAPH_REPORT.md` first on an unfamiliar corpus: communities, central files, cycles, gaps. For an exact structural question use `def X` (where is X defined), `outline <file>`, `callers`, `importers`, `impact`, `path`, `tests` or `affected --stdin` (pipe `git diff --name-only`); `--help` shows them all. A concept question ("where is the export implemented") can match doc pages before code: once the query shows a candidate name, switch to `def`.

Done when every claim in your answer has a `file:line` from the map, or the map abstained (the output starts with `ABSTAIN` and the exit code is 1; a pipe hides the exit code, so read the text). An abstention means the map has no evidence, so search the files and say so. Do not answer from memory as if it were map content.

## 4. Read the answer

- `extracted` is literal and resolved. Rely on it.
- `inferred` (0.6 to 0.9) and `ambiguous` (0.3 to 0.4) are guesses with a score. Open the cited lines before editing code or asserting a dependency.
- Hit annotations read in words: `imports X` means this file imports X, `imported by X` means X imports this file. `impact` and `callers` print the tier and the line that is the evidence for each file.
- A line starting with `!` lists files changed since the build. Their lines and code can be wrong: read them or rebuild.
- Several near-identical hits mean duplicate trees (an `archive/` copy). Read the path before choosing.

Done when no edit or conclusion rests on an unverified `inferred` or `ambiguous` link.

## 5. Keep it honest

- `health --strict` before relying on an older map (exit 1 means stale; rebuild).
- A wrong link: `curate hide <source> <relation> <target>`. A link worth keeping first: `curate pin ...`. This records a human decision and never changes the tier.
- Prose in PDFs or long docs: delegate extraction to one subagent per batch, started with a **fresh context window** and an explicit cheap model that can read files. Give it [references/extraction-spec.md](references/extraction-spec.md) and store its JSON with `ingest`. The host agent is the extractor; never ask the user for an API key.
- To prove the map pays off on this corpus, write 8 to 12 questions with the expected file and run `eval`. Read [references/retrieval-and-budget.md](references/retrieval-and-budget.md) before quoting a number.

## Gotchas

- Python calls come from the syntax tree, and so do JS, TS and PHP calls when tree-sitter is installed (a call then starts at the function that contains it; without it, at the file). Elsewhere a call is `extracted` when an import names the function, otherwise a name match (`inferred`); a method call (`$this->m()`, `Class::m()`, `a.b.m()`) goes to the receiver's class when the file shows its type (`x = new C`, `x: C`, `C $x`), otherwise to a method of that name: confirm by opening the line.
- Meaning comes from the corpus itself: words that share files, and a word with its shorter stem (`administração` reaches `admin`). The query header shows each expansion as `(~word)`. After `kmap embed --model <name>` (needs a local embedding service such as Ollama) the query also searches by meaning and the header says `dense: <model>`; if the service is down, the plain search answers with a note. Without embeddings, a synonym the corpus never uses near the same words is not found; rephrase with a word from `outline` or `explain`.
- A build refuses an empty or half-size map (exit 3). If files were really removed, rerun with `--force`.
- Generated files stay in the map and rank after hand-written code with the same name.

## Quick Decision Checklist

- [ ] `health --strict` run before relying on an existing map?
- [ ] Claims based on `inferred` or `ambiguous` links verified directly in source before editing?
- [ ] Prose extraction subagents started with a fresh context window?

## Deep references

- [references/edge-schema.md](references/edge-schema.md): node ids, relations, tiers, curation file. Read when reading raw output or writing a fragment.
- [references/extraction-spec.md](references/extraction-spec.md): subagent prompt and fragment JSON. Read when filling gaps from prose.
- [references/retrieval-and-budget.md](references/retrieval-and-budget.md): how a query ranks, the budget, `eval`, measured results. Read before tuning or reporting numbers. Read when applying those detailed rules.
- [references/build-gates.md](references/build-gates.md): detection rules, guards, redaction, exit codes. Read when a build is refused or a file is missing.
- [references/comparison.md](references/comparison.md): measured comparison with graphify, what could not be measured for codegraph and Smart Connections, concept to test traceability. Read before claiming it matches or replaces them. Read when applying those detailed rules.
- [references/sources.md](references/sources.md): provenance, licences, claims not adopted. Read before reusing ideas from it. Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss prompts. Read when editing the description.
