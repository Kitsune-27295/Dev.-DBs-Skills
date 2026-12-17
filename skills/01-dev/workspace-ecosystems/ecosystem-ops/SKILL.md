---
name: ecosystem-ops
description: "Operate narrative-vault-ecosystem pipelines (validate-map, sync-repos, verify-all, provision-vault) and assembly tests. Not for editing narrative chapters or lore inside a story vault (use canon-query or chapter-workflow). Use when validating ecosystem.map.yaml, running cross-repo checks, assembling all 4 components, or provisioning a new vault instance."
---

# Ecosystem Operations

One idea: **drive all cross-repo checks and instance provisioning from `ecosystem.map.yaml` via `uv run eco`.**

## 1. Validate & Inspect
1. `uv run eco validate-map`
2. `uv run eco run sync-repos`
3. Preview gates without side effects: `uv run eco run verify-all --dry-run`

## 2. Run Full Verification & Assembly
1. Component gates: `uv run eco run verify-all`
2. End-to-end assembly suite: `uv run pytest assembly -q`

## 3. Provision a Standalone Vault Instance
Run `uv run eco run provision-vault --opt dest=<path> --opt story_id=<Story_Id> --opt profile=full-system`.

## Gotchas
- Never provision inside an existing component repo; `provision-vault` blocks it fail-closed.
- Do not duplicate component tests in `tests/test_eco.py`; keep isolated unit tests there and cross-component checks in `assembly/`.

## Quick Decision Checklist
- [ ] `uv run eco validate-map` passed?
- [ ] `uv run eco run verify-all` and `uv run pytest assembly -q` ran after final edits?
