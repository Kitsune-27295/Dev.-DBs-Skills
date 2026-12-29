---
name: deliverables
description: "Use before making a finished piece to hand over: a report or proposal with no format named, a poster or one-page visual, a dashboard snapshot, a code tour, course exercise folders, or when unsure which format or tool fits. Covers producer choice, render inspection, sourced numbers, reader test, visual direction. Not for a named Word, slide, spreadsheet or PDF file (`word-documents`, `presentations`, `spreadsheets`, `pdf-documents`) or prose style (`technical-writing`)."
---

# Deliverables

One idea: pick the producer by what the reader will do and what the host can make, then judge the rendered result, not the code that made it.

> **Kind:** procedure, model-invoked. **Role:** producer; it owns the artifact from format choice to inspected output.

## 1. Name the reader, the job and the format

State who receives it, what they do next (decide, edit, present, print, watch) and the export format. If two formats would fit and the choice changes the work (editable file or fixed layout), ask once.

| Asked for | Route |
|---|---|
| Editable report, memo, letter, contract draft | `word-documents` |
| Deck or slides | `presentations` |
| Table with formulas, data file | `spreadsheets` |
| Fixed-layout file, form, merge, signature | `pdf-documents` |
| Poster, one-page visual | step 4 |
| Dashboard or metrics snapshot | step 2, one self-contained HTML file as the fallback |
| Guided walkthrough of code | step 5 |

Done when: reader, next action and format are written in one line.

## 2. Choose the producer

In this order: a document or artifact type the host offers natively; a document skill the host has installed; your own code with a library already present. Do not install packages without permission, and check a library's licence and version before relying on it. Say which producer you chose and why in one line. A native type or host skill has its own instructions: follow them and do not duplicate them.

A static export is a snapshot: a generated dashboard does not refresh and a generated deck is not a shared live document. Say so.

Done when: the producer is named and known to run here.

## 3. Ground the content, then draft

- Every number carries its source (file, query, date). "Not available" and zero are different answers; print "not measured", never an invented value.
- No credential, token or personal data beyond what the reader needs; data is read through a read-only connection.
- Draft the least certain section first and the summary last. One term per concept. Prose rules belong to `technical-writing`.
- For a document others will act on, run a reader test: give only the file to a fresh context with 5 to 8 questions the intended reader would ask. A wrong or missing answer is a defect in the document.

Done when: each claim and number traces to a source, and the reader test (when run) has no unexplained miss.

## 4. Posters and one-page visuals

1. Write 3 to 6 lines of art direction first: the idea, palette (one dominant colour, one accent), type pairing, one repeated motif. Then build to it.
2. Let form carry the message; text is short and large. Make original work; do not imitate a living artist's signature style or reuse protected characters, logos or brand marks without permission.
3. Use fonts you may embed (for example SIL OFL fonts already on the host) and keep their licence with the output.
4. Refine by removing and aligning, not by adding ornaments.

Done when: the rendered page has nothing clipped, overlapping or touching an edge, and every line is readable at its intended size.

## 5. Code tours

Only when a reusable guided artifact is wanted; a one-off explanation is answered in chat (`poteto-mode`). Read [references/code-tours.md](references/code-tours.md) when writing or checking a `.tour` file.

Done when: every path and line in the tour exists at the revision it names.

## 6. Inspect the render and report

Render the artifact to images (pages, slides, screenshots at the widths it will be seen) and look at each one. Fix overlap, clipping, unreadable contrast, missing glyphs and leftover placeholders, then render again. A file that opens is not a finished deliverable. If nothing here can render it, report the layout as unverified and say what to open it with.

Done when: every page was looked at, or the report says which were not and why.

Read [references/course-exercises.md](references/course-exercises.md) when creating, stubbing or renumbering course exercise folders.

## Gotchas

- A plain "read this file" request needs no producer choice; just read it.
- Check the host's current help before promising a feature: native artifact types change quickly (as of 2026-12, check current docs).
- A claim of "verified" for a layout you only generated is false; only rendered pages count.
- Sending, publishing or sharing the result needs the user's authorization; hand over a file or draft.

## Quick Decision Checklist

- [ ] Reader, next action and format stated
- [ ] Producer chosen (native, host skill, own code) with the reason
- [ ] Numbers sourced; no secrets
- [ ] Rendered pages inspected, or the gap reported
- [ ] Nothing sent or published without authorization

## Evidence

Read when auditing where a rule came from: [references/sources.md](references/sources.md).
