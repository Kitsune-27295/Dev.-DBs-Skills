# UI anti-pattern catalogue: 62 rules with thresholds and tiers

Read when you run, write or interpret a design detector or a manual slop review: which pattern each rule flags, the measurable threshold, how severe it is, and which rules deserve a fix at edit time. This is the numeric companion to the 24-item floor in [floor-and-gates.md](floor-and-gates.md) (which owns what to avoid and why) and to the render checks in [sweep-and-evidence.md](sweep-and-evidence.md). Access conformance is not here: contrast and target-size claims go to `frontend-design-craft`. Thresholds are the calibrated defaults of one detector (see [detector-calibration-and-triage.md](detector-calibration-and-triage.md) for how they were set); treat them as taste defaults that a pinned brief or a declared material can override on the record.

## How to read the table

Tags: **S** slop (a generated-UI tell) or **Q** quality (a defect); **A** advisory (listed, never counted as a failure, never in the exit code); **E** error (the page is broken, look at nothing else first); **I** immediate tier (fix at edit time). Scope: **ty** type, **lay** layout, **-** both or neither. 31 rules are slop and 31 quality; 16 are advisory and 2 are errors.

| # | Rule | Tags | Scope | What it flags | Threshold and exemptions |
|---|---|---|---|---|---|
| 1 | `side-tab` | S | - | coloured bar on one side of a rounded card (skip circles, badges, status rows, tab contexts, neutral colours) | side border >= 2px and >= 2x the other sides; on a square box needs >= 3px; the two far corners need radius >= 4px; top or bottom band only 3-12px on a card rounded away from the band |
| 2 | `border-accent-on-rounded` | S | - | thick accent border all round clashing with the radius | border >= 2px and radius > 0 |
| 3 | `overused-font` | S | ty | the first-answer faces: Inter, Roboto, Open Sans, Lato, Montserrat, Arial, Helvetica, Fraunces, Instrument Sans and Serif, Geist (+Sans, Mono), Mona Sans, Plus Jakarta Sans, Space Grotesk, Recoleta | face carries >= 5% of the page's characters; spellings merged (GeistSans = Geist Sans); a brand face on its own domain is exempt (Roboto on Google, Geist on Vercel, Mona on GitHub) |
| 4 | `flat-type-hierarchy` | S | ty | heading and body sizes too close | >= 3 roles (sizes 8-199px); largest step between adjacent roles < 1.25x; becomes advisory when weight separates (headings >= 200 heavier for >= 80% of them); an h1 smaller than body is ignored |
| 5 | `gradient-text` | S I | - | background-clip text over a gradient (bg-clip-text + bg-gradient) | skip a one-colour ramp (channel delta < 12), stops with alpha < 0.15, shimmer text |
| 6 | `ai-color-palette` | S | - | purple, violet or indigo gradient or heading text; cyan-on-dark neon | hue 260-310 (declared purple 250-320), chroma >= 50; large non-heading text needs HSL saturation >= 0.3; stock hexes 7c3aed 8b5cf6 a855f7 9333ea 7e22ce 6d28d9 6366f1 764ba2 667eea; gradient >= 8px per side and 256px2; blur <= 24px; skipped when six or more distinct hues share a role (category colours); a declared purple in DESIGN.md switches the purple forms off |
| 7 | `cream-palette` | S | - | warm off-white page ground by reflex | min channel >= 209, r >= g >= b, r minus b in 6-48; ground bands cover >= 95% of page height |
| 8 | `nested-cards` | S | lay | card inside a card | reported once per outer panel ("and N more"); product mockups and device frames exempt |
| 9 | `monotonous-spacing` | S | lay | one spacing value used everywhere (source scan) | >= 10 samples (rounded to 4px, 0 < v < 200), top value > 60% and <= 3 distinct non-zero values; a dominant 0 is a reset, not a finding |
| 10 | `bounce-easing` | S A | - | bounce, elastic, wobble, jiggle or spring animation names; animate-bounce | cubic-bezier y1 or y2 outside -0.1..1.1; a bounce-named animation whose keyframes only pulse is spared; advisory since the corpus review (harm 0%) |
| 11 | `pulsing-dot` | S | - | small dot with ping, pulse or blink | 2-16px each side, aspect <= 1.5, rounded; reduced-motion blocks stripped before scanning |
| 12 | `blinking-cursor` | S A | - | fake caret animated in a hero | a cursor glyph in the first 1200px; real fields draw their own caret |
| 13 | `shape-assembled-illustration` | S A | - | hero-size SVG scene made of primitives | >= 8 primitives that are >= 25% of drawn shapes, <= 2 text nodes, no pattern, >= 200 x 200 |
| 14 | `organic-clip-path` | Q | - | clip-path polygon or curved path() faking a torn edge or blob | polygon >= 10 vertices or a curved path(); cut corners, diagonals and hexagons are fine |
| 15 | `buried-raster` | Q | - | image under a near-opaque wash or at near-zero opacity | wash alpha >= 0.9, or element opacity < 0.15; icons <= 48px and blur-up placeholders > 4px excluded |
| 16 | `hard-offset-shadow` | Q A | - | visible unblurred shadow | blur 0, spread >= 0, offset >= 4px; a review prompt, waive an intentional neobrutalist use |
| 17 | `dark-glow` | S I | - | coloured halo shadow (box or text) | blur > 4px, chroma >= 30, blur x alpha x opacity >= 3px, lit ring <= 2x the element's area, lifts the surface >= 20/255; zero-offset on any ground, offset ones only on a dark ground (luminance < 0.1); a dark shade in the surface's own hue (<= 50 degrees away, lightness < 0.25) is shade, not glow |
| 18 | `radial-halo` | S | - | chromatic radial wash used as a glow on a dark page | saturated centre fading to transparent |
| 19 | `radial-spotlight-glow` | S | - | accent radial gradient behind a hero or section | effective alpha (stop alpha x element opacity) >= 0.14 and peak contrast >= 1.30 against the surface, and it sits behind text |
| 20 | `marquee` | S | - | continuously auto-scrolling ticker | a `<marquee>` element, or an infinite animation whose keyframes translate a track sideways (calc() offsets read); a carousel that advances on its own counts |
| 21 | `icon-tile-stack` | S | lay | rounded-square icon tile above a heading | tile 32-128px, ratio 0.7-1.4, tint alpha >= 0.05 or a border, radius < w/2, icon < 95% of the tile, tile bottom not more than 4px below the heading top |
| 22 | `italic-serif-display` | S | ty | italic serif hero headline | h1 (or h2) >= 48px, italic, face in the 34-name serif list or a generic serif |
| 23 | `hero-eyebrow-chip` | S | ty | tiny caps label (or pill chip) above a large h1 | h1 >= 48px; sibling 2-60 chars and <= 14px; uppercase with tracking >= 1.6px or >= 0.08em, or bold >= 700 in an accent colour, or a dash prefix; a dated meta line is exempt |
| 24 | `kicker-above-heading` | S | ty | tracked caps or small-caps label as its own block above any heading; banned even once | label <= 14px (up to 0.45 of the heading size, cap 16px), tracking >= 0.06em; nav, breadcrumbs, lists, tables, figures, forms skipped |
| 25 | `numbered-section-labels` | S A | ty | 01, 02 chapter numbers by headings | label <= 13px (up to 0.45 of heading, cap 16px), index <= 40, mono or bold >= 600 or tracked or caps or accent; needs >= 2 distinct indices on the page |
| 26 | `em-dash-overuse` | S A | - | AI cadence in body copy | >= 8 em dashes (or exactly two hyphens) and one per <= 500 characters; runs of 3+ hyphens are rules, not dashes |
| 27 | `marketing-buzzword` | S | - | stock SaaS phrases | any of 29: streamline your, empower your, supercharge your, unleash your, unleash the power, leverage the power, harness the power, built for the modern, trusted by leading, trusted by the world, best-in-class, industry-leading, world-class, enterprise-grade, next-generation, cutting-edge, transform your business, revolutionize, game-changer, game changing, mission-critical, best of breed, future-proof, future proof, seamless experience, seamlessly integrate, drive engagement, drive growth, drive results |
| 28 | `aphoristic-cadence` | S | - | "Not a X. A Y." and "X. No Y." / "X. Just Y." | >= 3 occurrences on the page |
| 29 | `oversized-h1` | S | ty | long headline set at display size | h1 >= 72px, >= 40 characters, and >= 0.28 of viewport height or >= 0.25 of viewport area |
| 30 | `extreme-negative-tracking` | S | ty | crushed letter-spacing | tracking < -0.07em; < -0.09em at >= 40px; CJK text exempt |
| 31 | `broken-image` | Q I | - | img with empty, missing or placeholder src | static markup plus JSX, Vue, Svelte, Astro |
| 32 | `script-error` | Q E | - | uncaught exception or parse failure at load | ad-tech hosts and benign races excluded; judge nothing else before fixing it |
| 33 | `content-hidden-at-rest` | Q E | lay | text left at opacity 0 or hidden after every reveal ran | >= 200 chars of text, >= 150 hidden and > 30% of the total; scroll-linked, closed UI and unstarted sliders exempt |
| 34 | `edge-flush-cards` | Q | lay | cards cut by a scroller edge | flush on one side with a gutter >= 6px on the other; a single card or a stack is not a scroller row |
| 35 | `text-occlusion` | Q | lay | text under an opaque layer or another text run | blurred teaser (blur >= 4px) exempt; advisory inside a recognised mockup |
| 36 | `first-viewport-column-overflow` | Q | lay | one column running far past the fold beside a short sibling | column width 0.25-0.9 of the container, tall content > 1.4x viewport while its shortest side-by-side sibling fits in <= 1x; stacked columns are fine |
| 37 | `gray-on-color` | Q I | - | gray text on a chromatic fill | Tailwind text-gray, slate, zinc, neutral or stone below 700 on bg-hue 200 and darker (50, 100 and /NN tints exempt); computed: background channel spread >= 40 |
| 38 | `low-contrast` | Q I | - | WCAG AA text contrast | 4.5:1 body, 3:1 large (>= 24px, or >= 18.66px bold; a bold-named first face counts bold); within 4.2-4.5 or 2.8-3.0 is advisory; one report per colour pair ("and N more"); decorative and mock text, placeholders with a visible label, glyph-only and disabled text are advisory or exempt |
| 39 | `line-length` | Q | ty+lay | long lines | > 85 chars on >= 2 rendered lines (aim < 80; fix 65-75ch); legal and footnote blocks exempt, fine print advisory |
| 40 | `cramped-padding` | Q | lay | text flush to its box edge | pad < 2px (children < 4px); fix 8px minimum, 12-16 ideal; small chips under 27.5px tall get 0.25em air |
| 41 | `body-text-viewport-edge` | Q I | lay | body flush to the viewport | < 16px gutter (12px at viewports <= 480px) |
| 42 | `tight-leading` | Q | ty | line-height | < 1.3 on wrapped body copy (>= 1.5 line boxes); exempt: type >= 24px, lead text 20-23px up to 3 lines at >= 1.15, caps labels >= 1.0, bold >= 600 titles of <= 2 lines or clamped, anything in a heading; 1.3 exactly passes |
| 43 | `skipped-heading` | Q | ty | h1 then h3 | hidden, sr-only and footer titles excluded |
| 44 | `heading-rhythm` | Q | ty+lay | heading nearer the previous block than its own content | space above must exceed space below; >= 2 violations with a deficit >= 12px; cards under 200px tall exempt |
| 45 | `justified-text` | Q | ty | justify without hyphens | column <= 45 chars per line, word-spaced scripts only (CJK, Thai, Arabic exempt) |
| 46 | `straggler` | Q A | ty | one-word last line | last line <= 30% of the widest, column >= 30 chars, >= 3 words; fix text-wrap: pretty |
| 47 | `unbalanced-heading` | Q A | ty | heading tail far shorter than the line above | tail < 35% of the line above, <= 3 lines, column >= 20 chars; fix text-wrap: balance |
| 48 | `tiny-text` | Q I | ty | running body text under 12px | direct text > 20 chars; skips caps labels, UI context, code, sub, sup, caption; aim 14px minimum, 16 ideal; fine print and mockups advisory, legal blocks exempt |
| 49 | `undersized-ui-text` | Q | ty | links, buttons, nav, labels, table cells under the floor | < 11px (reports at 10.9px and below); legal smallprint floor 10px; a size on the ramp does not exempt it; sup, sub, sr-only, code exempt |
| 50 | `all-caps-body` | Q | ty | uppercase paragraph | >= 80 chars of the element's own text (the longest label measured 71) |
| 51 | `wide-tracking` | Q | ty | letter-spacing on body text | > 0.05em on text > 20 chars; all-caps labels of <= 40 chars on one line, control labels and CJK exempt |
| 52 | `text-overflow` | Q I | lay | content spilling its container with harm | spill >= 16px and clipped, overlapping or reaching the viewport edge |
| 53 | `repeated-container-text` | Q | - | same literal text in one card | >= 3 times in structurally different slots; tables, nav, menus skipped |
| 54 | `clipped-overflow-container` | Q A | lay | overflow hidden clipping an absolutely positioned child | tooltips, menus, popovers; advisory |
| 55 | `design-system-font` | Q I | ty | face not declared in DESIGN.md typography | needs DESIGN.md frontmatter |
| 56 | `design-system-color` | Q A I | - | literal colour outside the DESIGN.md palette and tonal ramps | tolerance 6 channel units; advisory |
| 57 | `design-system-radius` | Q A I | - | radius outside the DESIGN.md scale | tolerance 0.5px; advisory |
| 58 | `design-system-font-size` | Q A I | ty | font size off the DESIGN.md ramp | advisory |
| 59 | `gpt-thin-border-wide-shadow` | S A | - | hairline border plus wide soft shadow on a row of cards | blur >= 32px, >= 3 comparable siblings (size within 25%), all visible at rest; advisory |
| 60 | `repeating-stripes-gradient` | S A | - | repeating-gradient stripes as decoration | advisory |
| 61 | `codex-grid-background` | S A | - | two-axis hairline grid as a page background | fixed-pixel cell; reserve for canvas, map, blueprint surfaces; advisory |
| 62 | `theater-slop-phrase` | S A | - | dismissing something as "theater" | dismissive-head list; advisory |

