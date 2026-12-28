# Reading and editing the XML

## What python-docx does not give you (checked with 1.2.0; check current docs)

- `paragraph.text` and `paragraph.runs` skip text inside `w:ins`: a tracked insertion is invisible to them.
- `document.paragraphs` holds body paragraphs only, not table cells, headers, footers, footnotes or text boxes.
- Walk the XML when completeness matters:

```python
from docx import Document
from docx.oxml.ns import qn

def all_text(path, accepted=True):
    doc = Document(path)
    tags = [qn("w:t")] if accepted else [qn("w:t"), qn("w:delText")]
    for p in doc.element.body.iter(qn("w:p")):          # includes table cells and text boxes
        parts = []
        for n in p.iter(*tags):
            if not accepted and any(a.tag == qn("w:ins") for a in n.iterancestors()):
                continue
            parts.append(n.text or "")
        yield "".join(parts)
```

`accepted=True` is the document as if all revisions were accepted; `False` is the original. Headers, footers,
footnotes and comments are separate parts: read them too. Tabs, line breaks and field codes are other elements
and are not in this output; moved text uses `w:moveFrom` and `w:moveTo`, which this sketch does not separate.

## Unpack, edit, repack

1. Extract with a path check (reject absolute names, `..`, symlinks). Edit `word/document.xml`, not a re-export.
2. Parse with `lxml` or `defusedxml`. Round-tripping through `xml.etree.ElementTree` rewrites namespace
   prefixes and can break `mc:Ignorable`.
3. Do not pretty-print: added whitespace becomes content in some parts.
4. Text with leading or trailing spaces needs `xml:space="preserve"`.
5. Repack from inside the folder into a new ZIP (not by appending to the old one, or deleted parts survive),
   without directory entries. Keep `[Content_Types].xml`.
6. A new part needs both a relationship and a content-type entry; a removed one must lose both.

## Fragmented runs

Word splits text by revision ids and spell-check marks. To find a phrase, join the runs of a paragraph, locate
the offsets, then split only the runs at the boundaries. Merge adjacent runs only when their `w:rPr` is identical,
and never across `w:ins`, `w:del`, hyperlink or field boundaries.
