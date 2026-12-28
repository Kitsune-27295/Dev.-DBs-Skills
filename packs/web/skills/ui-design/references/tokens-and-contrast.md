# Tokens, scales and contrast

## Layers

`primitive` (blue-600) -> `semantic` (color-action) -> component. Components read semantic tokens only, so a theme swaps one layer. In Tailwind, v3 extends `theme` in the JS config and v4 declares `@theme` in CSS: read the installed version first and check current docs.

## Colour ramps

- Build steps by lightness so that luminance falls monotonically from 50 to 900. Fixed offsets from a mid colour can produce a "darker" step that is lighter than the brand colour: compute and assert the order.
- Keep success, warning, danger and info separate from brand hues, and never signal by colour alone (add text or an icon).
- Dark theme is not an inversion: use dark grey surfaces, lighten and often desaturate accents, show elevation with lighter surfaces, and recompute every pair.

## Contrast script (standard library)

```python
def lum(h):
    ch = [int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)

print(f"{ratio('#767676', '#ffffff'):.3f}")  # 4.542
```

It takes opaque 6-digit sRGB only: composite any alpha or gradient over the real background first, and check the worst point of a gradient or image.

## Scales

- Spacing: one scale on a 4 or 8px base (4, 8, 12, 16, 24, 32, 48, 64).
- Type: a ratio such as 1.2 or 1.25 from a 16px body (16, 20, 25, 31, 39); add one or two smaller sizes by hand, not below about 12px.
- Radius: nested corners look concentric when outer = inner + padding.

## Fluid type

Keep a `rem` term in the middle value so user zoom and font settings still apply; a pure `vw` size can defeat WCAG 1.4.4 (resize text).

```python
def clamp_css(min_px, max_px, vmin=360, vmax=1280, root=16):
    slope = (max_px - min_px) / (vmax - vmin)
    base = min_px - slope * vmin
    return (f"clamp({min_px / root:g}rem, {base / root:.4f}rem + "
            f"{slope * 100:.4f}vw, {max_px / root:g}rem)")

print(clamp_css(32, 64))  # clamp(2rem, 1.2174rem + 3.4783vw, 4rem)
```

Test headings at 200% zoom and 320px width. Prefer container queries when the component, not the window, decides the size.

## Handoff

A variant contract lists sizes, intents and states with the token each uses. Export one token file that both design tool and code read, instead of retyping values.
