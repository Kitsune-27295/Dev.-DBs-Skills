---
name: deliverable-formats
description: "Routes a request for a finished deliverable (editable doc, slide deck, design or prototype, short animation or explainer video, dashboard, spreadsheet, whiteboard) to the right producer on the current host: a native artifact type or document skill when the host offers one, otherwise an original open-source recipe with a render-and-inspect check. It owns any deck, presentation, document or spreadsheet request that names no file format, and hands a named .pptx, .docx, .xlsx or .pdf file to the vendored `pptx`, `docx`, `xlsx` or `pdf` skill. Not for writing the prose itself (`technical-writing`), a questionnaire that collects answers from a stakeholder (`sharpen`), charts inside a normal reply, or building a web app (`make-bot-ui`). Use when asked to make, export or redo a document, slide deck, presentation, mockup, animation, dashboard or KPI page, or when a host lacks the tool for one of them and you need a fallback."
---

# Deliverable Formats

One idea: **choose the producer by what the host actually has, in this order: a native artifact type, a host document skill, then an open-source fallback; and inspect the rendered result before you hand it over.**

> **Scope boundary:** prose quality: `technical-writing`, `unslop`. A running app or bot UI: `make-bot-ui`. Skill authoring: `skill-creation-workflow`. Evaluating an AI feature: `ai-evals`. A small diagram inside a doc, spec or README: `mermaid-diagram`.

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

1. **Native type:** in the Claude app and in sessions with the artifacts connector, these are artifact templates. List what the account offers and start from the matching one; its own instructions come with it and are not copied into this pack. In the app, the only documented slash command among them is the Motion one (a Motion choice also exists under the message box output menu); the others are requested in conversation.
2. **Skills (installed in the host):** list the installed skills first and use a matching one. The pre-built document skills of the Claude platform are not available in Claude Code (per its documentation), but this pack carries the public originals, vendored unmodified under Apache-2.0, so if the pack is installed they are present; prefer them over the fallback: `docx`, `pptx`, `xlsx`, `pdf`; `frontend-design`, `theme-factory` and `canvas-design` (a static poster or art piece as PNG or PDF; fonts not bundled) for Design; `gsap-core`, `gsap-timeline` and `gsap-performance` (MIT, official GreenSock text) for Motion. Their office validator needs ISO and ECMA schemas that are not redistributed (each folder's `UPSTREAM.md` says how to restore them). There is no pack skill for Dashboard: use the fallback.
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
