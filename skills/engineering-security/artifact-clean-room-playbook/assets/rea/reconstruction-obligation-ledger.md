# Reconstruction obligation ledger

One row per claim the rebuild must satisfy. Delete the EXAMPLE rows, keep the header line. Check with `python -I scripts/rea_obligation_ledger_lint.py LEDGER.md`. Method and engine tools: `references/rea/reconstruction-ledger-and-verification.md`.

- Spec version: (id or hash of the behaviour spec)
- Original build measured: (name, SHA-256)
- Authority for expected values: (shipped-artifact reading, controlled replay of the original, documented interface)
- Case corpus: (path, count, how generated)

Columns: **Basis** is `observed:<id>`, `documented:<ref>` or `static:<id>` (a graph or string candidate). **Owner** is exactly one module or function. **Type** is the parser or data type needed, or `n/a`. **Cases** is `passing/required`, or `n/a`. **Verifier** names the check and cites the obligation id. **Status** is open, closed, failed, unknown or excluded. **Needed** says what would close an open, failed or unknown row, or why an excluded row is out of scope. A static candidate never closes itself; an empty ledger is unknown.

| ID | Claim | Basis | Owner | Type | Cases | Verifier | Status | Needed |
|---|---|---|---|---|---|---|---|---|
| EX-1 | Pan value follows horizontal position | observed:F4 | audio.pan | n/a | 120/120 | diff_check EX-1 against original replay | closed | - |
| EX-2 | Save header is parsed with the declared field widths | documented:format-notes | io.header | HeaderV2 | 8/8 | header_cases EX-2 | closed | - |
| EX-3 | Retry delay doubles after each failure | static:G7 | net.retry | n/a | 0/6 | - | open | measure one failing run in a disposable VM and record delays |
| EX-4 | Crash reporter upload | observed:F9 | - | - | - | - | excluded | out of scope: not user visible and not reproduced by design |

## Closure summary

- Obligations: (total), closed (n), open (n), failed (n), unknown (n), excluded (n, reasons above)
- Dimensions not covered by any obligation: (list)
- Residual unknowns linked: (ids from the evidence bundle index)
- Complete? Only when every row is closed or excluded with a reason, at least one is closed, and the lint reports no error.
