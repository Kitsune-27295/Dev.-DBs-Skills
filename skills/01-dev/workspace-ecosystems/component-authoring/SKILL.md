---
name: component-authoring
description: "Add or refactor code, schemas, templates, or harness assets across the 4 Component Repos without creating role overlap. Not for operating eco CLI pipelines (use ecosystem-ops) or writing story prose (use chapter-workflow). Use when deciding which component owns a change, updating Novo Contract C adapters, or editing schemas/templates."
---

# Component Authoring & Role Routing

One idea: **place every change in its single owning component so schemas, engine, template, and harness never drift.**

## 1. Ownership Matrix
- Schema enums, `note_schemas.json`, `vault_map.json`, MDM defaults → `narrative-standards/`.
- Domain rules (`lore-check`, `chapter-gate`), `Novo` (`cap-*`) adapters, `nv`/`nv-mcp`, `init`/`upgrade`/`mv` → `narrative-engine/`.
- Starter Markdown folders, entity templates, Obsidian views, `setup-nv.py` → `narrative-template/`.
- Agent rules, skills, hooks, `AGENTS/CLAUDE/GEMINI`, `nv-harness-audit` → `narrative-harness/`.

## 2. Verify After Any Component Edit
1. Run that component's own `ruff` + `mypy` + `pytest`.
2. Run `uv run pytest assembly -q` at Meta-repo root if cross-component contracts changed.

## Gotchas
- Never copy `note_schemas.json` into `narrative-engine` or `narrative-template`; load via `narrative_standards`.
- Never copy `.agents/` files into `.claude/`; run `generate_claude_pointers` instead.

## Quick Decision Checklist
- [ ] Does the change touch only its owning component repo?
- [ ] Zero reimplementation of `cap_contracts`, `cap_guard`, `cap_ingest`, `cap_knowledge`, `cap_providers`, `cap_runtime`, or `cap_vault`?
