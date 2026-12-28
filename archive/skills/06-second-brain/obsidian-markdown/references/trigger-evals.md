# Trigger evals: obsidian-markdown

Read when editing the description. Status: written and split, not run against a host (no automated trigger harness available in this session). Run each prompt about 3 times in a clean session; a should-trigger prompt passes above 0.5, a should-not-trigger below it. Edit from train failures only; pick the iteration by validation rate; check the held-out prompts once at the end.

| id | prompt | expected | split |
|---|---|---|---|
| M1 | add a collapsed callout with a warning to my note on backups | trigger | train |
| M2 | my `[[Backup restore]]` link shows as unresolved even though the note has that alias | trigger | train |
| M3 | the related property in my note shows no link, only [[SQLite]] text | trigger | train |
| M4 | convert this meeting text into an Obsidian note with tags and frontmatter | trigger | validation |
| M5 | my table breaks when I put a wikilink with an alias in a cell | trigger | validation |
| M6 | embed page 3 of the PDF and a heading from another note | trigger | validation |
| M7 | create a .base view of all notes tagged project, grouped by status | not trigger (obsidian-bases) | train |
| M8 | lay out these ideas as a .canvas with groups and arrows | not trigger (json-canvas) | train |
| M9 | search my vault for notes about sqlite and write a wiki summary | not trigger (second-brain-harness) | validation |
| M10 | write a README.md for my GitHub project with a badge table | not trigger (plain Markdown) | train |
| M11 | explain how Markdown headings and bold work | not trigger (assumed knowledge) | validation |
| M12 | make my Notion export importable into Obsidian | not trigger (migration tooling) | validation |
| M13 | I keep seeing a gray box with an icon around my text in reading view, how do I make one with my own color? | trigger | held-out |
| M14 | write a Mermaid sequence diagram in my docs/ folder for GitLab | not trigger (not Obsidian) | held-out |

Design notes:

- M7, M8, M9 are near-misses from the three neighbour skills; M10 to M12 share the word Markdown but are not Obsidian syntax work.
- M13 describes callouts without naming them.
- Train: M1 to M3, M7, M8, M10. Validation: M4 to M6, M9, M11, M12. Held-out: M13, M14.
