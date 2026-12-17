# Troubleshooting

Read when a base shows a YAML error, wrong column headers or an empty column. Run `scripts/check_base.py` first; it names most of these.

## YAML errors

A value containing `:`, `{`, `}`, `[`, `]`, `,`, `&`, `*`, `#`, `?`, `|`, `-`, `<`, `>`, `=`, `%`, `@`, a backtick or `!` must be quoted.

```yaml
# wrong
displayName: Status: Active
# right
displayName: "Status: Active"
```

A formula with double quotes inside goes in single quotes:

```yaml
# wrong
label: "if(done, "Yes", "No")"
# right
label: 'if(done, "Yes", "No")'
```

If the formula holds single quotes as well, switch to a YAML block scalar or double the single quote (`''`).

## Headers show the raw name

`displayName` is ignored when the key under `properties:` has no prefix.

```yaml
# wrong: header stays "status"
properties:
  status:
    displayName: Status
# right
properties:
  note.status:
    displayName: Status
```

An empty `displayName: ""` does not hide a header: it falls back to the raw name, exactly as if it were missing. Use a short real name.

## Formula problems

- **Duration used as a number**: `(now() - file.ctime).round(0)` fails. Read a field: `(now() - file.ctime).days.round(0)`.
- **Missing values**: `(date(due) - today()).days` fails for notes without `due`. Write `if(due, (date(due) - today()).days, "")`.
- **Undefined formula**: `formula.total` in `order` with no `total` under `formulas:` shows nothing, with no error. Define it.
- **Type mismatch**: a text property compared to a number never matches; convert with `number()` or `toString()`.

## Sorting and grouping

- A sort that does nothing: `direction` is lower case, or the sort is a string instead of a list of `property` and `direction`.
- A kanban view with no columns: `groupBy.property` is missing, or `groupOrder` lists values that no note has.

## The file will not open as a base

Check that Bases is enabled (Settings, Core plugins), that the extension is `.base`, and that the YAML parses. A kanban view needs Obsidian 1.14 or later; an older app ignores the view.
