---
name: presentations
description: "Use when asked to make, edit, read, restyle or convert a slide deck: PowerPoint files (.pptx, .potx, .ppt), a pitch or talk deck, speaker notes, filling a company template, or slides as a web page. Covers deck structure, template editing, package pitfalls, native charts, HTML slides, render QA. Not for a single poster or an unnamed deliverable format (`deliverables`), Word files (`word-documents`) or PDF page operations (`pdf-documents`)."
---

# Presentations

One idea: one message per slide, built on the deck's own layouts, and nothing is done until every slide has been looked at.

> **Kind:** procedure, model-invoked. **Role:** deck builder; it keeps the user's template and facts.

## 1. Frame the deck

Audience, purpose (decide, teach, report, pitch), live talk or read alone, length, and editable .pptx or web page. A live deck carries few words and a narration in the notes; a pre-read must stand alone. Lead with the conclusion, then support it; plan about 1.5 to 2 minutes per slide for a talk as a starting point.

Done when: the outline lists one sentence of message per slide.

## 2. Choose the route

| Situation | Route |
|---|---|
| Existing deck or template | edit its slides and layouts: [references/editing-packages.md](references/editing-packages.md), read before touching the file |
| New .pptx | a library already installed (PptxGenJS or python-pptx): [references/generating-pptx.md](references/generating-pptx.md), read before writing the generator |
| Web slides, or converting a deck to a page | [references/html-slides.md](references/html-slides.md), read when the output is HTML |
| Read or summarise | extract titles, text, tables, chart data, alt text and notes in slide order |
| Legacy .ppt | convert with LibreOffice first |

Done when: the route is named and the original is preserved.

## 3. Design before filling

- With no template, fix a small theme first: background, text, one or two accents, two fonts that the recipient's machine has.
- Vary layouts to fit the content (comparison, timeline, big number, chart with takeaway); do not repeat title-plus-bullets on every slide.
- Keep titles in the same place across like slides; left-align body text; keep margins and gaps consistent.
- Floors for a new deck: body about 14 pt, captions about 10 pt. When content does not fit, cut or split; do not shrink. In a template, keep its sizes.
- Charts stay native and editable, state their source, and label axes and units.

Done when: theme and layout per slide are decided.

## 4. Build, then check content

Fill placeholders, put narration in speaker notes, add alt text to pictures. Extract the text back and compare with the outline: order, missing items, leftover template placeholders ("lorem", "xxxx", "click to add").

Done when: extracted text matches the outline and no placeholder remains.

## 5. Look at every slide

Render to images (LibreOffice to PDF to images, or screenshots for HTML) and inspect with fresh eyes: overflow first, then overlaps, edge margins, contrast, broken words, moved template decoration. Fix in the generator or slide XML, render again. A substituted font can hide or invent overflow, so leave slack for fonts the renderer lacks. With no renderer, say the layout is unverified.

Done when: every slide was inspected after the last change, or the gap is stated.

## Gotchas

- A library or LibreOffice opening the file does not show PowerPoint will: it repairs or refuses XML others accept.
- Deleting a shape that has an animation can leave a timing reference that triggers a repair prompt.
- A template with four slots and three items needs the fourth slot removed, not blanked.
- Presenting, sending or publishing the deck needs the user's authorization.

## Quick Decision Checklist

- [ ] One message per slide, order serves the purpose
- [ ] Template and original preserved
- [ ] Numbers sourced, charts native
- [ ] Extracted text checked for leftovers
- [ ] All slides rendered and inspected, or reported unverified

## Evidence

Read when auditing where a rule came from: [references/sources.md](references/sources.md).
