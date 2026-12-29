# openpyxl and recalculation

Checked with openpyxl 3.1.5 and LibreOffice 26.8: cached values, `rich_text`, merged ranges, quoted sheet names and
the `_xlfn.` prefix. The rest comes from the source skill and was not run; check current docs.

## Reading

- One load gives formulas, a second with `data_only=True` gives the last cached values. A file written by a
  library has no cache, so those read as `None`.
- `rich_text=True` is needed to keep partly formatted cell text.

## Writing

- Merged range: write the top-left cell only.
- Quote sheet names with spaces: `='Input Data'!B5`.
- Newer functions are stored with an `_xlfn.` prefix (`_xlfn.TEXTJOIN`, `_xlfn.IFS`, `_xlfn.MAXIFS`); written
  bare they show `#NAME?`.
- Dynamic-array functions (`FILTER`, `UNIQUE`, `SORT`, `SEQUENCE`, `XLOOKUP`) written by a library lack spill
  metadata and may not evaluate elsewhere. Prefer `INDEX`/`MATCH` and `SUMIFS`, or compute in code.
- A save can drop shapes, text boxes and slicers; look in `xl/drawings/` and `xl/slicers/` first.
- New charts: check axis visibility and that title and legend do not overlap the plot when opened in Excel.

## Recalculate

LibreOffice can recalculate: convert a copy and read that copy's values. It supports fewer functions than Excel
and cannot follow links to other workbooks, so an error there may be the tool's, not the file's. Whether it
recalculates on load depends on its settings: confirm the values changed. Do not write the converted file back
over the original.

## Scan for errors and missing results (standard library)

```python
import re, zipfile
from xml.etree import ElementTree as ET  # use defusedxml for untrusted files
M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

def audit(path):
    errors, uncached, total = [], [], 0
    with zipfile.ZipFile(path) as z:
        sheets = sorted(n for n in z.namelist() if re.fullmatch(r"xl/worksheets/[^/]+\.xml", n))
        for part in sheets:
            for c in ET.fromstring(z.read(part)).iter(M + "c"):
                where = f"{part}!{c.get('r')}"
                value = c.findtext(M + "v")
                if c.get("t") == "e":
                    errors.append((where, value))
                if c.find(M + "f") is not None:
                    total += 1
                    # openpyxl leaves an empty <v>; t="str" marks a real empty-string result
                    if value is None or (value == "" and c.get("t") != "str"):
                        uncached.append(where)
    return {"formulas": total, "errors": errors, "uncached": uncached}
```

Part names are not tab names; map them through the workbook relationships when reporting to the user. A formula
whose result is an empty string may be listed as uncached by some writers: open the cell before calling it broken.
