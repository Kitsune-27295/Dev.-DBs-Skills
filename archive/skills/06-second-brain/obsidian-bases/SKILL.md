---
name: obsidian-bases
description: "Creates, edits, and fixes Obsidian Bases (.base files and inline base code blocks): filters, computed formulas, prefixed properties and display names, summaries, sorting, and table, cards, list, map, and kanban views. Not for Markdown note syntax or frontmatter (use obsidian-markdown), .canvas files (use json-canvas), or vault sb CLI/MCP operations (use second-brain-harness). Use when the user wants a database-like view of notes, a filtered table or kanban board of notes by tag, folder, or property, a computed formula column, or reports raw property headers, ignored sorting, empty formula columns, or YAML errors in a base."
---

# Obsidian Bases

One idea: **a `.base` file is strict YAML that scopes notes with `filters`, computes fields with `formulas`, labels columns under `properties`, and renders `views`; get prefixes, quoting, and casing right and it works.** Requires the Obsidian Bases core plugin enabled.

## Procedure

1. **Open or create the `.base` file** as strict, valid YAML (UTF-8, LF).
2. **Scope notes** with top-level `filters` (applies to all views) and optional per-view `filters`.
3. **Define `formulas`** only for values absent from frontmatter; reference each as `formula.<name>`.
4. **Configure `properties`** using explicit prefixes (`note.<name>`, `file.<name>`, `formula.<name>`) and non-empty `displayName`.
5. **Define `views`** (`table`, `cards`, `list`, `map`, or `kanban`), each with `name` and `order`; add `sort`, `groupBy`, `limit`, and `summaries` as needed.
6. **Validate:** run `sb audit` inside the vault (`cap_vault.validate_base` checks codes `BS001`–`BS009`), then test in Obsidian. Read [references/troubleshooting.md](references/troubleshooting.md) when YAML fails, headers stay raw, or columns render empty.

## Minimal canonical shape

```yaml
filters:                         # optional; applies to all views
  and:
    - 'status == "active"'
    - not:
        - file.hasTag("archived")

formulas:                        # optional
  days_old: '(now() - file.ctime).days'

properties:                      # optional; requires note./file./formula. prefix
  note.status:
    displayName: Status
  formula.days_old:
    displayName: Age (days)

summaries:                       # optional; custom summary formulas
  mean3: 'values.mean().round(3)'

views:
  - type: table                  # table | cards | list | map | kanban
    name: Active
    limit: 50
    groupBy:
      property: status
      direction: ASC
    sort:
      - property: file.name
        direction: ASC
    order:
      - file.name
      - status
      - formula.days_old
    summaries:
      formula.days_old: Average
```

## Filters, properties, and formulas

- **Filters:** a string expression or a single-key object (`and`, `or`, or `not`) mapping to a list of filters. Operators: `==`, `!=`, `>`, `<`, `>=`, `<=`, `&&`, `||`, `!`. Wrap expressions containing `"` or YAML indicators in single quotes.
- **Property namespaces:** note frontmatter (`author` or `note.author`), file metadata (`file.name`, `file.basename`, `file.path`, `file.folder`, `file.ext`, `file.size`, `file.ctime`, `file.mtime`, `file.tags`, `file.links`, `file.embeds`, `file.backlinks`, `file.properties`, `file.file`), and formulas (`formula.<name>`).
  - Bare note properties work in `order`, `filters`, `groupBy`, and `sort`, **never** under `properties:`.
  - Avoid `file.backlinks` (slow, non-reactive) and `file.properties` (non-reactive); prefer `file.links` from the source side.
  - `this` refers to the base file in main view, the host note when embedded, and the active note in the sidebar.
- **Formulas:** date subtraction returns a **Duration**, not a number—extract `.days` / `.hours` / `.minutes` / `.seconds` / `.milliseconds` before calling `.round()`. Guard nullable properties with `if(prop, ..., "")`. Read [references/functions.md](references/functions.md) when writing formulas and needing exact function signatures.

## Views and embedding

- `table`, `cards`, `list`: `order` defines displayed columns/fields; `sort` is a list of `{property, direction}` with uppercase `ASC` or `DESC`.
- `kanban` (Obsidian 1.14+): requires `groupBy.property`; optional `groupOrder` (`null` includes unset notes). Dragging rewrites that property (or moves the file when grouping by `file.folder`); grouping by a formula or other file property is read-only.
- `map`: requires latitude/longitude properties and the Maps community plugin.
- `summaries`: built-in names (`Average`, `Sum`, `Min`, `Max`, `Median`, `Earliest`, `Latest`, `Checked`, `Empty`, `Filled`, `Unique`, etc.) or custom keys under top-level `summaries:`. Read [references/views-and-summaries.md](references/views-and-summaries.md) when configuring view options or summary names.
- **Embedding:** `![[Projects.base]]`, `![[Projects.base#View name]]`, or a fenced ` ```base ` block (where `this` is the containing note).

## Vault boundary

- Owns `.base` syntax rules for this vault (`SPEC_SCHEMA_AND_LINKS.md`); `sb audit` enforces them under `format_issues` (codes BS001–BS009; engine details in `second-brain-harness`). Frontmatter and link rules belong to `obsidian-markdown`.
- `07_Views/` is curator-owned (`vault.map.yaml`): edit `.base` files there only when explicitly requested by the curator; otherwise return the YAML as text.

## Gotchas

- **Raw column header:** key under `properties:` is missing its `note.`, `file.`, or `formula.` prefix, or `displayName` is empty.
- **Sort silently ignored:** `direction` is lowercase (`asc`/`desc`) or `sort` is a string instead of a list of mappings.
- **Empty formula column:** `formula.X` referenced in a view is missing under `formulas:`, or unguarded against missing properties (`if(...)`).
- **Duration error:** `(now() - file.ctime).round(0)` fails; use `(now() - file.ctime).days.round(0)`.
- **YAML syntax break:** unquoted indicators (`: { } [ ] , & * # ? | - < > = % @`) or unescaped `"` inside double-quoted strings—wrap formulas containing `"` in single quotes.
- **Invalid filter object:** filter mapping has more than one key or a non-list value.

## Quick Decision Checklist

- [ ] YAML parses strictly and all formulas with `"` or indicators are quoted?
- [ ] Every key under `properties:` starts with `note.`, `file.`, or `formula.` and has non-empty `displayName`?
- [ ] Every referenced `formula.X` is defined under `formulas:` and guards empty values / Duration math?
- [ ] All `sort` directions are uppercase `ASC`/`DESC`, and every `kanban` view defines `groupBy.property`?
- [ ] Ran `sb audit` (`cap_vault.validate_base`) and stated whether the base was opened in Obsidian?

## Deep references

- [references/functions.md](references/functions.md) — read when writing formulas and needing exact function signatures.
- [references/views-and-summaries.md](references/views-and-summaries.md) — read when configuring view types, grouping, kanban, map, or summary functions.
- [references/examples.md](references/examples.md) — read when adapting a full `.base` template (tasks, reading list, daily notes).
- [references/troubleshooting.md](references/troubleshooting.md) — read when diagnosing YAML errors, missing headers, or empty columns.
- Validation implementation lives in upstream `cap_vault.validate_base` (`BS001`–`BS009`), run via `sb audit` and `99_System/scripts/verify.py`.
- [references/trigger-evals.md](references/trigger-evals.md) — read when tuning this skill's description.
- [references/sources.md](references/sources.md) — read when checking provenance, attribution, or unverified claims.
