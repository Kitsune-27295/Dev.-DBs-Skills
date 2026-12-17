# Sources: json-canvas

Read for provenance, attribution and what was not verified. Written 2026-11-30.

## Attribution

This skill is a clean-room rewrite in new wording. The idea and the scope (which canvas fields and pitfalls an agent needs) come from the `json-canvas` skill in [`obsidianmd/obsidian-skills`](https://github.com/obsidianmd/obsidian-skills) (plugin `obsidian` 1.2.3), MIT License, Copyright (c) 2026 Steph Ango (@kepano). The upstream licence text is kept in `../../OBSIDIAN-SKILLS-LICENSE.md` and the notice in `../../THIRD_PARTY_NOTICES.md`. The examples are new, written for this skill.

## What the facts rest on

| Source | Status | Used for | Reading limits |
|---|---|---|---|
| Previous vendored copy (upstream 1.2.3), read in this session | read in full | coverage list: node and edge fields, defaults, colors, ids, layout sizes, escaping pitfalls, validation list | upstream text, not an app test |
| JSON Canvas spec 1.0, jsoncanvas.org | not fetched in this session | field names and allowed values come from the upstream skill; the spec is the authority | re-check before publishing outside the vault |
| `vault_formats` canvas validator (installed in `99_System/.venv`) | read in full | error codes and rules in `check_canvas.py`; the 6-digit hex rule | engine behaviour at v0.2.0 |
| Audit `docs/audits/2026-11-30-obsidian-skills.md` (Novo repo) | read in full | condition: ids unique across nodes and edges, edge ends must exist, colors `1`-`6` or hex | rendering not run |

## Tests that did run

- `python -I scripts/test_check_canvas.py`: unit tests of the checker (valid file, duplicate id, dangling edge, missing field, unknown type, colors, sides and ends, exit codes).
- Every JSON block in `references/examples.md` was run through `scripts/check_canvas.py` and passed.

## Claims not adopted or not verified

- "Moving a group moves what is inside it" is Obsidian app behaviour, not part of the file format; not tested here.
- "Obsidian does not resize a node to fit its text" and the size table are guidance, not spec.
- The `check_canvas.py` hex rule is stricter than the spec's description of hex colors, because the vault engine requires `#RRGGBB`.
- No canvas was opened in Obsidian.
