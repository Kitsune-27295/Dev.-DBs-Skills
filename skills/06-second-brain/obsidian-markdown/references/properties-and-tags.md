# Properties and tags

Read when adding or typing properties, or when a tag or property misbehaves. Link and quoting rules are in `SKILL.md` ("Vault rules"); they are not repeated here.

## Shape

Properties are YAML at the very top of the file, between two `---` lines:

```yaml
---
title: Restore a database backup
date: 2026-11-16
tags:
  - sqlite
  - ops/backup
aliases:
  - Backup restore
cssclasses:
  - wide
status: draft
rating: 4.5
reviewed: false
due: 2026-12-01T14:30:00
related: "[[SQLite]]"
---
```

## Types

The property type is set per property name in the vault, not in the file. These are the types the editor offers and how a value must look to be read as that type:

| Type | Value in YAML |
|---|---|
| Text | `title: My title` |
| Number | `rating: 4.5` |
| Checkbox | `reviewed: true` |
| Date | `date: 2026-11-16` |
| Date and time | `due: 2026-11-16T14:30:00` |
| List | a YAML list, or `[one, two]` |
| Tags | only for the `tags` property |

A link goes in a text or list property as a quoted wikilink. A list of links is a list of quoted strings:

```yaml
related:
  - "[[SQLite]]"
  - "[[Clean Architecture]]"
```

## Default properties

- `tags`: labels, searchable and shown in the graph.
- `aliases`: other names offered when typing a link. They never make a link resolve.
- `cssclasses`: CSS classes applied to the note in editing and reading view.

## Tag syntax

```markdown
#tag   #nested/tag   #tag-with-dashes   #tag_with_underscores
```

A tag may contain letters (any language), digits, `_`, `-` and `/`. It needs at least one non-digit (`#1984book`, not `#1984`). A space ends it, so `#my tag` is the tag `#my`. In frontmatter, list the tags without the `#`:

```yaml
tags:
  - tag1
  - nested/tag2
```

## When YAML fails

- A value with `: ` or starting with `#`, `[`, `{`, `*`, `&`, `!`, `|`, `>`, `%` or `@` must be quoted.
- Use spaces, never tabs, for indentation.
- One `---` pair only; a second block lower in the file is body text.
- If the frontmatter does not parse, the app shows the raw text and the vault engine refuses to write the note (`second-brain-harness`).
