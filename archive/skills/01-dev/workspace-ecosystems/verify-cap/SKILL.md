---
name: verify-cap
description: "Project-local verification skill and feature map for capability-ecosystem (Novo): runs doctor checks, drives real CLI/ingest/DAG gates, and records runtime evidence. Not for editing packages/cap-* internals (use package-authoring) or git/release ops (use workspace-ops). Use when verifying a change in `Novo`, before claiming a package fix works, or when checking user-facing CLI/ingest behavior."
---

# Verify `capability-ecosystem` (`cap`)

## Doctor (read-only health check)

```powershell
uv sync --locked --dry-run
uv run python scripts/verify.py
```

## Drive & Evidence

Run the workspace gate first (`scripts/verify.py` enforces manifest parity, `L0 -> L1 -> L2 -> L3` DAG boundaries, no `os.environ` in `packages/*/src/`, `ruff`, `ty check`, and `pytest`):

```powershell
uv run python scripts/verify.py
uv run cap --help
```

Preserve command output and exit code as proof; never weaken `scripts/verify.py` or skip tests to pass (`Done when:` `verify.py` and `cap --help` exit 0).

## Gotchas

- On Windows when `capture-ingest-mcp.exe` is active in the IDE, avoid bare `uv sync` that fails on locked `.exe`; run `.venv/Scripts/python.exe scripts/verify.py`.

## Quick Decision Checklist

- [ ] `scripts/verify.py` passed with zero skipped or weakened checks?
- [ ] Real CLI output (`cap --help` or exercised command) recorded as evidence?

## Feature Map

Read [features/README.md](features/README.md) when looking up user-facing CLI commands, flags, or package entrypoints (`cap-ingest`, `cap-knowledge`, `cap-vault`, `cap-mcp` / `cap` CLI).
