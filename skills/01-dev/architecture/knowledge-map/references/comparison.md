# Evidence: how this skill compares with the tools it was derived from

## Contents
- What was run
- File localization ("where is X implemented")
- Structural ("which files import module X")
- Cost and speed
- Measured with an agent (see retrieval-and-budget.md)
- Where it is lower or unproven
- Optional syntax trees: is installing tree-sitter worth it?
- Derivation and credit
- Concept to feature to test (traceability)
- Honest verdict

Read before claiming that this skill matches, beats or replaces graphify, codegraph or Smart Connections, and before changing retrieval. Every number below was measured on 2026-12-09 on one Windows machine, one run unless a range is shown. Questions and gold files were written from file listings and AST scans, not from any tool's output.

## What was run

| Source | Run? | Version and mode | Notes |
|---|---|---|---|
| graphify | Yes | installed CLI 0.9.49, `extract --code-only`, `query` | The 0.9.127 source from the zip does not start here (missing `tree_sitter`); the installed older CLI is what a user of this machine would run |
| codegraph | Yes | 1.6.7 compiled from the zip source with `tsc`, on Node 22.24.0, `init` and `explore --max-files 5` | The native Rust kernel and the UI were not built, so its indexing speed here may be slower than the official release. Its built-in SQLite had no FTS5 on Node 22.12; whether it is available on 22.24 was not confirmed |
| Smart Connections | No | 4.7.2 | An Obsidian plugin; it runs only inside Obsidian. The comparison is a concept and test mapping |

## File localization ("where is X implemented")

The tool answers with a ranked list of files. The first five distinct files are scored (a hit is any expected file). kmap and graphify were given a 1,500-token budget; codegraph has no budget option and was limited to 5 files, and its answers include verbatim source. A miss includes an abstention. Files are taken in the order each tool presents them (kmap hit order, graphify `src=` order, codegraph source-section order).

| Set | Questions | kmap recall@5 / MRR | graphify | codegraph |
|---|---|---|---|---|
| Python package (seen, kmap threshold retuned afterwards) | 10 | 1.00 / 0.68 | 0.70 / 0.50 | 1.00 / 0.65 |
| Python package, **unseen** | 8 | 1.00 / 0.88 | 0.88 / 0.78 | 0.88 / 0.75 |
| TypeScript source | 10 | 1.00 / 0.90 | 0.90 / 0.47 | 0.80 / 0.52 |

Before the retune the first set scored kmap 0.80 / 0.55, with two abstentions on questions whose words are spread over several symbols. The coverage threshold went from 50% to 40% after that; the other question sets did not change.

## Structural ("which files import module X")

Gold from an AST scan, five Python modules.

| Tool | Precision | Recall |
|---|---|---|
| kmap `importers` | 1.00 | 1.00 |
| graphify `affected` (call-based reverse walk, depth 2) | 0.79 | 0.80 |
| codegraph | not answerable | `node <file>` prints the file, and `impact <symbol>` found 2 affected symbols for `detect`, both in the same file; it has no importers command |

The first run of kmap on this question scored 0 of 13: the mapped folder was the package itself, so `from graphify.detect import x` did not resolve. That was a real defect, found by this comparison and fixed test-first. graphify's `affected` answers a broader question (impact by calls), which lowers its precision against an importer gold. For codegraph the question is not comparable, so no score is given.

## Cost and speed

| Measure (Python 114 files / TypeScript 352 files) | kmap | graphify | codegraph |
|---|---|---|---|
| Build | 3.2 s / 6.3 s | 23 s / 35 s | 12.8 s / 20.5 s (its own timer) |
| Query, median, including process start | 0.21 to 0.25 s | 1.0 to 1.4 s | 0.7 to 1.0 s |
| Median answer size | about 1,450 tokens | 1,700 to 1,900 | 5,200 to 7,000 (includes verbatim source) |
| Stored graph | 6.6 MB / 6.0 MB (SQLite) | 4.5 MB / 14.3 MB (JSON) | 22 MB / 66 MB (SQLite) |
| Runtime and install | Python standard library | pip package with tree-sitter and networkx | Node 22.13 or newer, a TypeScript build, optional native kernel |

The answer sizes are not equal work: codegraph returns the source of the matching symbols so the reader does not open the files, while kmap's default answer lists locations and `--code N` adds source within the budget. At equal recall the kmap answer is 3.5 to 5 times smaller, but a reader of the kmap answer may open files that a codegraph reader would not.

