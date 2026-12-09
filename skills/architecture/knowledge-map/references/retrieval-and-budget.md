# How a query works, the budget, and how to measure it

Read before tuning retrieval or reporting a number.

## Query pipeline

1. **Safety gate:** refuse secret-like text and injection phrases (exit 4).
2. **Words:** split snake_case, camelCase and paths; fold accents and case; drop stop words (English and Portuguese lists).
3. **Closed vocabulary:** keep only words that exist in this map's vocabulary, plus morphological variants of an unknown word (a vocabulary word that shares its prefix and differs by at most 3 characters). The kept words are printed in the first line so the expansion is auditable. Nothing is invented. Words in more than 30% of nodes are dropped when other words remain.
4. **Search:** full-text (FTS5, BM25) over node names, symbol names of a file, header comments, docstrings and section text, plus substring matches on names for compound file names (`criarreserva.php`). Without FTS5 the tool falls back to substring search and `health` says so.
5. **Coverage guard:** a candidate must contain at least 40% of the kept words (by prefix or substring). Otherwise the query abstains: "matches are too weak". The threshold was 50% until a comparison showed it abstaining on questions whose words are spread across several symbols of one file; 40% fixed that without changing three other question sets.
6. **Graph expansion:** the top 5 seeds expand 2 hops over non-structural edges (BFS, at most 8 neighbours per node, pinned edges exempt, hidden edges removed, scores decay by 0.5 and by confidence). `--dfs` follows the single strongest chain from the best seed.
7. **Pack:** lines of `file:line kind label [why]`, docstring or heading text for context. Cost is estimated as characters / 3, a conservative proxy; the first line is truncated to fit when even one item would overflow the budget, and the whole output is hard-cut to the budget. A footer says how many items were omitted.

`--code N` adds up to N verbatim source lines to each function, class or method hit (clipped at the next symbol, read from disk, skipped for a file that changed since the build). It exists because an answer that feels insufficient sends the reader to open files anyway; the code counts against the budget, and an item whose code does not fit is kept without it. A `!` line after the header names files changed since the map was built (size and modification time are compared first, then the content hash, so a touched file is not reported). Generated files score at 70% so a stub never outranks the hand-written code that shares its name. The default is 10 lines for the first three symbols; `--code 0` turns it off. Query words also expand through associations (words that share files, built at `build`, weighted 0.5 against a literal match) and shorter stems, shown in the header as `(~word)`. If the map was embedded with `kmap embed`, the question is also sent to the local embedding service; the nearest nodes reorder the word matches and fill the slots after them, never displace one, and the header says `dense: <model>`. A node edited since it was embedded is ignored until it is embedded again.

The budget applies to the `text` the model reads; `--json` adds metadata fields around it. `budget` must be at least 1. Lookup commands (`def`, `callers`, `importers`, `tests`) print at most 100 lines and say how many were left out.

## Honest limits

No stemming or synonyms across words ("administração" vs `admin`), meaning search only after `kmap embed` with a local model, call edges from the syntax tree only for Python, and ranking is lexical plus graph. Two near-identical trees produce near-identical hits.

## Measuring with `eval`

```bash
python scripts/kmap.py --root <folder> eval golden.tsv --k 5 --budget 1500
```

`golden.tsv`: one line per case, `question<TAB>expected_file[,expected_file]`, `#` for comments. Write the expected files by reading the corpus with `ls` and `grep`, never by running the map. The command reports recall@k, mean reciprocal rank and average tokens per answer for the map and for a plain-search baseline that prints every line containing any question word and ranks files by match count.

For an end-to-end comparison with a real agent (the output eval), isolate the arms the way a published code-graph benchmark did: the same task, model and tool set in both arms except the map; the map's own CLI blocked in the control arm so the control is a control; the median of at least 4 runs per arm; and report tool calls, file reads, tokens and cost together. Also say what stays in the context window afterwards: lower tokens processed to reach an answer is not the same as less context retained.

Limits to state with any number: the baseline models a naive "print every matching line" reader, not an agent that refines its searches, so the token column is an upper bound on that behaviour; it is one deterministic run, so there is no variance to report; a small golden set is noisy; tune on one set and report a second set written before tuning.

## Measured with an agent, with and without the skill (one run per arm)

Corpus: a Python package with its docs (252 files, English). Same four questions, same model, fresh context, read-only. The first arm followed this skill; the second used only grep and file reads.

| Arm | Correct | Tool calls | Subagent tokens | Wall time |
|---|---|---|---|---|
| With the skill | 4 of 4 | 7 | 80.4k | 29 s |
| Plain grep and reads | 4 of 4 | 7 | 89.8k | 21 s |

Reading: no meaningful gain at this size, which is what step 1 of `SKILL.md` predicts (a small corpus and pointed lookups are well served by plain search). The map's advantage is expected to grow with corpus size and with structural questions, but this run does not show it, and the numbers are from a single run. Observed friction: concept questions ("where is the Neo4j export implemented") matched near-identical doc pages before the code, so `def X` or `outline <file>` is the faster step once a candidate name is known.

## Measured on a real corpus (one run, deterministic)

Corpus: a student PHP/JS web project with Portuguese docs (86 mapped files, plus 1,000+ virtualenv files correctly left out), first build 0.5 s, rebuild with all files cached under 0.5 s. Python 3.12, FTS5 present.

| Set | Cases | Map recall@5 | Map MRR | Map tokens/answer | Search recall@5 | Search MRR | Search tokens/answer |
|---|---|---|---|---|---|---|---|
| Tuning set | 11 | 0.82 | 0.68 | 1134 | 0.55 | 0.26 | 13945 |
| Hold-out, written before tuning | 8 | 0.63 | 0.63 | 875 | 0.63 | 0.39 | 12235 |

Reading: about 12 to 16 times fewer tokens per answer, better ranking, equal or better recall. The hold-out misses are an abbreviation ("administração" vs `admin_*`) and two near-identical trees, which are limits above, not noise. Idf weighting and a lower coverage threshold were tried and did not help on either set, so neither is in the tool. One corpus, one language: treat the numbers as a worked example, and run `eval` on your own corpus before promising them.
