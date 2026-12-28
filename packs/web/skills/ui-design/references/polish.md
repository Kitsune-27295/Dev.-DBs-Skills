# Polish details

Apply where they fit the project; report only what changed.

## Alignment and shape

- Optical beats geometric centring: play triangles, arrows and asymmetric icons need a small offset, best fixed in the SVG.
- Nested radius: outer = inner + padding. With large padding treat them as separate surfaces.
- Borders separate and mark focus; layered translucent shadows give depth to floating things. Not every block needs either.
- Images that melt into the page: a neutral translucent inset outline, not a brand colour.

```css
img { outline: 1px solid rgb(0 0 0 / 0.1); outline-offset: -1px; }
```

## Text

- `text-wrap: balance` on headings, `text-wrap: pretty` on short paragraphs; not on long prose or code. Browser support varies; it degrades harmlessly.
- `font-variant-numeric: tabular-nums` on timers, counters, prices and table columns, so digits do not shift.
- macOS font smoothing (`-webkit-font-smoothing: antialiased`) is a taste choice that thins text; apply once at root if the project wants it.

## Interaction

- List transition properties; `transition: all` animates layout and colour changes nobody intended.
- `will-change` only to cure an observed first-frame stutter on `transform`, `opacity` or `filter`; never `all`.
- A press response (slight scale) and visible hover and focus make controls feel alive; hover-only affordances are invisible on touch.
- Expand a small icon's hit area with a pseudo-element instead of enlarging the icon.

## Loading

- Reserve space for images, ads and late content (`width` and `height`, or `aspect-ratio`) so nothing jumps.
- A skeleton matches the final shape; for very short waits show nothing rather than flash it.
- Keep a button's width stable while it shows a spinner, keep its accessible name, and block double submit.

Timing and easing of animated changes belong to `motion`.
