# Glass surfaces and honest approximations

Read when a brief asks for glass, frosted panels, "Liquid Glass" or an Apple-like translucent material on the web, or when an aesthetic borrowed from a platform you do not target needs to be labelled and built safely. Taste defaults throughout; the pack floor (item 21: real shadows, no blurred orbs behind text; contrast measured on the result) binds.

## 1. What is real

- Apple documents Liquid Glass for **Apple platforms** (Human Interface Guidelines, Materials; developer documentation on adopting it; SwiftUI materials). It is a platform material delivered by system APIs and components.
- There is **no official web stylesheet** for it. Anything on a website is frost-glass styling that approximates the look. Say so in a code comment and in the hand-off; never name it as the official material.
- A web version is built from: `backdrop-filter`, translucent fills, layered borders, highlight overlays, gradients, subtle motion, and a strong contrast fallback.

## 2. When glass is appropriate

| Fits | Does not fit |
|---|---|
| premium consumer, Apple-adjacent, luxury, media overlays; one floating nav pill over imagery | dashboards, public-sector, plain B2B, long reading surfaces, decoration on every card |

Genre rules in [genres-and-themes.md](genres-and-themes.md) apply: only the atmospheric register has a glass licence, and only for the nav pill. Beyond blur, a believable edge needs: a 1 px inner border at low opacity (about 10% white on dark, 30% on a light-tinted pane), an inner top highlight (an inset 1 px shadow) and a soft outer shadow with real offset.

## 3. Safer skeleton (written for this pack; tune values per background)

```css
/* Web approximation of a glass pill. Not Apple's material. */
.glass {
  position: relative;
  isolation: isolate;
  border-radius: var(--radius-pill);
  border: 1px solid color-mix(in oklch, var(--paper) 30%, transparent);
  background: color-mix(in oklch, var(--paper) 14%, transparent);
  -webkit-backdrop-filter: blur(24px) saturate(1.8);
  backdrop-filter: blur(24px) saturate(1.8);
  box-shadow:
    inset 0 1px 0 color-mix(in oklch, var(--paper) 45%, transparent),
    0 18px 48px oklch(0.2 0.01 var(--hue) / 0.18);
}
.glass::before {            /* specular sheen, never animated */
  content: "";
  position: absolute; inset: 0; z-index: -1;
  border-radius: inherit; pointer-events: none;
  background: linear-gradient(110deg, color-mix(in oklch, var(--paper) 35%, transparent), transparent 40%);
}
@media (prefers-color-scheme: dark) {
  .glass {
    border-color: color-mix(in oklch, var(--paper) 16%, transparent);
    background: color-mix(in oklch, var(--ink) 42%, transparent);
    box-shadow: inset 0 1px 0 color-mix(in oklch, var(--paper) 22%, transparent),
                0 18px 48px oklch(0.12 0.01 var(--hue) / 0.4);
  }
}
@media (prefers-reduced-transparency: reduce) {
  .glass { background: var(--paper); -webkit-backdrop-filter: none; backdrop-filter: none; }
}
```

Notes on the skeleton: the colours are tokens (floor item 1); `--paper`, `--ink`, `--hue` and `--radius-pill` come from the page's token block. `prefers-reduced-transparency` has uneven browser support: test it, and make sure the surface still reads at 4.5:1 for text with **no** blur at all. Check the contrast against the busiest part of the image behind the pane, not the average. In dark mode the pack's rule stands: elevation by lightness, so keep the drop shadow soft ([responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 2).

## 4. Labelling borrowed material in general

| Borrowed from | Label in code and hand-off |
|---|---|
| Apple Liquid Glass | "web approximation, not Apple's material" |
| Material or Fluent look without the package | "inspired by, not the official system" (or install the package: [taste-design-system-map.md](taste-design-system-map.md)) |
| A named brand's style | the brand rules in [modes-and-direction.md](modes-and-direction.md) section 4: values from the owner's own assets, never from memory |

## 5. Checks before shipping a glass surface

- [ ] Used on one surface (a pill, a toolbar), not as the page's material.
- [ ] Solid fallback under reduced transparency and where `backdrop-filter` is unsupported.
- [ ] Text contrast measured over the worst background region, in both colour schemes if both ship.
- [ ] No animation on the blur radius (it repaints every frame); animate `transform` or `opacity` only.
- [ ] Not stacked inside another translucent layer (blur on blur is costly and muddy).
