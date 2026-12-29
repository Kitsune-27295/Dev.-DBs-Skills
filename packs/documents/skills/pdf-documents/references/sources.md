# Sources

Synthesised and rewritten; no paragraph or script copied. Read 2026-12-28.

| Source | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/documentation/pdf/SKILL.md` | operation map, OCR route, subscript-glyph pitfall left to generators | Apache-2.0 |
| `archive/skills/01-dev/documentation/pdf/FORMS.md` | fields versus flat pages, structure before visual estimate, box validation | Apache-2.0 |
| `archive/skills/01-dev/documentation/pdf/REFERENCE.md` | library set and licences, encryption and repair options | Apache-2.0 |
| `archive/skills/01-dev/documentation/pdf/LICENSE.txt`, `UPSTREAM.md` | licence only | Apache-2.0 |
| `.../pdf/scripts/check_bounding_boxes.py`, `create_validation_image.py`, `extract_form_structure.py`, `convert_pdf_to_images.py` | coordinate systems, overlap check, render to verify | Apache-2.0 |
| `.../pdf/scripts/check_fillable_fields.py`, `extract_form_field_info.py`, `fill_fillable_fields.py`, `fill_pdf_form_with_annotations.py` | field inventory, state values, id validation, annotation filling | Apache-2.0 |
| `upstream/ecc/skills/esign-field-placement/SKILL.md`, `references/placement-checklist.md` | target binding, calibration, draft-by-default send gate | MIT (ECC repository) |
| `upstream/ecc/skills/nutrient-document-processing/SKILL.md` | only the transferable point: a hosted document API is an upload that needs authorization; product commands not carried | MIT (ECC repository) |
| `upstream/ecc/skills/visa-doc-translate/SKILL.md`, `README.md` | translation pipeline; its "certified translation" note and no-confirmation order rejected as unsafe | MIT (ECC repository) |
| `https://www.law.cornell.edu/cfr/text/8/103.2` | translation certification requirement | public law |
| `https://pypdf.readthedocs.io/en/stable/user/encryption-decryption.html` | RC4 default, AES-256 and dependency | facts only |

Ran here (pypdf 6.16.2, pypdfium2): black box and crop keep text, rasterising removes it, default encryption is
128-bit RC4, form fill, flatten and render snippets. Not run: pdfplumber, OCR, e-signature composers, XFA.

## Executed 2026-12-29

Fill, flatten, render and encryption snippets in `python:3.13-slim` with pypdf 7.4.2 and 6.16.2, pypdfium2 5.16.1.
Widgets-only removal differs between the two versions (reference updated). Not run: pdfplumber, OCR, e-signature
vendors, XFA.
