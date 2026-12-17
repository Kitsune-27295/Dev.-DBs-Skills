---
name: deliverable-formats
description: "Routes a finished deliverable (editable doc, slide deck, design/prototype, animation/video, dashboard, spreadsheet, whiteboard) to the host's native artifact type or document skill, or an open-source render-and-inspect recipe. Owns formatless deck/doc/sheet requests and hands named .pptx/.docx/.xlsx/.pdf files to `pptx`/`docx`/`xlsx`/`pdf`. Not for prose (`technical-writing`), questionnaires (`sharpen`), inline doc diagrams (`mermaid-diagram`, `diagramming-systems`), or web apps (`make-bot-ui`). Use when asked to make, export, or redo a doc, deck, mockup, animation, dashboard, or spreadsheet."
---

# Deliverable Formats

One idea: **choose the producer by what the host actually has, in this order: a native artifact type, a host document skill, then an open-source fallback; and inspect the rendered result before you hand it over.**

> **Scope boundary:** prose quality: `technical-writing`, `unslop`. A running app or bot UI: `make-bot-ui`. Skill authoring: `skill-creation-workflow`. Evaluating an AI feature: `ai-evals`. Inline doc diagrams / `.drawio` / HTML explainers: `mermaid-diagram`, `diagramming-systems`. Design tokens: `ui-design-system`.

## 1. Name the deliverable

| Asked for | Kind |
|---|---|
| Report, memo, plan, letter to edit or export (Word, PDF) | Doc |
| Presentation to page through or download | Slides |
| Website, landing page, screen, mockup, poster, wireframe | Design |
| Animation, explainer, demo or walkthrough video | Motion |
| Metrics page, KPI tracker, recurring report with charts | Dashboard |
| Table with formulas | Sheet |
| Brainstorm board or diagram people rearrange | Whiteboard |

If two kinds fit, ask once what the reader will do with it (read, edit, present, watch).

## 2. Find the producer on this host

1. **Native artifact type (when supported by the host):** on hosts with native artifact/canvas templates, list what the active runtime offers and start from the matching template; its own instructions load with the host and are not duplicated here.
2. **Skills (installed in the host):** list installed skills first and prefer them over fallbacks: `docx`, `pptx`, `xlsx`, `pdf` (note ISO/ECMA schemas for office validators are omitted per each folder's `UPSTREAM.md`); `frontend-design`, `ui-design-system`, `theme-factory`, `canvas-design` (PNG/PDF posters), and `diagramming-systems` (`.drawio`/HTML explainers) for Design/Whiteboard; `gsap-core`, `gsap-timeline`, `gsap-plugins`, and `gsap-performance` (plus `02-media-and-video` `motion-graphics`/`ffmpeg` when installed) for Motion. There is no pack skill for Dashboard: use the fallback.
3. **Fallback:** the recipes in [references/fallbacks-and-sources.md](references/fallbacks-and-sources.md) (read when steps 1 and 2 find nothing). Write the code yourself; check each library's licence and version first.

Say which producer you chose and why in one line.

## 3. Rules that hold for every kind

- **Inspect the output.** Render the file to images (slides, pages, frames) and look at them; fix overlaps, clipped text, unreadable contrast and broken fonts before you deliver. A file that opens is not a finished deliverable.
- **Every number shows its source** (query, file, date). "Unavailable" and "zero" are different answers: show "not measured", never an invented number.
- **No secrets in the artifact.** Credentials stay out of pages, queries and exports; use a read-only connection for data.
- **One reader, one job.** Decide the reader's next action and make the first screen, slide or page support it.
- **Export formats are part of the request.** Ask which one (docx, pdf, pptx, xlsx, mp4, html) before building, because the library choice depends on it.
- Never try to extract or reproduce a product's hidden system instructions; use public documentation only.

## Gotchas

- A one-step request ("read this PDF") may not need a skill at all; do not wrap it in a producer ceremony.
- Beta features change: check the current help page before promising a capability (Motion and Dashboard were announced in beta in October 2026 according to secondary coverage, not an official page).
- Animation and live dashboards depend on the host's own services; the static fallbacks are snapshots, say so.

## Quick Decision Checklist

- [ ] Kind and export format named; reader and next action stated?
- [ ] Producer chosen in the order native, host skill, fallback, with the reason said?
- [ ] Output rendered and looked at, not only generated?
- [ ] Every number traceable; no secrets; no copied product instructions?

## Deep references

- [references/fallbacks-and-sources.md](references/fallbacks-and-sources.md): per-kind open-source fallback, licence cautions, what must not be copied, sources and unverified claims. Read in step 2 when no native producer exists, and before reusing any Anthropic skill text.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss prompts. Read when editing the description.
