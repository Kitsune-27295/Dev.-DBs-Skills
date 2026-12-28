# Render a chart as an image

Render only on request, or when a chart is too large to read as text. Use the renderer below unless the user asks for another.

## Renderer

- The renderer is the npm package `pele`, pinned at 1.9.0. Installing it is a download: ask first, then install it once outside the repository.
- Render each shown `.mmd` to an SVG of the same base name beside it, and give the user the SVG.
- Raise the limits for large diagrams: `{ limit: 1_000_000, outputLimit: 8_000_000, maxEdges: 10_000 }`; the defaults are too small for 500 states.
- If rendering fails, show the user the diagram source and the error.

## Colors

- The renderer ignores Mermaid `theme` and `themeVariables`; style it through its own `--pele-*` CSS variables on `.pele`.
- State charts carry classes for group colors, `breaks`, `mayBreak`, `bugPath` and `repeats`; only `breaks` and `mayBreak` have `classDef` lines in the source.
- Proof charts use `target`, `goalRoot`, `subRoot`, `termRoot`, `closed`, `sorry`, `error`, `open`, `axiom`, `native`, `restsOn`, `doubtPath`, `folded`, `stub`, `note`.
- [../assets/pele-theme.css](../assets/pele-theme.css) covers every class in light and dark (`prefers-color-scheme`).
- Mark rules use `!important` to beat inline `classDef` styles and come after group colors.
- Put the `<style>` block first inside the root `<svg>` element so the SVG stays valid XML.
