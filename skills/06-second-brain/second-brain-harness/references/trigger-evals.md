# Trigger evals: second-brain-harness

Read when editing the description. Status: the set is written and split; it has not been run against a host (no automated skill-trigger harness was available in this session). Run each prompt about 3 times in a clean session with the skill installed; a should-trigger prompt passes above 0.5, a should-not-trigger below it. Edit the description from train failures only; choose the iteration by validation rate; check the held-out prompts once at the end.

| id | prompt | expected | split |
|---|---|---|---|
| H1 | what do my notes say about restoring a sqlite backup? | trigger | train |
| H2 | clip https://example.com/wal-mode into my second brain so I can read it later | trigger | train |
| H3 | remember that we chose WAL mode, add it to my memory | trigger | train |
| H4 | is my vault healthy? check for broken links and orphan notes | trigger | train |
| H5 | write a wiki note on the single responsibility principle from what I already captured | trigger | validation |
| H6 | search my vault for anything about dependency direction and give me the sources | trigger | validation |
| H7 | add a callout and a quoted wikilink property to this note | not trigger (obsidian-markdown) | train |
| H8 | build a .base view that lists my notes grouped by status | not trigger (obsidian-bases) | train |
| H9 | draw a .canvas mind map of these ideas | not trigger (json-canvas) | validation |
| H10 | search the web for the latest SQLite release notes | not trigger (web search; not the vault) | train |
| H11 | fix a bug in 99_System/src/sb_system/engine.py | not trigger (engine code; upstream or engineering workflow) | validation |
| H12 | continue the story in my fiction vault, keep the character arcs consistent | not trigger (creative vault) | validation |
| H13 | which of my 02_Wiki notes mention hexagonal architecture? (no mention of "vault") | trigger | held-out |
| H14 | write me a general note-taking template for Obsidian | not trigger (syntax or templates, not the harness) | held-out |

Notes on the design:

- H7 to H9, H11 and H12 are near-misses: they share words with the skill (note, vault, write, canvas) but belong to a neighbour.
- H13 names no tool and not the word "vault": the need is real but unnamed.
- Positives and negatives appear in both splits. Train: H1 to H4, H7, H8, H10. Validation: H5, H6, H9, H11, H12. Held-out: H13, H14.
