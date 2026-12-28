# Trigger evals: obsidian-bases

Read when editing the description. Status: written and split, not run against a host (no automated trigger harness available in this session). Run each prompt about 3 times in a clean session; a should-trigger prompt passes above 0.5, a should-not-trigger below it. Edit from train failures only; pick the iteration by validation rate; check the held-out prompts once at the end.

| id | prompt | expected | split |
|---|---|---|---|
| B1 | make a .base that lists all notes tagged project in a table, newest first | trigger | train |
| B2 | my base ignores the displayName I set and shows "status" as the header | trigger | train |
| B3 | add a formula column with the days until each note's due date | trigger | train |
| B4 | turn my notes into a kanban board grouped by status | trigger | validation |
| B5 | my sort in the base does nothing | trigger | validation |
| B6 | embed a view of my reading list inside my dashboard note | trigger | validation |
| B7 | add a callout and frontmatter to this note | not trigger (obsidian-markdown) | train |
| B8 | draw my project as a canvas with cards | not trigger (json-canvas) | train |
| B9 | query my vault for notes about sqlite and summarize them | not trigger (second-brain-harness) | validation |
| B10 | design a Postgres table for tasks with an index on due date | not trigger (databases) | train |
| B11 | make an Excel sheet with a formula column for days left | not trigger (spreadsheet) | validation |
| B12 | write a Dataview query for my open tasks | not trigger (different plugin) | validation |
| B13 | I want a gallery of my book notes with the cover picture, in Obsidian, without any plugin | trigger | held-out |
| B14 | what does the Obsidian properties panel do? | not trigger (obsidian-markdown) | held-out |

Design notes:

- B7 to B9 are neighbour near-misses; B10 to B12 share words (table, formula, query) with other tools.
- B13 names neither base nor cards.
- Train: B1 to B3, B7, B8, B10. Validation: B4 to B6, B9, B11, B12. Held-out: B13, B14.
- B12 is a deliberate boundary: Dataview is a community plugin, not Bases.
