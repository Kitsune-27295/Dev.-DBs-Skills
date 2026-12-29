# Generating with the docx npm package

These come from the vendored source skill and were not run here (the package is not installed); check current docs
for the installed version before relying on a name.

- Units are DXA (twentieths of a point): 1440 per inch. US Letter is 12240 by 15840.
- Landscape: pass the portrait width and height with the landscape orientation; the library swaps them.
- Tables need `columnWidths` on the table and `width` on every cell, both in DXA, summing to the table width.
  Percentage widths break in some viewers.
- Cell shading uses the "clear" shading type; "solid" renders black.
- Lists come from a `numbering` configuration; never type the bullet character.
- Images need an explicit `type`; page breaks sit inside a paragraph; do not put newlines in text runs, create
  paragraphs.
- A table of contents picks up built-in heading levels; a custom heading style needs an outline level. Give each
  heading style its font, spacing and keep-with-next, since the built-ins set none.
- A horizontal rule is a paragraph border, not a one-cell table. Right-aligned text on the same line uses a tab
  stop with a leader, not padding spaces.

## python-docx

- Column widths are honoured by Word only when set on each cell, not just the column.
- The default template contains a limited set of styles; asking for a missing one raises a `KeyError`.
- A page-number or table-of-contents field must be written as field XML; the cached result stays empty until
  the fields are updated in Word.