Scale (kmap alone, 1,118 files): cold build 10.5 s, unchanged rebuild 0.7 s (4.0 s before the no-change fast path).

## Measured with an agent (see retrieval-and-budget.md)

| Corpus | Arms | Result |
|---|---|---|
| 252 files, 4 questions | skill, grep and reads | skill 80.4k tokens, 7 calls, 29 s; grep 89.8k, 7 calls, 21 s; both 4 of 4 correct. No gain |
| 1,406 files, 6 questions, 3 runs per arm (same prompt, sonnet, fresh agent each) | grep and reads, kmap, graphify, codegraph | Tokens in thousands, runs 1 to 3 (mean): grep 92.5, 92.1, 87.2 (90.6); kmap 81.3, 80.2, 80.4 (80.6); graphify 75.9, 75.0, 75.6 (75.5); codegraph 75.1, 74.4, 74.5 (74.7). Tool calls: grep 9, 11, 11; kmap 6, 5, 5; graphify 4, 5, 4; codegraph 4, 4, 4. Q1 (the 13 modules that import `detect`, from a syntax-tree answer key): kmap listed all 13 in 3 of 3 runs and stated 13 each time; codegraph listed 13 in 3 of 3 but stated 14 and 18 in two runs; graphify listed 13, 13 and 11 and stated 17 once; grep listed 13, 13 and 10 and stated 14 and 16 |

On the large corpus every graph tool cuts tokens (kmap 11 percent, graphify and codegraph 17 percent) and tool calls (kmap 45 percent, the other two 60 percent) against grep. The gap between kmap and the other two is real, not noise: it was 5 to 6 thousand tokens (7 to 8 percent) in all three runs, and the run-to-run spread was about 1 thousand. Part of it is the 1.6 thousand tokens needed to read `SKILL.md`, which the other two arms did not pay because their commands were written into the prompt; the rest was not broken down. kmap was the most accurate on Q1, the question that needs every importer. Q3 (tests affected by a change) was read as direct importers (about 55) by grep and as transitive (470 to 630) by the tools, so it was not scored. Wall time was not compared because the four arms ran in parallel. A simulated trigger selection over all 63 pack skills scored 20 of 20.

## Where it is lower or unproven

| Area | Position now | Evidence |
|---|---|---|
| Language breadth | 15 languages plus Markdown and text. Python from the standard-library syntax tree; JS, TS and PHP from tree-sitter when it is installed, from patterns otherwise; the other 12 from table-driven patterns. Still fewer than the roughly 20 of graphify and codegraph, and shallower (no type or generic resolution) | `test_languages.py`, `test_treesitter.py` |
| Call graph | exact for Python (and, with tree-sitter, every JS, TS and PHP call names the function that contains it; see the next section); JS and TS calls are `extracted` when an import names the function; elsewhere name matches (`inferred`). Method, static and chained calls in JS, TS and PHP are bound to the receiver's class when the same file shows its type (`inferred` 0.8; on the TS corpus ambiguous call edges fell from 402 to 197 and no benchmark moved), otherwise matched by method name (`inferred` 0.6; generic names are ignored). Adding method nodes first cut recall on the TS set from 1.00 to 0.80 because a big class's method labels flooded its file's tokens; leaving method labels out of the file's tokens restored recall 1.00 (MRR 0.83 against 0.85). Neither graphify nor codegraph resolves types either, but both use tree-sitter | `test_js_calls.py`, `test_methods.py` |
| Routes and cross-language bridges | implemented: FastAPI, Flask, Express, Next.js files, Laravel; client calls linked to the route (`handled_by`, `calls_route`) | `test_routes.py` |
| Exports, HTML view, live update, MCP server | implemented: `export json/graphml/cypher/dot/html`, `watch` (polling), `mcp` (stdio, 9 tools). The HTML is a single static file; there is no interactive editor like graphify's | `test_features.py` |
| Meaning-based search | Default: words that co-occur in files and shorter stems expand the query, shown as `(~word)` (mean recall 0.89 to 0.92 and MRR 0.73 to 0.77 over five sets). Optional `kmap embed --model <name>`: the nodes are embedded by a local model behind an Ollama-style service on loopback (tested with bge-m3) and `query` then also searches by meaning. Plain against dense, recall@5 and MRR: TS 10 1.00 and 0.78 against 1.00 and 1.00; TS 50 0.54 and 0.46 against 0.64 and 0.53; PY 10 0.85 and 0.78 against 0.95 and 0.80; PY 8 0.96 and 0.94 against 0.92 and 1.00; PY 50 1.00 and 1.00 against 1.00 and 0.99; PHP 11 0.82 and 0.66 against 0.73 and 0.70; PHP 8 0.88 and 0.60 against 1.00 and 0.68. Recall rose on three sets and fell by one question on two; MRR rose on six. A dense query takes about 0.9 s against 0.3 s on 5,400 nodes; embedding ran at about 20 nodes a second. A first version that trained word vectors on the corpus itself helped on no set and was removed. The model is not bundled, so a machine without one gets the plain search | `test_dense.py`, ablation |
| Source in the answer | on by default for the first three symbols (`--code 10`), off with `--code 0` | `CodeSnippetTests` |
| Large-corpus benefit with an agent | 3 runs per arm (table above): saves 11 percent of tokens and 45 percent of tool calls against grep, and is 7 to 8 percent above graphify and codegraph in tokens, with the best Q1 accuracy | agent runs |
| Security behaviour of the other two | probed with the same hostile fixtures. Neither crashed or slowed on ReDoS, backtick or recursion input. graphify followed a self-referencing junction about 16 levels; codegraph followed a junction out of the project root and stored a hard-coded key in its database. kmap followed none and stored no secret string | probe, `ReviewRegressionTests` |
| Sample size | 8 to 10 questions per set plus two 50-question docstring sets. On the Python 50: kmap recall 1.00, MRR 1.00; graphify 0.98, 0.98; codegraph 0.80, 0.64. On the PHP-style 50: kmap 0.56, 0.45 (7 abstentions); graphify 0.44, 0.31; codegraph 0.48, 0.34. The docstring benchmark favours tools that index docstrings. Single runs |  |

