---
name: chapter-workflow
description: "Validate chapters, CCF v1.1 character/world schemas, wikilink moves, and lore consistency via nv CLI. Not for canon research queries (use canon-query) or clipping external URLs (use source-ingest). Use when editing chapters, character sheets, or renaming notes."
---

# Chapter, Schema & Move Workflow

One idea: **run strict schema, link, and lore checks after every chapter or CCF entity edit.**

## 1. Validate Edits
1. Chapter gate: `nv chapter-gate <rel_path> --strict`
2. CCF schema check: `nv schema-check --strict`
3. Lore & seal integrity: `nv lore-check`

## 2. Rename or Move Notes Safely
Use `nv mv <src_rel> <dest_rel>` so `[[wikilinks]]` rewrite automatically across the vault.

## 3. Compile for a reader
One file with the chapters in order, for a beta reader or a post: `nv compile-manuscript --lang pt-BR --status review`. It writes `55_Sandbox/Compiled/Manuscript.md`, leaves scene sketches out and reports the word count.

## Gotchas
- `nv chapter-gate` does not reindex unless `--reindex` is passed.
- Word-band warnings do not fail `--strict`, but broken links, secrets, or schema violations do.

## Quick Decision Checklist
- [ ] `nv chapter-gate --strict`, `nv schema-check --strict`, and `nv lore-check` ran after final edits?
