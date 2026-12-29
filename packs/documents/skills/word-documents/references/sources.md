# Sources

Synthesised and rewritten; no paragraph or script copied. Read 2026-12-28. All under `archive/skills/01-dev/documentation/docx/`.

| Source | Contributed | Licence |
|---|---|---|
| `SKILL.md` | route table, generator pitfalls, revision and comment rules | Apache-2.0 |
| `LICENSE.txt`, `UPSTREAM.md` | licence and omissions (validator schemas not vendored) | Apache-2.0 |
| `scripts/__init__.py` | nothing: empty | Apache-2.0 |
| `scripts/accept_changes.py` | accepting revisions goes through LibreOffice and can differ from Word | Apache-2.0 |
| `scripts/comment.py`, `scripts/templates/comments.xml`, `commentsExtended.xml`, `commentsExtensible.xml`, `commentsIds.xml`, `people.xml` | comments span several parts, relationships, content types and body markers | Apache-2.0 |
| `scripts/merge_runs.py` | run fragmentation and safe merge limits | Apache-2.0 |
| `scripts/office/helpers/__init__.py` | safe extraction, path checks, repack without directory entries | Apache-2.0 |
| `scripts/office/helpers/pptx_chart.py`, `pptx_slide.py`, `pptx_theme.py` | nothing for Word | Apache-2.0 |
| `scripts/office/soffice.py` | headless conversion with a separate profile; external links as a risk when rendering untrusted files | Apache-2.0 |
| `scripts/office/validate.py`, `validators/__init__.py`, `base.py`, `docx.py`, `redlining.py` | ids, relationships, content types, delText, untracked-edit comparison, duplicate style ids | Apache-2.0 |
| `scripts/office/validators/pptx.py` | nothing for Word | Apache-2.0 |

Ran here with python-docx 1.2.0: page size default, `.text` skipping `w:ins`, table cells absent from
`document.paragraphs`, `add_comment` writing `word/comments.xml`, the tracked replacement and both text views.
Not run: the npm package docx, LibreOffice, Microsoft Word.

## Executed 2026-12-29

Both python-docx 1.2.0 snippets in `python:3.13-slim`; `soffice --convert-to docx` with LibreOffice 26.8.3.
Not run: the npm package docx, Microsoft Word.
