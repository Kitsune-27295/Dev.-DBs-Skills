# `capability-ecosystem` Feature Map

| Feature | Surface | Entry / Driver | Observable Proof |
|---|---|---|---|
| Web & YouTube Ingest | Python API / CLI | `cap_ingest.scrape_url`, `cap_ingest.map_site` | `uv run pytest packages/cap-ingest/tests -q` passes (`test_firecrawl_clipper_parity.py`, `test_ingest.py`) |
| Sealed Vault Capture | Library / CLI | `cap_ingest.write_sealed_capture` | `sealed_sha256` frontmatter matches body; verified by `packages/cap-vault/tests/test_vault.py` |
| Hybrid Knowledge Search | Library / MCP | `cap_knowledge` | `uv run pytest packages/cap-knowledge/tests -q` passes |
| Unified CLI & MCP Gateway | CLI / MCP | `uv run cap --help`, `uv run cap-mcp --help` | Zero exit code; `packages/cap-runtime/tests/test_harness_mcp_signals_cli.py` passes |
| 4-Layer DAG & Purity | Workspace Gate | `uv run python scripts/verify.py` | Prints `All workspace verification gates passed.` |
