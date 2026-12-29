# Direction, themes and audits

## Offering themes

When the user wants to choose a look (slides, report, landing page), do not describe themes in prose.

1. Draft 2 or 3 that differ in structure, not only hue: for example light and quiet with one accent, dark and dense, warm serif editorial.
2. Render each on the user's real content (one title, one body block, one table or chart, one button).
3. Wait for an explicit pick, then apply it everywhere. Record it as tokens: colour roles, display face, body face, spacing, radius.

A theme entry needs more than swatches: which colour is page background, surface, text, muted text, accent and text on accent. Without roles, a light accent ends up as body text.

## Fonts

- Check the font is available where the artifact will be opened: a system without it substitutes and reflows. Embed it or name a fallback with similar metrics.
- Check the font's licence allows embedding or web serving before shipping it.
- Line length near 45 to 80 characters; serif or long lines take a little more leading.

## Auditing an existing UI

Collect what is really in use before judging: computed colours, font sizes, spacing, radii, shadows (from the rendered page or a search of styles). Then report per area, each with a file and line or a screenshot:

| Area | Question |
|---|---|
| Colour | how many near-duplicate values, how many outside tokens |
| Type | is heading, body and caption order unambiguous |
| Spacing | one scale, or arbitrary numbers |
| Components | do things that act alike look alike |
| States | focus, loading, empty, error present |
| Dark mode | complete, or light values leaking through |
| Density | does the first view support the main task |
| Motion | does it explain a change (details in `motion`) |

Count and cite; a 0 to 10 score with no evidence is opinion. Separate "inconsistent" (fixable against the system) from "I would choose differently" (the user's call).

## Extracting a system from code

Cluster near values, pick the most used of each cluster, name by role, show the mapping old value to token, and get approval before a mass replacement: visual changes across many files are hard to review after the fact.
