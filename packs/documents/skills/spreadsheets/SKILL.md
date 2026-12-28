---
name: spreadsheets
description: "Use when a spreadsheet or tabular file is the input or output: opening, fixing, building or cleaning .xlsx, .xlsm, .csv or .tsv, adding formulas, formatting or charts, a financial model, or converting data for Excel. Covers formula writing and recalculation, preserving workbooks, type and encoding traps, CSV injection, model conventions, verification. Not for database loading, analysis that ends in a report (`deliverables`), or Word and slide files (`word-documents`, `presentations`)."
---

# Spreadsheets

One idea: a workbook is a live model, so keep its formulas, types and features intact, and prove the numbers, not just that the file opens.

> **Kind:** procedure, model-invoked. **Role:** model editor; the user's layout and formulas outrank house style.

## 1. Inspect

List sheets, headers, data extent, formulas, merged cells, named ranges, validations, and whether there are macros, charts, pivot tables, shapes or slicers. Find the cells meant for input (colour or fill) and the existing number and date formats. Keep the original.

Done when: you can say what the workbook holds that a rewrite could lose.

## 2. Pick the tool

| Need | Tool |
|---|---|
| Formulas, formatting, charts in .xlsx | openpyxl |
| Bulk data in or out, analysis | pandas (writes values, not your formulas or styling) |
| Plain interchange | CSV: read [references/csv-and-types.md](references/csv-and-types.md) before reading or writing one |
| Complex existing file (pivots, shapes, slicers) | edit the sheet XML, or tell the user what a library save would drop |

Read [references/openpyxl-and-recalculation.md](references/openpyxl-and-recalculation.md) before writing or saving a workbook. Use only installed libraries, or ask before installing.

Done when: the tool is chosen with what it cannot preserve listed.

## 3. Build

- Write formulas, not the computed totals, so the sheet recalculates; put each assumption in its own labelled cell and reference it.
- Follow requested tab names, headers and formulas exactly.
- When editing, write only where asked and leave other formulas untouched.
- Give each new cell a number format; percentages are fractions (0.15, not 15).
- For a financial model, read [references/model-conventions.md](references/model-conventions.md) when building or reviewing one.

Done when: every hard-coded number is an input cell with a stated source or "from the user".

## 4. Recalculate and check

Libraries store formulas without results. Recalculate in Excel or LibreOffice (on a copy), then read values back and scan for error values and formulas without results. No recalculating tool: say formulas are unevaluated.

An error-free file can still be wrong: check two or three results by independent calculation, the first and last row of each range, totals against the source data, and row counts before and after any cleaning. Report rows dropped or changed, with the rule used.

Done when: no error cells remain (or each is explained) and the spot checks match.

## Gotchas

- Loading with `data_only=True` and saving replaces every formula with a value, permanently.
- Saving a macro workbook without `keep_vba=True` drops the macros. Never run macros from a file you did not write.
- Excel keeps 15 significant digits: long ids and card-like numbers must be text.
- Sheet limits are 1,048,576 rows by 16,384 columns; exceeding them truncates or fails, so check before export.
- Cell text starting with `=`, `+`, `-` or `@` can execute as a formula when a CSV is opened.
- A financial or tax figure you computed is not professional advice; say what a person should verify.

## Quick Decision Checklist

- [ ] Original kept; features at risk named
- [ ] Formulas live, inputs labelled and sourced
- [ ] Ids, dates and decimals keep their type
- [ ] Recalculated and scanned, or reported unevaluated
- [ ] Independent spot checks and row counts done

## Evidence

Read when auditing where a rule came from: [references/sources.md](references/sources.md).