## Tiers, severity and reporting rules

| Topic | Rule |
|---|---|
| Immediate tier (12) | `broken-image`, `text-overflow`, `body-text-viewport-edge`, `low-contrast`, `gray-on-color`, `tiny-text`, `gradient-text`, `dark-glow` and the four `design-system-*` rules: broken output, objective legibility failures, one-property slop that is trivial to fix where it was written, and system drift that compounds. Everything else waits for one deep pass over the touched files |
| Advisory (16) | `bounce-easing`, `blinking-cursor`, `shape-assembled-illustration`, `hard-offset-shadow`, `numbered-section-labels`, `em-dash-overuse`, `straggler`, `unbalanced-heading`, `clipped-overflow-container`, `design-system-color`, `-radius`, `-font-size`, `gpt-thin-border-wide-shadow`, `repeating-stripes-gradient`, `codex-grid-background`, `theater-slop-phrase`: review prompts, not evidence of a defect |
| Error (2) | `script-error`, `content-hidden-at-rest`: fix before judging anything else, because a broken script can leave most of a page invisible |
| Per-finding demotion | a rule can be advisory for one finding only: `low-contrast` within the 0.3 or 0.2 margin of its bar, on text with no reading job (a one or two letter badge glyph in a small box, a version or build id, a handwriting-face name, mockup and illustration labels) and on a placeholder that has a visible label; `flat-type-hierarchy` when weight separates headings from body; fine print and mockups under `tiny-text` |
| One report per cause | `low-contrast` once per colour pair per page with "(and N more)"; `nested-cards` once per outer panel; `ai-color-palette` once per element and concern; a gradient clipped to text is `gradient-text`'s, not a second palette finding |
| Overlap | when `low-contrast` scores an element below 1.25:1 the text is as good as gone and the size findings (`tiny-text`, `undersized-ui-text`) on it are dropped |
| Painted gate | text and raster rules count only what is painted at capture: text in a closed menu, a parked slide, a `display: none` box, under a covering layer, or at opacity <= 0.02 is not reported (set it right, then scan) |
| Engines | source text (pattern rules only), static HTML (one media environment: screen, light scheme, 1280 x 800; one state), rendered browser (layout, line breaks, geometry), pixel pass (contrast over images). Contrast, `tiny-text`, line breaks and geometry rules need a rendered scan: a clean source scan does not prove them |
| Retired | `image-hover-transform` (a hover zoom on a card image is a convention, and it fired where hover cannot happen) and `layout-transition` (advisory at 9% judged harm, then zero harm on two more cohorts) |

