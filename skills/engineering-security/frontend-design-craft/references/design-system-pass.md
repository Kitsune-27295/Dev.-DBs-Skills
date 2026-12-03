# Design-system pass (optional, read-only)

Read when the owner asks whether a UI is consistent, wants its design tokens recovered, or asks for a visual-quality score. It uses the same rules as the rest of this skill: observe, label how each fact was found, report and stop. Extracted files are written to disk only when the owner asks; by default they sit in the report as an appendix.

## 1. Extract tokens (with rationale)

1. Collect the values actually in use from the stylesheets and computed styles of the named screens: colors, font families and sizes, line heights, spacing steps, radii, shadows, breakpoints, durations.
2. Cluster near-duplicates (for example five grays within a few lightness points) and propose the smallest set that covers real use. Count usage per value; rare values are outliers to report, not tokens.
3. Propose a token file (name, value, role) and the matching CSS custom properties. Give a one-line rationale per group: why this scale, which values were merged, what stayed an exception.
4. Mark each token as **observed** (exists in code), **proposed** (merged or renamed by you) or **unknown** (role unclear). Name roles by purpose (`text-muted`), not by value (`gray-600`).

## 2. Score on ten dimensions

Score each 0-5 with one line of evidence (selector, screenshot, measured value). Do not average away a zero: report the lowest dimensions first.

1. Color system and contrast (hand off numbers to the WCAG criteria map)
2. Typography scale and hierarchy
3. Spacing rhythm
4. Radius, border and elevation consistency
5. Component consistency (same job, same look)
6. State coverage (hover, focus, disabled, error, empty, loading)
7. Layout and responsiveness (use the worst-case data mode for stress)
8. Iconography and imagery
9. Motion and feedback
10. Copy and labeling (clear, consistent, no placeholder text)

## 3. Flag generic "AI-slop" patterns

Flag as a signal to review, not as a verdict. Typical tells: a default purple-to-blue gradient hero, identical rounded cards with an icon in a tinted circle, three-column feature grids with filler copy, glow or glass effects everywhere, everything centered with no hierarchy, gradient text, decorative blobs, lorem or generic marketing phrases, inconsistent radii and shadows on one page, and accent colors left at a default rather than chosen for the brand. Each flag needs the place it was seen and the consequence for the user (low information, low trust, low contrast).

## Report

Tokens appendix; table of ten scores with evidence; list of flags; decisions for the owner (adopt tokens, which outliers to fix). No restyling unless asked.
