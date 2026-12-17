---
name: story-coauthor
description: "Co-author long-form fiction across seven narrative layers (structure, theme, character arc, worldbuilding, story bible, scene brief, and human-voiced prose) from author notes while preserving the author's original voice and delegating scene drafting, line polishing, and critique to specialized vault skills. Not for single-scene drafting alone (use scene-drafting), line-level AI-tell polishing alone (use prose-revision), or multi-author critique (use authors-council). Use when asked to co-author a story, organize author notes into a story bible, plan a multi-chapter arc, or run the full WriteStory + Humanizer editorial pipeline."
---

# Story Co-Author (Seven-Layer Narrative Pipeline)

One idea: **organize author notes across seven narrative layers, preserve the author's voice, and orchestrate drafting, humanization, and editorial review without inventing unapproved canon.**

## 1. The Seven Narrative Layers

Load only what the current task needs; never rewrite settled canon.

| Layer | Vault Home | Focus |
|---|---|---|
| 1. Structure | `40_Timeline/` | Arc beats, pacing, chapter-to-chapter causality ("therefore/but") |
| 2. Theme | `30_Bible/` / Divergences | Central moral thesis and thematic tension tested by the arc |
| 3. Character Arc | `30_Bible/Characters/` | Want, Need, Lie/Ghost, `character-psychology-profiler` & `3+1` Status |
| 4. Worldbuilding | `30_Bible/Systems_and_Abilities/` | Cosmology mode (`1`, `2A/2B`, `3A/3B`), hard limits, costs |
| 5. Story Bible | `30_Bible/` & `20_Divergence/` | Factions, continuity ledger, open questions, `nv canon-check` |
| 6. Scene Brief | `50_Manuscript/` | Goal, obstacle, POV, emotional turn (delegated to `scene-drafting`) |
| 7. Human Prose | `50_Manuscript/` / `55_Sandbox/` | Voice fidelity, AI-tell removal, zero invented facts (`prose-revision`) |

## 2. Editorial Pipeline (Co-Authoring Workflow)

1. **Context & Research:** Gather author notes and run `nv search` / `nv context --exclude-fanon`. Use `source-ingest` for external historical, technical, or lore references.
2. **Bible & Arc Alignment:** Map notes into Layers 1–5 (`fact-placement`). Flag contradictions or missing `3+1` / psychology fields before drafting.
3. **Drafting:** Delegate chapter/scene prose to `scene-drafting` (`Template-Chapter.md`), keeping the author's cadence and POV syntax.
4. **Humanizer Polish:** Delegate line-level revision to `prose-revision` to remove AI tells (stacked em dashes, "not X but Y", uniform rhythm, telling) and verify against the do-not-touch fact list.
5. **Council / Critique (Optional):** Run `authors-council` or `story-critique` before finalizing.
6. **Gate:** Run `nv chapter-gate <note> --reindex --strict` and `nv canon-check --strict <note>`. Report real output.

## Gotchas

- Never invent canon rules, character deaths, or power upgrades silently; list them under "New facts proposed" for author approval.
- Never let generic "literary" prose overwrite the author's established register or humor.

## Quick Decision Checklist

- [ ] Layers 1–5 checked in the vault before drafting Layer 6?
- [ ] `scene-drafting` and `prose-revision` used for drafting and humanization instead of bypassing gates?
- [ ] All newly proposed facts separated from established canon and gates run?