## Fix direction by family

| Family | Rules | Do instead |
|---|---|---|
| Borders and cards | `side-tab`, `border-accent-on-rounded`, `nested-cards`, `icon-tile-stack`, `gpt-thin-border-wide-shadow` | a full border, a tint, a leading icon or label; one containment layer; icon beside the heading or loose in flow; commit to an edge or an elevation, not both |
| Colour and light | `ai-color-palette`, `cream-palette`, `gradient-text`, `dark-glow`, `radial-*`, `hard-offset-shadow`, `repeating-stripes-gradient`, `codex-grid-background` | a deliberate palette from the subject; solid text colour; neutral elevation; a solid or shifted ground; keep grid and hard shadows for surfaces and worlds that earn them |
| Type | `overused-font`, `flat-type-hierarchy`, `italic-serif-display`, `hero-eyebrow-chip`, `kicker-above-heading`, `numbered-section-labels`, `oversized-h1`, `extreme-negative-tracking` | a face chosen from the real headline; one stronger size step; roman or a non-serif display; open with the heading; shorter headline or smaller size; optical, not destructive, tightening |
| Reading comfort | `line-length`, `tight-leading`, `tiny-text`, `undersized-ui-text`, `all-caps-body`, `wide-tracking`, `justified-text`, `straggler`, `unbalanced-heading`, `heading-rhythm`, `cramped-padding` | 65-75ch, leading 1.5-1.7, 16px body and an 11px floor for controls, sentence case for sentences, left-aligned or hyphenated, `text-wrap: pretty` and `balance`, more space above a heading than below, 8px minimum inside boxes |
| Layout integrity | `text-overflow`, `edge-flush-cards`, `text-occlusion`, `first-viewport-column-overflow`, `clipped-overflow-container`, `repeated-container-text`, `skipped-heading` | let text wrap, give scrollers an equal inset, move the text out from under layers, balance columns, say a thing once, keep heading levels in order |
| Motion | `bounce-easing`, `pulsing-dot`, `blinking-cursor`, `marquee` | exponential ease-out; pulse only live data; no fake prompt; let readers move at their own pace |
| Copy | `marketing-buzzword`, `aphoristic-cadence`, `em-dash-overuse`, `theater-slop-phrase` | the specific verb and noun; say the sentence once; commas, colons, periods |
| Material honesty | `buried-raster`, `organic-clip-path`, `shape-assembled-illustration`, `broken-image` | let a produced material show (tint under 0.9 alpha, a blend mode) or remove the file; a real cut-out for an organic shape; real artwork for a hero visual |

A rule that fires on a deliberate choice is not an automatic fix: record the waiver (narrowest first) per [detector-calibration-and-triage.md](detector-calibration-and-triage.md) and name the material or brief that earns it.
