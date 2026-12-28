---
name: fact-placement
description: "Decide where a story fact lives and whether it earns a note: pick the one zone that owns it, carry its provenance, give a rule its source, limits, divergence and consequence, and choose between extending a note, a new note, a merge, a split, a promotion or a subfolder after searching and auditing. Not for capturing or sealing sources (use source-ingest), querying canon (use canon-query) or running validation gates (use chapter-workflow). Use when asked where to put a character, power, faction, location, timeline entry or idea, whether to make a new note, how to design a magic or cultivation system, or how to record lore."
---

# Fact Placement

One idea: **a fact is usable only when it sits in exactly one zone, carries its provenance, and has a consequence for people in the story. Search and audit before you create: a note exists only when it has a thesis that one link can point to.**

## 1. Procedure

1. **State the fact in one sentence and its entity type** (`chapter`, `character`, `faction`, `era`, `story_bible`, `concept`, `system`, `source`). Without a one-sentence thesis it is a section of a note that exists, not a note.
2. **Find its home** in the table below. One fact, one home. Other notes link to it and never copy it.
3. **Search first.** `nv search "<terms>" --limit 8 --exclude-fanon`, then once without the flag to see whether a simulation already holds the idea. A hit that covers it: extend that note, or promote the simulation (step 5), and stop.
4. **Take a baseline.** `nv connections --note <nearest note>`, then `nv audit` and save the counts of `orphans` and `broken_links`.
5. **Decide.**

| Situation | Action |
|---|---|
| Facts about an entity that already has a note | **Extend** that note under a heading |
| A standalone thesis, a schema type, a hub that can link to it, a real query it answers | **New note** |
| Under about 40 words with no thesis of its own, or two notes that answer the same query | **Merge** into the stronger one |
| Over about 2,500 words, or two entity types, or every inbound link uses a `#Section` anchor | **Split** along heading seams |
| A settled decision in `55_Sandbox/` | **Promote** it to `30_Bible/` or `40_Timeline/`; the simulation stays as history |
| Three or more siblings of one kind that a reader must browse | **Subfolder** (never for one or two notes) |
| A nickname or a spelling variant | **Alias** on the existing note, linked as `[[Note\|Alias]]` |

6. **Act only when asked.** Author zones: propose, then write on the author's OK (`nv write <path> --content ...`). Move a note with `nv mv <src> <dest>` so wikilinks are rewritten. Never write into `10_Sources/`, `15_Canon/` or `90_Archive/`: if a write fails, that is the guard working.
7. **Verify.** `nv index` (`--rebuild` after a split or move), then `nv audit` against the baseline: no new broken links, and no new orphans (a note needs one inbound link, or `standalone: true` when it is deliberately a leaf). Then `nv schema-check --strict`.

## 2. Where each fact lives

| Fact | Home | Access |
|---|---|---|
| Characters by tier, snapshots, relationships | `30_Bible/Characters/` | author |
| Factions, cultures, institutions; places; items; terms | `30_Bible/Factions/`, `Locations/`, `Items/`, `Terminology/` | author |
| Story-adapted rules: fuel, limits, skills, inventions | `30_Bible/Systems_and_Abilities/` | author |
| Arcs, events, eras, state trackers, who-knows-what, open questions | `40_Timeline/` | author |
| What this story changed from canon, and why | `20_Divergence/` | author (fanon) |
| Verified facts of the original work | `15_Canon/` | immutable |
| Raw clips, then sealed sources | `05_Inbox/`, then `10_Sources/` | capture, then immutable |
| Distilled lore that cites sealed sources | `70_Wiki/` | author |
| What-ifs and unapproved drafts | `55_Sandbox/` | staging |
| Critiques, beta feedback, prompts | `60_Craft/` | author |

Lore from outside material goes through `source-ingest`. A wiki claim with no sealed source, or sourced only from a clip still in the inbox, is `inferred`.

## 3. Designing a rule so it makes story

For each system, answer in this order and write the answers into the note:

1. **Source of power.** Where does it come from, and who controls access?
2. **Surface effect** in one or two sentences.
3. **Divergence from canon.** Link the baseline, say what changes and what stays. Canon silence is room to invent, not permission to overwrite.
4. **Limits and failure modes** as checkable conditions, not "it is dangerous". A numeric cost only when a source states it.
5. **Who it shapes.** The institution, trade, rank or taboo that exists because of the rule. This turns a rule into a world.
6. **Unknowns.** Write `Not specified` and propose an open question to the author. Never fill a gap with a guess.

A faction needs a want, a resource, a constraint and one relationship to the protagonist. A timeline row is a relative date, an event and an impact; a future row is marked planned.

## Gotchas

- **Aliases do not resolve links.** A name moved into `aliases:` does not fix `[[Name]]` elsewhere. Write `[[Note|Alias]]`.
- **Short is not sparse.** A 60-word note that states one decision is fine. The rule targets micro-notes with no thesis. Leave unknown fields out or write `Not specified`.
- **A split or move changes paths.** Fix every inbound link in the same change, or `nv audit` reports broken links.
- **A roster is a legitimate big note.** Split it only when a row needs its own thesis.
- A note the AI must not see (a spoiler, a twist before its chapter) carries `ai_visibility: hidden`. It stays in the vault and in `nv audit`, but search, context, the graph and every brief leave it out. Use `--before-chapter` for what is only too early, not secret.
- "Tier" is overloaded: label whether you mean a character tier or a ranking.
- `nv audit` does not measure size. Read `word_count` yourself.

## Quick Decision Checklist

- [ ] One-sentence thesis, one entity type, one home?
- [ ] Searched with and without `--exclude-fanon`, and the audit baseline saved?
- [ ] Extend, new, merge, split, promote, subfolder or alias chosen from the table?
- [ ] A rule has a source, limits, a divergence note and a consequence, with unknowns marked?
- [ ] Wrote only into author zones; `nv audit` and `nv schema-check --strict` show nothing new?

## Deep references

- [references/trigger-evals.md](references/trigger-evals.md): read when editing this description.
