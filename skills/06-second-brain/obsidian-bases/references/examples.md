# Base examples

Read when you need a complete base to adapt. Each block passes `scripts/check_base.py`. Property names (`status`, `due`, ...) are examples; use the vault's own.

## Contents
- [Task tracker](#task-tracker)
- [Reading list](#reading-list)
- [Daily notes index](#daily-notes-index)
- [Notes that link to the current note (inline)](#notes-that-link-to-the-current-note-inline)

## Task tracker

```yaml
filters:
  and:
    - file.hasTag("task")
    - 'file.ext == "md"'

formulas:
  days_left: 'if(due, (date(due) - today()).days, "")'
  overdue: 'if(due, date(due) < today() && status != "done", false)'
  urgency: 'if(priority == 1, "High", if(priority == 2, "Medium", "Low"))'

properties:
  note.status:
    displayName: Status
  formula.days_left:
    displayName: Days left
  formula.urgency:
    displayName: Urgency

views:
  - type: table
    name: Open tasks
    filters:
      and:
        - 'status != "done"'
    groupBy:
      property: status
      direction: ASC
    sort:
      - property: due
        direction: ASC
      - property: file.name
        direction: ASC
    order:
      - file.name
      - status
      - formula.urgency
      - due
      - formula.days_left
    summaries:
      formula.days_left: Average
  - type: kanban
    name: Board
    groupBy:
      property: note.status
      direction: ASC
    groupOrder:
      - todo
      - doing
      - done
    order:
      - file.name
      - due
```

## Reading list

```yaml
filters:
  or:
    - file.hasTag("book")
    - file.hasTag("article")

formulas:
  est_time: 'if(pages, (pages * 2).toString() + " min", "")'
  icon: 'if(status == "reading", "In progress", if(status == "done", "Done", "To read"))'

properties:
  note.author:
    displayName: Author
  formula.icon:
    displayName: State
  formula.est_time:
    displayName: Est. time

views:
  - type: cards
    name: Library
    filters:
      not:
        - 'status == "dropped"'
    order:
      - cover
      - file.name
      - author
      - formula.icon
  - type: table
    name: Queue
    filters:
      and:
        - 'status == "to-read"'
    order:
      - file.name
      - author
      - pages
      - formula.est_time
```

## Daily notes index

```yaml
filters:
  and:
    - file.inFolder("Daily Notes")
    - '/^\d{4}-\d{2}-\d{2}$/.matches(file.basename)'

formulas:
  weekday: 'date(file.basename).format("dddd")'
  words: '(file.size / 5).round(0)'

properties:
  formula.weekday:
    displayName: Day
  formula.words:
    displayName: Approx. words

views:
  - type: table
    name: Recent
    limit: 30
    sort:
      - property: file.mtime
        direction: DESC
    order:
      - file.name
      - formula.weekday
      - formula.words
      - file.mtime
```

## Notes that link to the current note (inline)

Put this in a note as a fenced block with the language `base`; `this` is that note.

```yaml
filters:
  and:
    - 'file.hasLink(this.file)'
views:
  - type: table
    name: Table
    order:
      - file.name
```

Test the filter in Obsidian before relying on it; the vault checker only validates the shape.
