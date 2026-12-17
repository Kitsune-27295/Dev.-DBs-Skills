# Build gates, detection and safety

Read when a build is refused, a file is missing from the map, or you need to explain what the tool will and will not touch.

## What is mapped

Walks the folder without following symlinks. Skipped directories: `.git`, `node_modules`, `__pycache__`, `.venv`, `venv`, any folder containing `pyvenv.cfg`, `dist`, `build`, `vendor`, `site-packages`, caches, `kmap-out` and whatever the root `.gitignore` or `.kmapignore` names (simple patterns: names, globs, `**/`, trailing `/`; no negation). Files over 1 MB, binary files and `*.min.js` are skipped. `detect` prints the counts by reason.

Parsed: `.py` (syntax tree); `.js .jsx .mjs .cjs .ts .tsx`, `.php`, `.go .java .kt .kts .cs .rs .rb .swift .c .h .cpp .cc .cxx .hpp .scala .dart .lua` (patterns); `.md .markdown .txt`. `export`, `watch` and `mcp` only read the finished map; `watch` polls and rebuilds through the same gates. Listed as needing semantic extraction: pdf, docx, pptx, xlsx, images, audio, video. Any other existing file is remembered by path only so links to it resolve to an `asset` node.

## Guards

| Guard | Behaviour |
|---|---|
| Empty corpus | Refuses (exit 3), with the exclusion counts |
| Shrink | Refuses when the new map has under half the nodes of a previous map of at least 20 nodes; `--force` overrides |
| Output containment | Writes only `<root>/kmap-out/`; refuses a link, a plain file or an escaping output folder, and refuses any link or folder among its own files (`kmap.db`, `-wal`, `-shm`, `GRAPH_REPORT.md`, `curation.tsv`, `.lock`) |
| Links | Symlinks, Windows junctions and reparse points are never followed during detection |
| Trust in an old map | A `kmap.db` is reused only when its schema, extractor version and folder match; otherwise everything is re-extracted |
| Lock | One build or ingest at a time (`kmap-out/.lock`, owner token; a holder only removes its own lock; refreshed during long builds; a lock untouched for 10 minutes is stale) |
| Hostile files | Lines over 1,000 characters are truncated before pattern matching, scans are linear or bounded, and a file that crashes its extractor is marked `parse_error` while the build continues |
| Sensitive names | `.env`, `.env.*`, `*.pem`, `*.key`, `*.pfx`, `*.p12`, `id_rsa*`, `credentials*`, `secrets*`, `.netrc` and similar are skipped; `.env.example` style samples are kept. Names are listed, content is never read |
| Redaction | Private-key blocks, cloud and VCS tokens, JWTs, bearer tokens, credentials inside URLs and `password`/`secret`/`token` assignments (quoted or not) with literal values are replaced by `[REDACTED]` in bodies, labels, notes and the cache before indexing. This is a safety net, not a scanner: do not rely on it to clean a leaked secret |
| Query gate | A query containing a credential-shaped string or an obvious prompt-injection phrase is refused (exit 4). Plain prose such as "token: validation_flow" is allowed |
| Ingest | The whole fragment is validated first: types, size limits, relation shape, an existing in-folder file for every `file`, full coverage of text files, tier and confidence pairs. Nothing is stored on any failure (exit 3). The stored hash is that of the file on disk at ingest time; a fragment is dropped when its file is deleted or changed |
| Search syntax | Query words are reduced to letters and digits and quoted, so FTS operators in a question are inert |

## Incremental builds

Per-file facts are cached by content hash and extractor version, so a rebuild re-parses only changed files and always re-resolves links across all files. A file with the same size and modification time as at the last build is not even read or hashed (`build --full` ignores this shortcut). A file edited without changing its size and timestamp, which only deliberate tooling does, would be missed until `--full`. Semantic rows are kept only while the hash of their file is unchanged.

## Exit codes

0 ok; 1 no evidence, nothing found, or `health --strict` found a stale map; 2 unknown name or bad input; 3 build or ingest refused; 4 query refused; 5 no map built.

`embed` and `query` are the only commands that open a connection. They call an embedding service only on 127.0.0.1, localhost (pinned to 127.0.0.1) or ::1 over http, never through a system proxy, and refuse every redirect. Nothing is sent unless a map was embedded or `embed` was run. The text sent is each node's label, the first 700 characters of its body (already secret-scrubbed) and its path.

Syntax trees are optional. If the `tree_sitter` package and a grammar (`tree_sitter_typescript`, `tree_sitter_javascript`, `tree_sitter_php`) import, `tsadapt.py` replaces the pattern-based definitions, base classes and calls of `.ts .tsx .js .jsx .mjs .cjs .php` files with ones read from the tree; imports, routes and links still come from the patterns. `KMAP_TREE_SITTER=0` turns it off. The grammars in use are part of the extractor identity, so installing or removing one makes the next `build` re-read every file of that kind. A grammar that does not fit the installed `tree_sitter`, a tree over 400,000 nodes or a parse error falls back to the patterns; when a tree has syntax errors, the definitions the patterns found and the tree lost are kept. At most 5,000 distinct calls are kept per file. `kmap health` shows the grammars the map was built with and the ones installed now.