## Optional syntax trees: is installing tree-sitter worth it?

Measured on the TypeScript corpus (350 files, the codegraph source), same machine, tree-sitter 0.27 with the typescript grammar 0.23, two maps built from the same files, one with the pattern engine and one with the syntax tree.

| Measure | Patterns | Tree-sitter |
|---|---|---|
| Functions found | 3,805 | 4,534 |
| Methods found | 1,210 | 1,467 |
| Call edges | 6,253 | 12,745 |
| Call edges that start at a function, not the file | 0 | 12,006 (94 percent) |
| Ambiguous call edges (share of call edges) | 197 (3.2 percent) | 286 (2.2 percent) |
| Cold build | 8.7 s | 14.0 s |
| `this.m()` calls whose right target exists: found, and right | 567, 93.3 percent | 1,452, 97.9 percent |
| Recall@5 on the 10 and the 50 questions | 1.00 and 0.54 | 1.00 and 0.54 |
| MRR on the 10 and the 50 questions | 0.78 and 0.46 | 0.83 and 0.47 |
| Tokens per answer | 1,425 and 1,178 | 1,360 and 1,130 |

The `this.m()` check uses an answer key that neither engine produced: the right target is method `m` of the class declared nearest above the line. Of the definitions the two engines disagree on, 1,001 are found only by tree-sitter and 15 only by patterns. Reading 14 of each, all 14 tree-sitter-only ones are real functions (multi-line methods, typed arrow functions) and 13 of the 14 pattern-only ones are not functions (code inside a template string, the value of a multi-line expression); the 14th, an arrow function inside a cast, was a real function the tree engine missed, fixed after the study.

What it is for: "who calls X". On `FileLock.acquire` the pattern map returns 1 caller (the file `index.ts`); the tree map returns 8, each naming its function (`CodeGraph.sync`, `FileLock.withLock`, and others). The pattern engine also linked `this.acquire()` inside `FileLock.withLock` to `GraphSession.acquire` in another file, which is wrong.

What it is not for: finding files. Recall did not change and MRR moved by 0.01 to 0.05, within the size of these sets.

Cost: `pip install` of the package and one grammar per language, and a build about 60 percent slower. The skill works without it. PHP was measured on one real corpus, a procedural 87-file site: the two engines found the same 18 functions, and call edges were 21 against 24, none of them inside a function, so no gain there; the class-based PHP behaviour is proven by unit tests only. Not measured: plain JavaScript on a real corpus, other TypeScript projects, and any agent run with the tree engine.

