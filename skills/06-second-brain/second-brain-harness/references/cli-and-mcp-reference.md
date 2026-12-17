# CLI and MCP reference

Read when you need exact arguments, flags or server setup. The engine is `99_System/` (a thin layer over `capability-ecosystem`); its own contract is `99_System/AGENTS.md`.

## Running the CLI

From the vault root: `99_System\sb.cmd <command>` (Windows). From inside `99_System/`: `uv run sb --vault .. <command>`.

`--vault PATH` and `--json` are options of `sb` itself, so they go before the command: `sb --json --vault .. status`. `status` always prints JSON; `--json` switches the others (for example `index`, `search`, `context`) from text to JSON.

| Command | Purpose | Options |
|---|---|---|
| `status` | Zones, note count, index state (always JSON) | |
| `index` | Update, or delete and rebuild, `.vault/brain.db` and `graph.db` | `--rebuild` |
| `search QUERY` | Hybrid keyword (FTS5) plus vector search | `--limit N` (5), `--tag TAG`, `--use-feedback` |
| `context QUERY` | Token-budgeted, cited context pack | `--budget N` (1500), `--limit N` |
| `ask QUERY` | Extractive or model-assisted grounded answer | `--limit N`, `--retrieve-only`, `--extractive-only` |
| `route QUERY` | Route query via read-only `SpecialistRouter` | `--extractive-only` |
| `feedback record` | Record retrieval feedback | `--query Q`, `--rating {-1,0,1}`, `--chunk ID`, `--doc ID`, `--comment` |
| `feedback summary` | Summarize recorded retrieval feedback | `--limit N` (200) |
| `clip URL` | Scrape a page into a sealed capture | `--dest PATH` (required), `--render-js` |
| `ingest PATH` | Ingest a local file into a sealed capture | `--dest PATH` (required) |
| `ingest-repo ZIP` | Ingest a repository zip into `00_Inbox/` | `--name SLUG` (required), `--dry-run` |
| `map URL` | Discover URLs (robots, sitemaps, feeds, `llms.txt`) | `--limit N` (50), `--search TERM` |
| `watch` | Manage watch list and run guarded captures | `init \| add \| remove \| list \| status \| run` |
| `promote` | Move reviewed `00_Inbox/` captures to `03_Sources/` | `[NAMES...]`, `--dry-run` |
| `compile` | Compile `03_Sources/` notes into `02_Wiki/` | `--limit N`, `--dry-run`, `--check` |
| `write PATH` | Write a note in a writable zone | `--content TEXT` (required) |
| `remember NOTE` | Append a scrubbed entry to `04_Memory/` ledger | `--tag TAG` (repeatable), `--approve` |
| `consolidate` | Fold active memory notes into proof-counted observations | |
| `retro` | Propose candidate rules and golden cases (dry) | |
| `models status` | Inspect configured embedder/chat & probe Ollama | |
| `upgrade` | Plan/apply framework upgrade into a vault | `--from DIR` (required), `--apply`, `--skip-conflicts` |
| `audit` | Orphans, broken links, staleness, seals, frontmatter, formats | |
| `eval` | Score retrieval against `09_Eval/queries.yaml` | `--k N` (5), `--min-recall`, `--min-mrr`, `--baseline`, `--save-baseline`, `--history` |
| `backup DEST` | Online SQLite backup with integrity check | |
| `report-upstream` | Record a scrubbed signal for an engine module | see below |
| `mcp` | Start the stdio MCP gateway | `--allow-write`, `--registry`, `--reuse-existing`, `--shared`, `--expected-schema-hash` |

`--dest` is a vault-relative path under `00_Inbox/`. `write` takes a vault-relative path under `02_Wiki/` or `04_Memory/`.

## MCP servers

`.mcp.json` at the vault root registers two servers via `sb-mcp`:

- `second-brain`: read-only. Anything not marked read-only is blocked by the gateway.
- `second-brain-write`: the same plus `--allow-write`. Writes are limited to `02_Wiki/` and `04_Memory/`; a path argument outside them is refused.

Use the read-only server unless the task writes notes. Do not start the write server for questions.

| Tool | Server | Arguments | Notes |
|---|---|---|---|
| `sb_status` | read | none | Same as `sb status` |
| `sb_search` | read | `query`, `top_k` (5), `use_feedback` (false) | Returns hits with ids |
| `sb_context` | read | `query`, `token_budget` (1500) | Returns `abstained`, `tokens_used`, `citations`, `prompt_text` |
| `sb_ask` | read | `query`, `extractive_only` | Grounded answer or an abstention |
| `sb_audit` | read | none | Fields in [audit-and-eval.md](audit-and-eval.md) |
| `sb_eval` | read | `k` (5) | `recall_at_k`, `mrr`, `cases_count` |
| `sb_route` | read | `query`, `extractive_only` | Routes query via read-only `SpecialistRouter` |
| `sb_feedback_summary` | read | `limit` (200) | Feedback summary and corpus-gap queries |
| `sb_map_url` | read | `url`, `limit` (50) | Discovers URLs with SSRF guard |
| `sb_feedback_record` | write | `query`, `rating`, `chunk_ids`, `document_ids`, `comment` | Records retrieval feedback (auto-resolves docs from chunks) |
| `sb_index` | write | `rebuild` | Changes the derived index only (`destructiveHint: true`) |
| `sb_write_note` | write | `path`, `content`, `expected_sha256`, `create_only` | Refused on invalid YAML frontmatter or a protected zone |
| `sb_remember` | write | `note`, `tags` | Appends to the memory ledger |
| `sb_report_upstream` | write | module, kind, summary | Same as `report-upstream` |

MCP resources exposed read-only: `skills://index` and `skills://{name}`.
There is no MCP tool for `clip`, `ingest`, `ingest-repo`, `watch`, `promote`, `compile`, `consolidate`, `upgrade`, or `backup`; run those with the CLI.

## Reporting an engine defect upstream

Never copy or patch engine code in `99_System/`. Record a signal instead, from the vault root:

```
uv --directory 99_System run upstream-signal report --module <pkg> --kind <bug|enhancement|refactor|perf|docs> --summary "<one line>" --consumer Second_Brain-Template-Framework
```

Add `--github` to also open an issue. `sb report-upstream` takes `--module`, `--kind`, `--summary`, `--severity`, `--details`, `--repro`, `--github` and `--dry-run`; run it with `--dry-run` first. The text is scrubbed of secrets automatically; still keep it free of private note content.

## After changing engine code (only when the task is engine work)

Inside `99_System/`: `uv run ruff check . && uv run ruff format --check . && uv run ty check && uv run pytest --basetemp=.pytest_cache/tmp` (or `uv run python scripts/verify.py`). Engine work is outside the normal use of this skill; follow `99_System/AGENTS.md`.
