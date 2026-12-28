# Converting local files to Markdown

Contents: what each format loses, snippets, archives.

## What gets lost

| Format | Silent losses | Check |
|---|---|---|
| PDF | scanned pages have no text layer; columns and tables interleave; headers repeat | list empty pages; render a doubtful page and read it; OCR only with a tool already present |
| DOCX | tables skipped by paragraph-only loops; headers, footers, footnotes, comments, text boxes, tracked changes | iterate body content in order; open the XML parts for the rest |
| XLSX | formulas or cached values, never both in one load; hidden sheets and rows; merged cells; dates as numbers | list all sheets; load twice if both matter |
| PPTX | speaker notes, text inside grouped shapes, charts, images | walk groups recursively; export notes |
| HTML | navigation noise; content rendered by script is absent | convert the saved document you were given; say it was not rendered |

Library behavior depends on version (check current docs).

## Snippets

```python
from docx import Document
from docx.table import Table
from pypdf import PdfReader

def docx_blocks(path):          # body order, paragraphs and tables; not headers or footnotes
    for block in Document(path).iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                yield "| " + " | ".join(c.text for c in row.cells) + " |"
        else:
            yield block.text

def pages_without_text(path):   # candidates for OCR
    return [i + 1 for i, p in enumerate(PdfReader(path).pages)
            if not (p.extract_text() or "").strip()]
```

`iter_inner_content` needs a recent python-docx (1.x). A cell containing `|` or a newline breaks the table row: escape it.

For spreadsheets with `openpyxl`, `load_workbook(p)` returns formulas and `load_workbook(p, data_only=True)` returns the last values saved by an application, which are empty for files never recalculated.

## Archives and hostile files

- Before extracting a zip: reject absolute paths, `..` segments, links, and an uncompressed size or entry count far beyond what was expected.
- Extract into a new empty folder. Run no script from it.
- Refuse symlinked inputs that point outside the folder the user named.
- A converter that needs installing or a network upload needs the user's authorization; uploading a private file to a web converter publishes it.
