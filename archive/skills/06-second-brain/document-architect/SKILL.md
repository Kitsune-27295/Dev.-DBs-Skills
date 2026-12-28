---
name: document-architect
description: "Architect, structure, edit, and verify high-craft documents across Markdown, Word (.docx), PDF, and compiled manuscripts from Second Brain (`sb search`, wiki/note syntheses) or Narrative Vault (`70_Wiki/`, `nv compile-manuscript`) with two-pass visual/editorial planning and blind-spot reader tests. Not for raw capture ingestion (`source-ingest`), Obsidian Canvas syntax (`json-canvas`), or drafting story prose (`scene-drafting`). Use when turning vault notes or compiled manuscripts into polished memos, specs, bibles, proposals, or reports."
---

# Document Architect

One idea: **combine structural clarity, citation grounding, restrained editorial typography, and blind-spot reader checks with honest verification status (`Verified`, `Partially verified`, `Unverified`, `Blocked`).**

## 1. Execution Mode (Proportionality Gate)

- **Direct Mode:** When complete source notes (`sb search`, `01_Notes/`, or vault wiki syntheses) or a compiled manuscript (`nv compile-manuscript`) already exist, infer safe layout defaults and produce the deliverable directly.
- **Co-Authoring Mode:** For complex multi-section specs or proposals, gather context first, refine section by section, and run a zero-context reader test.

## 2. Three-Pass Workflow

1. **Gather & Two-Pass Design Plan:**
   - Ground every fact in vault sources (`[[source-id]]` or `[[SRC-...]]`).
   - Define 1–2 font families, restrained palette, clear heading hierarchy, and one structural focal point; cut ALL-CAPS eyebrow labels and decorative card clutter.
2. **Structural Drafting:** Draft highest-uncertainty core sections first and summaries last in active voice, keeping one consistent term per concept.
3. **Format Production & Dual Verification:**
   - For `.docx` / `.pdf`, use native styles, explicit DXA table widths, and `keepNext` on headings; inspect rendered pages when rendering tools exist.
   - Run a blind-spot reader test (5–8 questions), run `sb audit` / `nv lore-check` on edited vault notes, and report honest verification status.

## Gotchas

- Never claim a document is visually `Verified` unless rendered pages were actually inspected.
- Never sacrifice source/canon accuracy for decorative formatting.

## Quick Decision Checklist

- [ ] Core high-uncertainty claims verified against vault notes before drafting?
- [ ] Rendered pages (or `sb audit` / `nv lore-check`) inspected before claiming `Verified`?

## Deep references

- [references/sources.md](references/sources.md): provenance from `Second_Brain-Template-Framework` and `narrative-vault-ecosystem`. Read when auditing provenance.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
