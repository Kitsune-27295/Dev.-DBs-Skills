# Financial model conventions

Common practice, applied only when the file or the user has no convention of its own.

- Colour: blue text for typed inputs, black for formulas, green for links to another sheet, red for links to
  another file, yellow fill for key assumptions or cells to complete. Add a short legend.
- Units in headers ("Revenue (USD m)"); negatives in parentheses; zeros as a dash; percentages with one decimal.
- Years as labels, not thousands-separated numbers.
- One formula pattern across a row of periods; a single edited cell mid-row is the usual silent error.
- Guard divisions that can be zero, without hiding other errors behind a blanket `IFERROR`.
- Each hard-coded figure has its source (document, page, date) in a comment or adjacent cell.
- Check: balance identities close, totals tie to detail, and changing an input moves the outputs you expect.
- A workbook for others to fill in shows which cells to edit and one realistic example row (only in a file you
  created).
