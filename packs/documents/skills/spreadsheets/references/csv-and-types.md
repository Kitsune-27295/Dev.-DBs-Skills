# CSV, TSV and type traps

## Reading

- Detect encoding and delimiter from the bytes; do not assume comma and UTF-8. Locales that use a decimal comma
  (for example pt-BR) usually export with `;`.
- Read identifier columns as text: leading zeros, long numbers and codes like `1E5` are destroyed by type
  inference (`dtype=str` in pandas, then convert chosen columns).
- Confirm day-month order for dates from the data or the user; never guess silently.
- Parse with a CSV library; quoted fields may contain delimiters and newlines.
- Keep "empty", "0" and "not applicable" distinct.

## Writing for Excel

```python
import csv

RISKY = ("=", "+", "-", "@", "\t", "\r", "\n", "\uff1d", "\uff0b", "\uff0d", "\uff20")  # last four: full-width

def safe(cell):
    # Only text is neutralised, so negative numbers stay numbers.
    return "'" + cell if isinstance(cell, str) and cell.startswith(RISKY) else cell

def write_for_excel(path, rows, delimiter=","):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=delimiter, quoting=csv.QUOTE_ALL)
        w.writerows([safe(c) for c in row] for row in rows)
```

- The byte-order mark (`utf-8-sig`) lets Excel recognise UTF-8; other consumers may not want it.
- Apply the injection guard to data from users or outside systems. OWASP notes that no sanitisation is
  universal and protection can be lost when the file is saved again; say so. It alters the data, so skip it for
  machine-to-machine feeds and document which was chosen.
- Quoting does not stop Excel dropping leading zeros when a CSV is double-clicked: deliver .xlsx with text
  cells, or tell the user to import with the column set to text.

## Cleaning

Find the real header row, drop repeated headers and footer totals only after showing them, trim whitespace,
normalise one column at a time, and log every rule with the number of rows it touched. Never overwrite the source.
