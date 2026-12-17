# Sources: obsidian-bases

Read for provenance, attribution and what was not verified. Written 2026-11-30.

## Attribution

This skill is a clean-room rewrite in new wording. The idea and the scope (which Bases keys, functions and pitfalls an agent needs) come from the `obsidian-bases` skill in [`obsidianmd/obsidian-skills`](https://github.com/obsidianmd/obsidian-skills) (plugin `obsidian` 1.2.3), MIT License, Copyright (c) 2026 Steph Ango (@kepano). The upstream licence text is kept in `../../OBSIDIAN-SKILLS-LICENSE.md` and the notice in `../../THIRD_PARTY_NOTICES.md`. The examples are new, written for this skill.

## What the facts rest on

| Source | Status | Used for | Reading limits |
|---|---|---|---|
| Previous vendored copy (upstream 1.2.3: SKILL.md and FUNCTIONS_REFERENCE.md), read in this session | read in full | coverage list: schema, filters, properties, formulas, Duration rules, views, kanban, summaries, embedding, quoting, troubleshooting, all function tables | upstream text, not an app test |
| help.obsidian.md Bases pages (syntax, functions, views) | not fetched in this session | none directly | function signatures and view behaviour come from the upstream skill; re-check against the live help pages before publishing outside the vault |
| `vault_formats` bases validator (installed in `99_System/.venv`) | read in full | rules and codes BS001 to BS009 in `check_base.py` | engine behaviour at v0.2.0 |
| `SPEC_SCHEMA_AND_LINKS.md`, `AGENTS.md`, `vault.map.yaml` (vault) | read in full | Vault rules; `07_Views/` is not agent-writable | vault contract only |
| Audit `docs/audits/2026-11-30-obsidian-skills.md` (Novo repo) | read in full | conditions: `note.` prefix, empty `displayName` fallback, uppercase sort, kanban `groupBy` | rendering in the app not run (its Gap) |

## Tests that did run

- `python -I scripts/test_check_base.py`: unit tests of the checker for each code BS001 to BS009 plus valid files and exit codes (needs PyYAML).
- Every YAML block in `references/examples.md` and `references/views-and-summaries.md` was run through `scripts/check_base.py` and passed.

## Claims not adopted or not verified

- "Kanban needs Obsidian 1.14 or later" and "older apps ignore the view": from upstream and the audit's risk list; not checked against release notes.
- Map view details (Maps community plugin, option names): upstream states the requirement; option names are deliberately not given.
- The inline example filter `file.hasLink(this.file)` follows the documented `hasLink` signature but was not run in Obsidian.
- `custom summary` expressions such as `values.mean().round(3)` are copied in shape from upstream; not run.
- No base was opened in Obsidian; the header and sort behaviours are as documented upstream and in the audit.
