# Editing a .pptx or .potx package

## Slide order is not file order

`slide3.xml` can be the first slide shown. Order lives in `p:sldIdLst` of `ppt/presentation.xml`, resolved
through `ppt/_rels/presentation.xml.rels` (tested on a minimal synthetic package):

```python
import posixpath, zipfile
from xml.etree import ElementTree as ET  # reading only; use defusedxml for untrusted files
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

def slide_parts(path):
    with zipfile.ZipFile(path) as z:
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))}
        pres = ET.fromstring(z.read("ppt/presentation.xml"))
    for s in pres.iter(P + "sldId"):
        t = rels[s.get(R + "id")]
        yield t.lstrip("/") if t.startswith("/") else posixpath.normpath("ppt/" + t)
```

## Structural work first

Add, duplicate, delete and reorder before editing text.

- A new slide needs the XML part, its relationships, a content-type override, a relationship from the
  presentation and a `p:sldId` with an unused id of 256 or more.
- A duplicate must not share the source's notes slide or tags part. Charts, SmartArt and embedded objects stay
  shared unless copied, so editing one changes both.
- After deleting, remove orphaned parts, relationships and overrides.

## Text and lists

- One `a:p` per item; copy the sibling's `a:pPr`. Let bullets come from the layout.
- Spaces at the ends of `a:t` need `xml:space="preserve"`.
- Write XML with a namespace-preserving parser (`lxml`, `defusedxml.minidom`); ElementTree renames prefixes.
- With python-pptx, assigning `text_frame.text` drops run formatting (set `run.text`), and it has no
  duplicate-slide call. Check current docs.

## Repair triggers seen by the source validators

Stacked bar labels positioned outside the end; a chart group referring to axis ids never declared; two series with
the same order; non-numeric axis bounds; unknown line-dash names; colours that are not six hex digits;
animation timing that targets a removed shape. None were reproduced here; open the result in PowerPoint when it
matters, and say if you could not.
