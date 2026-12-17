---
name: package-authoring
description: "Authoring and refactoring modules inside `packages/cap-*` while preserving the L0-L3 DAG, inward dependency policy, explicit config injection, fail-closed security guards, and colocated tests. Not for running workspace verification or git/CI workflows (use workspace-ops). Use when adding, editing, or reviewing Python modules, DTOs, guards, or tests in `packages/cap-*`."
---

# Package Authoring Workflow

1. Check the target package's layer in `AGENTS.md` (`L0`..`L3`) and confirm imports point strictly downward with policy kept inside `L0`/`L1` and I/O adapters kept in `L2`/`L3`.
2. Reuse existing primitives (`cap_contracts.scrub_secrets`, `cap_guard.ZoneWriteGuard`, `cap_guard.file_lock`) and update callers in place rather than leaving split `*V2`/`*_new` duplicates.
3. Add or update colocated unit tests under `packages/<pkg>/tests/` for every new branch, edge case, or bug fix.
4. Run `uv run python scripts/verify.py` and confirm zero DAG/purity/lint/type/test failures (`Done when:` `verify.py` exits 0 and `tests/consumer_surface.json` + `docs/flows.md` stay accurate).

## Gotchas

- Never import `os.environ` or layer-violating packages inside `packages/cap-*/src/*/core/`.
- Update `pyproject.toml`, `__init__.py` exports, and package unit tests together before bumping via `.changesets/`.

## Quick Decision Checklist

- [ ] Layer `L0 -> L1 -> L2 -> L3` DAG and core purity preserved?
- [ ] Full `scripts/verify.py` passed after final edit?
