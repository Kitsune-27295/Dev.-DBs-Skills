# Sources

Synthesised and rewritten; no paragraph or script copied. Read 2026-12-28. All under
`archive/skills/01-dev/documentation/xlsx/` unless a URL.

| Source | Contributed | Licence |
|---|---|---|
| `SKILL.md` | formula and recalculation rules, openpyxl pitfalls, model conventions | Apache-2.0 |
| `LICENSE.txt`, `UPSTREAM.md` | licence and omissions | Apache-2.0 |
| `scripts/recalc.py` | recalculate on a copy, functions LibreOffice lacks, uncached and error scan, 31-character sheet names | Apache-2.0 |
| `scripts/office/helpers/__init__.py`, `soffice.py` | safe extraction, headless profile, outside links as a rendering risk | Apache-2.0 |
| `scripts/office/validate.py` | it performs no schema validation for workbooks | Apache-2.0 |
| `scripts/office/helpers/pptx_chart.py`, `pptx_slide.py`, `pptx_theme.py`, `validators/__init__.py`, `base.py`, `docx.py`, `pptx.py`, `redlining.py` | nothing specific to workbooks | Apache-2.0 |
| `https://support.microsoft.com/en-us/office/excel-specifications-and-limits-1672b34d-7043-467e-8e27-269d656771c3` | row, column and precision limits | facts only |
| `https://community.owasp.org/attacks/CSV_Injection` | injection characters and the limits of mitigation | facts only |

Ran here: the audit function on a synthetic package and the CSV writer. Not run: openpyxl, pandas, LibreOffice,
Excel. Workbooks have no source on pivot tables, so none is claimed beyond preservation.

## Executed 2026-12-29

CSV writer and audit in `python:3.13-slim` (openpyxl 3.1.5); recalculation with LibreOffice 26.8.3 in
`debian:trixie-slim`. Fixed: the audit reported no uncached formulas for openpyxl files (empty `<v>`). Not run: Excel.
