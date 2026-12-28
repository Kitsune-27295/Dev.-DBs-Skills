---
name: obsidian-markdown
description: "Authors, refactors, and fixes Obsidian Flavored Markdown notes: wikilinks, block references, embeds, callouts, YAML properties (frontmatter), tags, comments, highlights, math, Mermaid diagrams, footnotes, and tables. Not for .base database views (use obsidian-bases), .canvas files (use json-canvas), or vault sb CLI/MCP operations (use second-brain-harness). Use when the user asks to write, clean up, or review an Obsidian note, add a callout, embed, or Mermaid diagram, link notes, configure properties or tags, or reports a broken link, unlinked property, or misrendered table or callout."
---

# Obsidian Flavored Markdown

One idea: **Obsidian extends CommonMark and GFM tables with wikilinks, embeds, callouts, and YAML properties; use extensions only where they add clarity, and keep links and frontmatter in shapes the vault resolves.** Standard Markdown is assumed known; this skill covers Obsidian extensions and vault link/property rules.

## Procedure

1. **Write YAML properties first** between `---` fences. Ensure strict valid YAML with plural keys (`tags`, `aliases`, `cssclasses`) and quoted wikilinks. Read [references/properties-and-tags.md](references/properties-and-tags.md) when typing properties or debugging tags.
2. **Author the body** in clean Markdown, following `CONVENTIONS.md` (curator style wins on conflict).
3. **Link internal notes** with `[[Note]]` (exact filename, never bare alias); use standard Markdown links only for external URLs.
4. **Add embeds or callouts** only when inline context helps: read [references/embeds.md](references/embeds.md) for non-note embeds and [references/callouts.md](references/callouts.md) for callout types/nesting.
5. **Verify against vault rules** (`sb audit` when in the vault) and state whether reading view was inspected in Obsidian.

## Extensions quick reference

Links and block ids:

```markdown
[[Note]]   [[Note|display]]   [[Note#Heading]]   [[Note#^block-id]]   [[#Local heading]]
```

Place `^block-id` at the end of a paragraph, or on its own line after a blank line following a list or blockquote.

| Feature | Syntax |
|---|---|
| Embed | `![[Note]]`, `![[Note#Heading]]`, `![[img.png\|300]]`, `![[doc.pdf#page=3]]` |
| Callout | `> [!tip] Title` (`-` collapsed / `+` open after `]`) |
| Inline tag | `#tag`, `#parent/child` (must contain >= 1 non-digit) |
| Comment (hidden in reading view) | `%%inline%%` or multi-line `%%` fence |
| Highlight / Colored (Obsidian 1.14.1+) | `==text==` / `==🔴text==` (leading 🔴 🟠 🟡 🟢 🔵 🟣 only) |
| Math | Inline `$e^{i\pi}+1=0$`; display `$$` on own lines |
| Footnote | `text[^1]` + `[^1]: note`, or inline `text^[note]` |
| Diagram | Fenced ` ```mermaid ` block (add `class NodeName internal-link;` for note links; never ASCII art) |

Tables require a blank line before the header row; escape every literal pipe inside cells as `\|` (including `[[Note\|alias]]`).

## Vault rules (`SPEC_SCHEMA_AND_LINKS.md`)

This skill owns note link and property syntax for the Second Brain vault; `second-brain-harness` owns the CLI/MCP enforcement engine.

- **Exact filename resolution:** `aliases` only feed autocomplete—a bare `[[Alias]]` fails `sb audit`. Write `[[Note|Alias]]`.
- **Forbidden filename characters:** `#`, `|`, `^`, `:`, `[`, `]`, `%`. Renaming a note requires updating all inbound links.
- **Quoted property wikilinks:** write `related: "[[Other Note]]"` and source lists as `- "[[20261116-sqlite-backup-guide]]"`. Unquoted `[[...]]` parses as a nested YAML list and breaks Obsidian's graph.
- **Strict frontmatter:** `sb write` rejects invalid YAML; `sb audit` flags existing files under `invalid_frontmatter`. Quote values containing `: ` or `#`; indent lists with spaces.
- **Plural property keys:** use `tags`, `aliases`, `cssclasses` (never deprecated singular forms).
- **Non-links:** `[[...]]` inside code spans/blocks or captured text (`00_Inbox/`, `03_Sources/`) is ignored by `sb`.
- **Connectivity:** every compiled note requires at least one inbound link unless it sets `standalone: true`.

## Gotchas

- **Unresolved `[[Alias]]`:** autocompletes in Obsidian UI but breaks vault link audits; always use `[[Note|Alias]]`.
- **Unquoted property link:** `related: [[Note]]` becomes `[["Note"]]` in YAML and renders no link.
- **All-digit tags:** `#1984` is not a tag; `#1984book` is. Spaces terminate tags.
- **Unescaped table pipe:** `[[Note|alias]]` inside a table splits the column; escape as `[[Note\|alias]]`.
- **List block id placement:** put `^id` after a blank line beneath the whole list, not inline on one item.
- **Mermaid punctuation:** quote labels with spaces or parentheses (`A["Label (detail)"]`).
- **Hidden notes:** prefer `%%...%%` over HTML comments so Obsidian strips them cleanly in reading view.

## Quick Decision Checklist

- [ ] Frontmatter parses as strict YAML with plural `tags`, `aliases`, `cssclasses`?
- [ ] Every wikilink in frontmatter is quoted and every body `[[link]]` targets an existing filename?
- [ ] Aliases use `[[Note|Alias]]` (and `[[Note\|Alias]]` inside tables)?
- [ ] Diagrams use Mermaid with quoted labels (no ASCII art)?
- [ ] Checked `CONVENTIONS.md` and stated whether Obsidian reading view was verified?

## Deep references

- [references/properties-and-tags.md](references/properties-and-tags.md) — read when adding typed properties, date/list values, or troubleshooting tags.
- [references/embeds.md](references/embeds.md) — read when embedding images, PDFs, audio, bases, lists, or search queries.
- [references/callouts.md](references/callouts.md) — read when selecting callout types, aliases, nesting, or custom styling.
- [references/trigger-evals.md](references/trigger-evals.md) — read when tuning this skill's description.
- [references/sources.md](references/sources.md) — read when checking provenance, attribution, or unverified claims.
