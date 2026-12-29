# Sources

Synthesised and rewritten; no paragraph or script copied. Read 2026-12-28. Paths below are under
`archive/skills/01-dev/documentation/pptx/` unless they start with `upstream/`.

| Source | Contributed | Licence |
|---|---|---|
| `SKILL.md` | deck structure, design floors, generator pitfalls, content and visual QA | Apache-2.0 |
| `LICENSE.txt`, `UPSTREAM.md` | licence and omissions | Apache-2.0 |
| `scripts/__init__.py` | nothing: empty | Apache-2.0 |
| `scripts/add_slide.py`, `scripts/clean.py` | registrations for a new slide, shared parts, orphan removal | Apache-2.0 |
| `scripts/apply_theme.js` | generator writes a stock theme | Apache-2.0 |
| `scripts/slide_text.py`, `scripts/thumbnail.py` | what to extract; hidden slides and labelling | Apache-2.0 |
| `scripts/office/helpers/__init__.py`, `soffice.py` | safe extraction and repack, headless rendering | Apache-2.0 |
| `scripts/office/helpers/pptx_chart.py`, `pptx_slide.py`, `pptx_theme.py`, `validators/pptx.py`, `validators/base.py`, `validate.py`, `validators/__init__.py` | repair triggers and package rules | Apache-2.0 |
| `scripts/office/validators/docx.py`, `redlining.py` | nothing for slides | Apache-2.0 |
| `upstream/ecc/skills/frontend-slides/SKILL.md`, `STYLE_PRESETS.md`, `viewport-base.css` | viewport fit, density, sizes to check, negated-function trap; preset catalogue not carried | MIT (ECC repository) |
| `upstream/ecc/skills/frontend-slides/animation-patterns.md`, `html-template.md` | reduced motion, edit-state leak on export; effects not carried | MIT (ECC repository) |
| `upstream/ecc/skills/frontend-slides/scripts/export-pdf.sh`, `extract-pptx.py` | loopback-only server with path confinement, screenshot export, extraction scope | MIT (ECC repository) |

Ran here: the slide-order function on a synthetic package. Not run: PptxGenJS, python-pptx, LibreOffice,
PowerPoint, a browser.

## Executed 2026-12-29

Slide-order function on a python-pptx 1.0.2 deck; `.slide` CSS in Chromium (Playwright image v1.66.1-noble).
Not run: PptxGenJS, PowerPoint.
