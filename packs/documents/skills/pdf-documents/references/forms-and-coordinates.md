# Forms and coordinates

## Real form fields

List first: `PdfReader(path).get_fields()`. Checkbox and radio values are PDF names taken from the field's own
states (often `/Yes` or `/On`, never assume), and choice fields accept only their export values.

```python
from pypdf import PdfReader, PdfWriter

def fill(src, dst, values, flatten=False):
    reader = PdfReader(src)
    fields = reader.get_fields() or {}
    unknown = set(values) - set(fields)
    if unknown:
        raise SystemExit(f"no such field: {sorted(unknown)}; available: {sorted(fields)}")
    writer = PdfWriter(clone_from=reader)
    for page in writer.pages:
        if "/Annots" in page:
            writer.update_page_form_field_values(page, values, auto_regenerate=False, flatten=flatten)
    writer.write(dst)
```

Ran with pypdf 6.16.2 and 7.4.2 on a text field and a checkbox; check current docs.

- In both versions `flatten=True` draws the value into the page but leaves the widget and field in place, still
  editable. To finish flattening, also `writer.remove_annotations(subtypes="/Widget")` and delete
  `writer.root_object["/AcroForm"]`; removing only the widgets left a broken form tree
  (`get_fields` raised in 6.16.2; 7.4.2 warns and returns nothing).
- Without flattening, some viewers need `writer.set_need_appearances_writer(True)` to show values.
- To render a filled, unflattened form with pypdfium2, call `doc.init_forms()` first:

```python
import pypdfium2 as pdfium

doc = pdfium.PdfDocument("filled.pdf")
doc.init_forms()
for i in range(len(doc)):
    doc[i].render(scale=150 / 72).to_pil().save(f"page-{i + 1:03}.png")
```

- XFA forms (common in some government files) are not ordinary AcroForm; say so if fields come back empty or the
  page only says to use another reader.

## Flat pages: placing text

- PDF space starts at the bottom left, in points (72 per inch). pdfplumber and image pixels start at the top left:
  `pdf_y = page_height - top`.
- Convert pixels with `x_pdf = x_px * page_width_pt / image_width_px` (same for y, then flip).
- A page may have a non-zero box origin or a `/Rotate` value; add the offset, and rotate coordinates or
  normalise rotation first (`page.transfer_rotation_to_content()`).
- Get positions from the text and line geometry when a text layer exists; estimate from a rendered image only for
  scans, zooming into each field to confirm.
- Check boxes against overlaps and height against font size before writing, then render and look.
- A free-text annotation stays editable and may not print; stamp into page content when it must be fixed.
- Never fill a value the user did not give; leave it blank and list it. Do not tick declarations or consent boxes
  on their behalf.
