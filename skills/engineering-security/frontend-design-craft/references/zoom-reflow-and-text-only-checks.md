# Zoom, Reflow and Text-Only Checks

Sources: https://www.w3.org/WAI/WCAG22/Understanding/reflow.html, https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html, https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html, https://playwright.dev/docs/emulation · Last verified 2026-11-27

Three WCAG 2.2 success criteria define the environment passes of this skill. This skill runs them against worst-case data to find breaks; conformance judgments and the wider audit are the A11y mode of this skill (see `a11y-audit-procedure.md`).

## What the criteria say

The thresholds (320 CSS px wide, 256 CSS px tall, 200% resize, the four text-spacing values, the exceptions and failure F69) have one owner: [wcag-2-2-criteria-map.md](wcag-2-2-criteria-map.md), rows 1.4.4, 1.4.10 and 1.4.12. Read them there and use the numbers literally in the report; this file only says how to run the passes against worst-case data.

## Passes to run, in order

1. **Baseline** at the widest layout the product supports. Take the screenshot first, so every later break has a reference.
2. **320 CSS px wide** (for example 320 by 640). Check no horizontal page scroll and that every control of the worst-case rows is reachable.
3. **200% zoom** (browser zoom). Playwright runs a fixed device pixel ratio per context, so emulate zoom by halving the viewport (a 1280 px viewport at 200% behaves like 640 px) and, for 400%, a 320 px viewport (own approximation of Note 1; a real browser zoom check by hand is better when the owner can do it).
4. **Text-only zoom** (own approximation): raise the root font size to 200% and leave the viewport alone, which mimics text-only resizing where the browser offers it. Layouts with pixel-fixed boxes break here first.
5. **Text spacing override**: inject the four properties at the criterion's values (recipe below) and compare with the baseline for clipped, overlapping or vanished text.
6. **Right-to-left and dark mode** (see the catalog and the recipes file).
7. **Keyboard**: with the worst-case rows loaded, tab through the screen. Every action on a long row must be reachable; focus must stay visible and not be hidden under a sticky bar; truncated text must show its full value on focus or activation. Deeper keyboard and focus-order testing is in `keyboard-focus-and-semantics-checks.md`.

## Text spacing recipe (own, using the values in the criteria map)

```ts
await page.addStyleTag({
  content: `
    * { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important; }
    p { margin-bottom: 2em !important; }
  `,
});
```

`!important` is deliberate: the criterion is about user overrides beating authored styles. Remove the style tag between passes, or use a fresh page.

## Text-only zoom recipe (own)

```ts
await page.addStyleTag({ content: 'html { font-size: 200% !important; }' });
```

This only changes layouts whose sizes derive from the root font size (`rem`, `em`). If nothing changes, the screen uses pixel sizes for text, which is itself a **Fragile** finding: the browser's text-size setting will not reach it.

## Reading the results

| Symptom | Finding |
|---|---|
| Horizontal page scroll at 320 px in ordinary content | **Broken** (reflow), unless the content is a data table or other excepted two-dimensional content |
| A cell inside a wide table needs sideways scrolling to read its text | **Broken** (reflow still applies to cell content) |
| Text clipped or overlapping under spacing overrides | **Broken** if content is lost, **Ugly** if still readable |
| Truncated label with no way to read it | **Broken** under resize text unless full content is available on focus or activation |
| Looks fine at 200% page zoom but not with text-only zoom | **Fragile**: text size is pinned in pixels |
| Control unreachable by keyboard in a long row | **Broken**; switch to A11y mode for the full keyboard review |

## How an agent should apply this

- Run the baseline first and keep its screenshot; label every later screenshot with viewport, zoom mode and data case.
- Use the numbers from the criteria map literally in the report so the owner can reproduce them.
- State clearly that Playwright emulations of zoom are approximations; recommend one manual browser-zoom pass for anything reported **Broken**.
- Do not claim WCAG conformance from this check; report breaks and refer conformance to A11y mode.
- Treat the two-dimensional-layout exceptions as decisions for the owner when unsure, not as automatic passes.
