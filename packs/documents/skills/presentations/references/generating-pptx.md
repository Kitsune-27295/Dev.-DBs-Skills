# Generating a .pptx

Library behaviours below come from the source skills and were not run here (neither library is installed); check
current docs for the installed version.

## PptxGenJS

- Set `pres.layout` first; the default canvas is 10 by 5.625 inches and off-slide coordinates are written as is.
- Hex colours without `#` and without alpha digits; use the transparency or opacity option instead.
- Do not share one options object between calls (values are converted in place); shadow offsets are not negative.
- Spacing between characters is `charSpacing`; lists use `bullet: true` with `breakLine`, not typed bullets.
- Text outside a placeholder needs `isTextBox: true`; `margin: 0` when aligning with shapes.
- Speaker notes use `addNotes`. A combo chart on a secondary axis needs both `valAxes` and `catAxes` with two
  entries. On stacked bars, data labels go `ctr`, `inEnd` or `inBase`, never `outEnd`.
- `defineSlideMaster` creates a layout. A misspelt layout or placeholder name fails silently.
- The library writes a stock colour theme: scheme colours resolve to it unless the theme part is rewritten.

## Decks people will keep editing

Define theme colours and fonts once, one layout per frame type with named placeholders, footer and slide number on
the layout, sections for long decks. Check that a theme change actually restyles a slide: hard-coded colours
and fonts will not follow.

## Fonts

The recipient's application renders the font names you write. Prefer fonts shipped with their office suite; a
renderer on a server may substitute a different width, so preview fit is only approximate.
