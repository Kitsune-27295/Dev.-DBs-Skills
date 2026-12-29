# Obsidian Bases

Requires the Bases core plugin. Syntax and view support change between versions: check current docs.

```yaml
filters:
  and:
    - 'status != "done"'
    - file.inFolder("Projects")
formulas:
  days_left: 'if(due, (date(due) - today()).days, "")'
properties:
  note.status:
    displayName: Status
  formula.days_left:
    displayName: Days left
views:
  - type: table            # also cards, list, map, kanban
    name: Open
    groupBy: { property: status, direction: ASC }
    sort:
      - property: due
        direction: ASC
    order: [file.name, status, formula.days_left]
    summaries:
      formula.days_left: Average
```

## Silent failures

| Symptom | Cause |
|---|---|
| Header shows the raw name | key under `properties:` lacks `note.`, `file.` or `formula.`, or `displayName` is empty |
| Sort does nothing | `direction` not `ASC`/`DESC` in capitals, or `sort` is not a list of mappings |
| Empty column | `formula.x` never defined, or no guard for notes without the property |
| Formula error on dates | a date difference is a Duration: read `.days` or `.hours` before `.round()` (check current docs) |
| Filter rejected | a filter object must have exactly one of `and`, `or`, `not`, holding a list |
| YAML error | unquoted `: { } [ ] # * & ? > |`, or `"` inside a double-quoted string; wrap the formula in single quotes |

## Details

- Note properties may be bare in `filters`, `order`, `sort`, `groupBy`, never as keys under `properties:`.
- File fields: `file.name basename path folder ext size ctime mtime tags links backlinks`. `backlinks` and `properties` are slow or do not refresh.
- Useful: `file.hasTag(...)`, `file.hasLink(x)`, `file.inFolder(f)`, `if(c, a, b)`, `date(s)`, `today()`, `now()`, `list.filter/map/reduce` with `value`, `index`, `acc`. In durations `M` is month, `m` is minute.
- `this` is the base file, the embedding note, or the active note in the sidebar.
- Built-in summaries include `Average Median Stddev Sum Min Max Range Earliest Latest Checked Unchecked Empty Filled Unique`; custom ones are expressions over `values` under top-level `summaries`.
- Kanban needs `groupBy.property`; dragging a card writes that property (grouping by `file.folder` moves the file). `groupOrder` limits and orders columns, `null` for unset. Needs app 1.14 or later.
- Map views need latitude and longitude properties and the Maps community plugin.