## Derivation and credit

This skill adapts concepts, techniques and designs from the three projects; its implementation is original. A scan for shared lines of 45 or more characters between the skill's code and the source trees of graphify, codegraph and Smart Connections found none, which shows there is no verbatim copying and does not show independence of design.

| Project | Licence | Credit |
|---|---|---|
| graphify | Apache-2.0 (MIT file also present), Copyright (c) 2026 Safi Shamsi | Designs adapted: provenance tiers, vocabulary-closed queries, read coverage, shrink guard, incremental update, communities |
| codegraph | MIT, Copyright (c) 2026 Colby Mchenry | Designs adapted: verbatim source in answers, freshness warning, unchanged-file skip, affected tests, cycles, generated-file ranking |
| Smart Connections | custom licence, Copyright (c) 2025 Jobsi, Inc.; it restricts use as a substantial component of competing general-purpose Obsidian products | Ideas only (local-first, pin and hide as human attribution); none of its code or text is used |

## Concept to feature to test (traceability)

Tests live in the development folder next to the skill (`_dev/knowledge-map-tests`, 179 tests).

| Concept | From | Where it is implemented | Test that proves it |
|---|---|---|---|
| Edge provenance tiers with fixed confidences | graphify | `resolve.py`, `store.CONFIDENCE` | `ResolveTests`, `test_ingest_validation` |
| Query words only from the corpus vocabulary, printed | graphify | `query.py` `_expand` | `test_query_abstains_without_vocabulary_overlap` |
| Token budget, never exceeded | graphify, Smart Connections | `query.py` `_fit` | `test_query_respects_budget_even_for_first_item` |
| Read coverage before storing facts | graphify | `build.py` `_check` | `test_ingest_rejects_hostile_or_malformed_fragments` |
| Empty and shrinking map guards | graphify | `build.py` | `test_shrink_guard`, `test_empty_corpus_is_refused` |
| Incremental build by content hash | graphify | `build.py` | `test_build_incremental_reuses_facts` |
| Communities, central files, import cycles | graphify | `analyze.py` | `test_analysis_is_deterministic_and_finds_cycle` |
| Shortest path and explanation | graphify | `query.py` | `test_path_and_impact_and_tests` |
| Verbatim source in the answer | codegraph | `query.py` `_code` | `CodeSnippetTests` |
| Freshness warning | codegraph | `query.py` `_stale` | `FreshnessTests` |
| Skip unchanged files by size and time | codegraph | `build.py` | `CheapRebuildTests` |
| Tests affected by changed files | codegraph | `query.py` `affected` | `AffectedTests` |
| Cycles and implementations commands | codegraph | `query.py` | `StructureCommandTests` |
| Generated files ranked last | codegraph | `detect.is_generated` | `GeneratedFileTests` |
| Pin and hide as human attribution | Smart Connections | `query.py` `curate` | `test_hidden_edge_is_excluded`, `test_curate_rejects_separator_injection_and_corrupt_file_is_ignored` |
| Local-first | Smart Connections | standard library only; the one network path is the optional loopback call of `embed` and `query`: any other address, hostname trick or redirect is refused before a second request | `test_dense.py` (loopback, hostname, redirect tests) |
| Closed relation vocabulary | Smart Connections | `build.py` `_REL` | `test_ingest_rejects_hostile_or_malformed_fragments` |
| Inspectable state | Smart Connections | `health`, `GRAPH_REPORT.md` | `test_stale_detected_by_health` |

## Honest verdict

On localization recall and MRR, importer precision, build and query speed, answer size, footprint and install cost, this skill is on par with or ahead of graphify and codegraph at these sample sizes. It now covers routes, exports, an HTML view, watch, an MCP server, source in the answer and 15 languages, and it handled the hostile inputs better in the probe. It is **not** shown to be superior everywhere: language depth is below the tree-sitter tools (syntax trees only for JS, TS and PHP, and only when tree-sitter is installed; the other 12 languages use patterns), receiver types are read only from the same file (no cross-file or return-type inference), meaning search needs a local embedding model that the user runs (none ships with the skill), and on a large corpus a real agent used 7 to 8 percent more tokens than with graphify or codegraph in each of three runs, while answering the importer question more accurately. Samples are small, the codegraph run was from source without its native kernel, one set was retuned after being seen, and Smart Connections could not be run.
