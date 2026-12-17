# Views and summaries

Read when choosing a view type, grouping, kanban, map or a summary.

## View types

```yaml
views:
  - type: table
    name: Table
    order: [file.name, status, due]
    summaries:
      price: Sum
  - type: cards
    name: Gallery
    order: [file.name, cover, description]
  - type: list
    name: List
    order: [file.name, status]
```

All views accept `name`, `order`, `filters`, `groupBy`, `sort`, `limit` and `summaries`.

## Kanban

Requires Obsidian 1.14 or later and a `groupBy` property. Columns follow the grouped values.

```yaml
views:
  - type: kanban
    name: Projects
    groupBy:
      property: note.status
      direction: ASC
    groupOrder:
      - Planned
      - In progress
      - Done
      - null
    order:
      - file.name
      - due
```

- `groupOrder` limits the columns to the listed values in that order; `null` is the column for notes without a value. Leave it out and each distinct value gets a column.
- Dragging a card to another column writes that value to the note's property.
- Only Markdown notes can be dragged, with one exception: grouping by `file.folder`, where the drag moves the file to the folder.
- Grouping by a formula or a file property other than `file.folder` makes cards and columns immovable, and notes cannot be created from a column.

## Map

Needs latitude and longitude properties and the Maps community plugin; take the option names for those two properties from the plugin's own documentation.

```yaml
views:
  - type: map
    name: Places
```

## Sorting

```yaml
sort:
  - property: due
    direction: ASC
  - property: file.name
    direction: ASC
```

The first entry is the main key and later entries break ties. `direction` must be `ASC` or `DESC` in capitals. Text sorts A to Z or Z to A, numbers 0 to 9 or 9 to 0, dates old to new or new to old. Formulas (`formula.x`), file properties (`file.mtime`) and note properties can all be sorted on.

## Built-in summaries

| Name | Applies to | Result |
|---|---|---|
| `Average`, `Median`, `Stddev` | Number | Mean, median, standard deviation |
| `Min`, `Max`, `Sum` | Number | Smallest, largest, total |
| `Range` | Number or date | Max minus min, or latest minus earliest |
| `Earliest`, `Latest` | Date | First or last date |
| `Checked`, `Unchecked` | Boolean | Count of true or false values |
| `Empty`, `Filled` | Any | Count of empty or non-empty values |
| `Unique` | Any | Count of distinct values |

A custom summary is an expression over `values`, defined once and then used by name:

```yaml
summaries:
  mean3: 'values.mean().round(3)'
views:
  - type: table
    name: T
    summaries:
      price: mean3
```
