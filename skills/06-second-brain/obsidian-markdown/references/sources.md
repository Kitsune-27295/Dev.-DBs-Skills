# Sources: obsidian-markdown

Read for provenance, attribution and what was not verified. Written 2026-11-30.

## Attribution

This skill is a clean-room rewrite in new wording. The idea and the scope (which Obsidian syntax an agent needs) come from the `obsidian-markdown` skill in [`obsidianmd/obsidian-skills`](https://github.com/obsidianmd/obsidian-skills) (plugin `obsidian` 1.2.3), MIT License, Copyright (c) 2026 Steph Ango (@kepano). The upstream licence text is kept in `../../OBSIDIAN-SKILLS-LICENSE.md` and the notice in `../../THIRD_PARTY_NOTICES.md`.

## What the facts rest on

| Source | Status | Used for | Reading limits |
|---|---|---|---|
| Previous vendored copy of this skill (upstream 1.2.3), read in this session | read in full | coverage list: nothing dropped (links, block ids, embeds, callouts, properties, tags, comments, highlights, math, Mermaid, footnotes, table pipes) | upstream text, not a rendering test |
| `SPEC_SCHEMA_AND_LINKS.md`, `AGENTS.md`, `CONVENTIONS.md` (vault) | read in full | Vault rules: file-name link resolution, aliases, quoted wikilinks, tag rules, table pipes, Mermaid quoting | vault contract only |
| Audit `docs/audits/2026-11-30-obsidian-skills.md` (Novo repo) | read in full | adoption conditions; alias and quoting rules marked High confidence | rendering in the app not run (its Gap) |
| `vault_formats` / engine source in `99_System` | read | invalid-frontmatter refusal and audit field names | engine only |
| help.obsidian.md pages (links, embeds, callouts, properties, syntax) | not fetched in this session | none directly | Syntax facts match the upstream skill and the vault spec; re-check against the live help pages before publishing outside the vault |

## Claims not adopted or not verified

- Colored highlight emoji and "Obsidian 1.14.1 or later": taken from upstream, not checked against release notes.
- "An unknown callout type renders like `note`": from general knowledge of the app, not verified here.
- No rendering test in the Obsidian app was done.
