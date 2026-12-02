# Redesign levers, SEO and what never changes silently

Read when modernising an existing marketing site or portfolio and you need an order of operations (what to change first, when to stop) or a list of things a redesign must not touch without approval. The redesign procedure, depth table, hand-off block and "what a redesign keeps" are in [redesign-and-audit-verbs.md](redesign-and-audit-verbs.md); this file adds the lever order, the evolve-or-rebuild decision, the dial reading of an existing site and the SEO and analytics cautions that file does not spell out. Taste defaults; percentages quoted by the source are not measurements and are not reproduced.

## 1. Detect the mode first

| Mode | Meaning | Method |
|---|---|---|
| Greenfield | no site, or a full overhaul is approved | normal build; dials from [taste-dials-and-presets.md](taste-dials-and-presets.md) |
| Redesign, preserve | modernise without breaking the brand | audit first, extract brand tokens, evolve in steps |
| Redesign, overhaul | new visual language on existing content | new visuals, content and information architecture preserved |

Misreading the mode is the biggest source of bad redesign output. If unclear, ask once: preserve the brand, or start visually from scratch?

## 2. Audit record before touching anything

Brand tokens (colours, type stack, logo treatment, radii); information architecture (page tree, primary nav, key conversion paths); content blocks (what exists, what works, what is filler); patterns to keep (signature interactions, recognisable hero, copy voice); patterns to retire (generated-page tells, broken layouts, dead links, generic stock images, performance traps); **the dial reading of the current site** (its present variance, motion and density are the starting point, not the baseline 8 / 6 / 4); and the **SEO baseline** (ranking pages, titles and meta descriptions, structured data, social cards). The pack's "before" record (floor failures, screenshots, link and form inventory) goes alongside; do not replace it.

## 3. Preservation rules

- Keep the information architecture unless asked: page slugs, anchor ids and primary nav labels stay stable (search ranking and muscle memory).
- Extract brand colours **before** applying palette taste rules: a brand that is already purple stays purple.
- Keep the copy voice unless a rewrite was requested; visual modernisation is not a content rewrite.
- Keep existing accessibility wins: focus states, alt text, keyboard paths, contrast.
- Keep analytics hooks: do not rename buttons, form fields or section ids that tracking reads.

## 4. Levers in priority order (stop when the brief is met)

1. Typography refresh: the largest visual lift per unit of risk.
2. Spacing and rhythm: section padding and vertical rhythm.
3. Colour recalibration: reduce saturation, unify neutrals, keep the brand accent.
4. Motion layer: micro-interactions in the existing components, within the dial band.
5. Hero and key-section recomposition: restructure the top of the funnel with a fitting pattern ([taste-pattern-vocabulary.md](taste-pattern-vocabulary.md)).
6. Full block replacement: only when the existing block cannot be saved.

## 5. Evolve or rebuild

| Situation | Choice |
|---|---|
| structure, content and search standing are sound | targeted evolution (levers 1 to 4): most of the visual gain for far less risk |
| visual debt is structural (broken information architecture, no design system, broken mobile) | full redesign with strict content preservation |
| the brand itself is changing | greenfield |

This matches the pack's depth table (polish, restyle, full); map levers 1-4 to restyle or polish and 5-6 to full.

## 6. What never changes silently (needs explicit approval)

URL structure and route slugs; primary navigation labels; form field names or their order (analytics and browser autofill break); the logo or wordmark; existing legal, consent and cookie copy. Add to the pack's wiring list ([redesign-and-audit-verbs.md](redesign-and-audit-verbs.md) section 1): redirects for any URL that must change, and a re-check of titles, descriptions, structured data and social cards after the build, because search migration is the usual redesign casualty. Verification of those items needs the live site or a crawl; if none ran, say so in the hand-off.
