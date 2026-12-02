# Extended gates

Read when a build or review needs more than the 24 floor items: a page that "passes the floor" and still reads as generated, a disputed finding that names a gate number, a linter report that cites one, or a sweep that must be thorough. [floor-and-gates.md](floor-and-gates.md) owns the 24 items, the tiers and the reflex list; this file is the longer table of what else a mechanical or judged pass can refuse. Numbers keep the source numbering so a linter's output maps back: **G<n>** is a numbered gate, **F<n>** a finish check. Floor items 1-24 are not repeated; the map below says where each lives.

Pack classes as in the floor: **[M]** grep or lint, **[M+J]** candidates then a look, **[R]** needs a render ([render-measurements.md](render-measurements.md) has the method), **[R+J]** measured then judged, **[J]** judged. Tier: **Fl** never waivable (access, honesty, robustness, or a house rule), **Rx** a reflex (fix, or waive on the record per [waivers-and-skill-self-lint.md](waivers-and-skill-self-lint.md)), **Fin** finish (answered with a reason, never blocking), **Led** ledger (a note about repetition). Numeric thresholds are the source author's taste defaults unless they are WCAG or platform standards; a brief may override a **Rx** or **Fin** item, never a **Fl** one.

**Floor items in this file's numbering:** 1 = G48, 2-3 = G10a, 4 = G27 and G62, 5 = G26a, 6 = G34, 7 = G50, 8 = G44d, 9 = G44b and G6a, 10 = G46a and G70, 11 = G4, 12 = G30a, 13 = G2a, G2b, G7a, 14 = G67, 15 = G54, G38i, G38iii, 16 = G58, 17 = G25 and G75, 18 = G40 and G41, 19 = G63, 20 = G47a, 21 = G29, 22 = G26b, 23 = G49a, 24 = G28a and G76. Rows below extend those where a threshold, guard or detection rule is missing from the floor.

## 1. Colour and surface

Hue ranges used to decide "banned gradient" (G2a, Fl, [M]): stops with chroma above 0.04 and opacity above 5% are read in OKLCH hue degrees. Purple 265-330 beside blue 200-264 is purple-to-blue; purple beside pink (331 wrapping through 25) is purple-to-pink; cyan 170-230 on a paper darker than L 40% is cyan-on-dark. Repeating-gradient patterns (stripes, grids) are removed before the test.

| Gate | Tier, class | Check | Fix | Why |
|---|---|---|---|---|
| G2b | Rx [M] | gradient text in any other hue pair, or `background-clip: text` over a non-gradient. Guard: single-hue ramp (stops within 40 degrees), both stops tokens, contrast passes | solid ink; weight or a display face | emphasis handed to a filter instead of the type |
| G7b | Rx [M] | a surface token that resolves to pure `#000`, `#fff` or an `oklch` at 0% or 100% lightness. Guard: the brief or brand pins an absolute surface (record it). Modern-minimal registers allow white paper | tint the paper toward the anchor hue, chroma 0.005+ | absolute surfaces vibrate and are the default look |
| G22 | Rx [M+R] | neutrals at zero chroma and full opacity on a page with an anchor hue (mask and filter properties exempt; modern-minimal exempt) | chroma 0.005-0.018 on every neutral | tinted neutrals read as one family with the accent |
| G23 | Rx [M+R] | accent as a background on a viewport-scale rule (body, section, hero, band, `min-height` 40vh or 320px, `inset: 0`) unless 20% opacity or less or a declared posture; display type of 48px or more set in accent; render: accent over about 5% of 1280 x 800 | retreat; big colour belongs to paper or field tokens, or declare the posture (committed, full palette, drenched) | an accent only signals while it is rare |
| G29 | Rx [M+J] | glow and wash: a coloured (chroma over 0.04) zero-offset shadow blurred over 20px; a positioned pseudo-element with `filter: blur` over 40px; `backdrop-filter: blur` over a near-white or near-black below 95% opacity (glass). Atmospheric registers may keep two fixed radial blooms of 20-30% of the canvas, never animated | solid or grained surface; depth by lightness steps and offset shadows | the bloom is the tell however it is drawn |
| G41 | Fl [M+R] | button text within 5% lightness and 0.05 chroma of its fill; accent used as a fill with no ink token; ink under 4.5:1 on the accent; a dark surface (L under 50%) whose rule sets no text colour; grey text on a coloured surface | a paired ink token; the dark panel swaps its text in the same rule | the commonest unreadable pair |
| G65 | Rx [M+J] | the named look on a custom build: paper L 90+ with hue 55-105, a high-contrast serif display (Didone, Playfair, Fraunces, Instrument Serif, Cormorant, Canela and kin), accent chroma 0.08+ at hue 15-55. Guard: the user pinned it | move one axis: accent first, paper second, display last | the most recognised generated look; warm or bookish prompts pull hardest toward it |
| G74 | Rx [M] | a framework default swatch in the token block (Tailwind slate-900/800/50/500, indigo-500, violet-500, blue-500) or five or more palette utility classes in one file. Guard: the pre-flight found it in the project | a colour mixed for this page in OKLCH | stock swatch is the AI look |

## 2. Type

| Gate | Tier, class | Check | Fix | Why |
|---|---|---|---|---|
| G1 | Rx [M] | display token or heading rule is Inter, Roboto, Open Sans, Poppins, Lato, or a system face (system-ui, Arial, Helvetica, Segoe UI). Guard: two or more families declared on purpose | a display face chosen per [genres-and-themes.md](genres-and-themes.md) | the default display voice of generated pages |
| G25 | Rx [M+R] | prose `max-width` outside 45-75ch (a lede, caption or two-sentence block may start at 28ch); render: three or more lines averaging over 88 characters | `max-width: 65ch` | measure drives readability |
| G37 | Rx [M] | more than three families on a page. Guard: a font slot with its stand-in on record (backstop four) | display, body, one outlier with one role | a third voice in running use reads as unplanned |
| G38i, ii, iii | Fl, Rx, Rx | i: `em` or `i` inside a heading unless restyled normal. ii: italic set on heading rules (guard: declared on the display token, every head at that level, true italic, `font-synthesis: none`). iii: one word or phrase in a heading set apart by colour, weight, highlight or underline (guard: the theme names it as its signature, once, in the hero) | heading one weight, one style, one colour; stress by line break or a second line at a second size | the accented word is the next most common machine-made head after the eyebrow |
| G55 | Fl a, Rx b [M] | uppercase display or 28px-plus type that can wrap with `line-height` under 1.0 (a); single-line caps lockup under 1.02 (b, guard: cannot wrap at 320) | 1.0 minimum, 1.02-1.08 recommended | stacked capitals have no descender room, lines touch |
| G64 | Rx [M+J] | monospace on labels, captions, meta, table heads, tags, chips or small type when neither display nor body is mono and the content is not code, a figure or a measurement | body face, one step smaller, sentence case | mono as costume |
| G75 | Rx [R] | running text under 12px, functional text under 11px, multi-line prose leaded under 1.3 | body 16px at 1.5-1.65 | strain and zoom resilience |

## 3. Structure and layout

Z ladder (G56): base 1, raised 10, dropdown 100, sticky 200, sticky nav 300, modal 400, toast 500, tooltip 600. Spacing ladder (G24): 2, 4, 8, 12, 16, 24, 40, 64, 96, 144 px as named tokens; `gap` between siblings, `margin` only to break the flow.

| Gate | Tier, class | Check | Fix | Why |
|---|---|---|---|---|
| G3 | Rx [M+R] | three or four equal-width tiles (within 4%), each opening on an icon (96px or less) over a heading; an icon in a rounded filled tile; a coloured side stripe of 3px or more on a card | vary widths and heights, inline icons, hairline or no border | the card deck is the page shape of generated sites |
| G6b | Rx [J] | hero 92dvh or taller with no stated posture, or title, lede, action and mark all on one centred axis. Playful and atmospheric registers answer with a centred canvas as normal | at most two centred elements, one breaking alignment (see [layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md)) | four stacked centred things is a default, one centred object is a composition |
| G8, G32 | Rx [J], Led | hero, three features, call to action, footer; or the same section compositions in the same order, or six-axis fingerprint sharing over three axes, as an earlier build in the project | build differently; state the delta | repetition across builds is the strongest sameness signal |
| G9 | Rx [J] | every seam separated the same way with the same gap | climb different rungs of the surface ladder at different seams | rhythm is what makes a page read as set |
| G24a, b | Fl, Rx [M] | a raw padding, margin or gap length that equals an existing `--space-*` value (a); a px value above 2 that is not a multiple of 4, three nudges allowed (b) | the token; the scale | one place to retune the rhythm |
| G42 | Rx [M] | default chrome: nav of a wordmark, 4-6 inline links, one button and a 1px hairline; footer of four or more link lists or four equal link columns. Guard: the build names its nav and footer shape | decide and name it, or build another shape | chrome is where templates hide |
| G44a, c | Rx [R+J] | hero content off centre for its posture (space below should be 1.0-1.5 times space above); at 1440 x 900 the next section starting above 760 or below 900; visual centre over 60px from the text centre, or over 120px away, or pinned to the edge | centre the content in its screen; hero fills its screen and only its screen | see [render-measurements.md](render-measurements.md) section 4 |
| G53 | Fl [M] | CSS-only radio tabs at `position: absolute; top: 0` with no JS `preventScroll` guard | radios in flow at zero size, or a handler | the page jumps on every click |
| G56 | Fl [M+R] | two `position: sticky; top: 0` elements (a section head sliding under the nav) | second takes `top: var(--banner-height)`; nav z above sticky z | overlap hides content |
| G58 | Fl [M+R] | the limits behind floor item 16: `h1` over 7 words or 50 characters; hero paragraph over 12 words; over 2 text blocks before the hero actions; over about 80 words in any 900px window; over 450 visible words a page (screen-reader-only and hidden text excluded). House rule | headline, one sentence, actions; section is a head block then one composition | one idea per screen |
| G59 | Rx [M+R] | gap between sections under 120px at 1440 (64 where the paper changes), measured between content edges, or every gap equal, or over 9 sections | 120px minimum, varied across three gap tokens. Guard: a dense shape separating by rules and colour | cramped or metronomic rhythm |
| G71, G72 | Rx [R] | head nearer what precedes it than what it heads (space above under 0.75 times below); text closer than max(8px, 0.5em) to the sides, or max(4px, 0.3em) to the top and bottom, of a filled or side-bordered box; running text within 8px of a phone edge | twice the space above a head as below; pad the box; 16px gutter | proximity groups things, so the wrong grouping reads as an error |
| G77, G78, G79 | Rx [R] | a section below the hero with no mass (no visual 300px tall, no set of three across, no list or table of four rows, no statement) or a body under 72% of the container; median `h2` under 40px at 1440; over 160px of nothing under the hero content | widen, add a visual, set a statement, merge the section; never add copy or shrink a gap | a page of small things on a wide canvas |

## 4. Pictures and material

| Gate | Tier, class | Check | Fix | Why |
|---|---|---|---|---|
| G30b | Rx [M] | two icon libraries (Material, Heroicons, Lucide, Phosphor, Font Awesome, Feather, Tabler, Bootstrap Icons). Guard: the second is a brand mark in two slots | one library | mixed strokes and sizes |
| G33 | Fl [M] | decorative `svg` or `canvas` with no `aria-hidden`, label, title or labelled ancestor | hide or name it | screen readers announce noise |
| G47b, c | Rx [M], [J] | b: a phone, laptop, terminal or editor frame (guard: one, real content inside). c: styled-div product UI outside a slot, a many-vertex `clip-path` standing for a photo edge, CSS bevels faking an object, a stripe or grid background with nothing under it, a placeholder-image service URL. Guard: the theme's material is geometry | the product built in a slot, a real asset, or nothing | the test is whether the thing pretends |
| G66 | Rx [J] | decoration text: rotated vertical text, scroll cues, version or beta pills in the hero, weather or locale strips, credit lines under stand-ins, "01 / 4" counts on tiles. Guard: the text is a real fact (launch, venue) | delete; a lost fact becomes a caption or footer line | says "designed" without carrying a fact |
| G68 | Rx [M] | over 5 empty `data-slot`s, or 4+ in one row or grid. Guard: the user named that many | set the set in type; keep one or two slots holding a photograph or the product | blank frames read as an unfinished wireframe |
| G73 | Fl [R] | text painted under another element (sticky and fixed chrome excepted), found by hit-testing at scroll steps | own space or a surface above the cover | unreadable by overlap |
| G76 | Fl [M+R] | `img` with no source or that fails to load; a library photo without credit; a paid stock photo (fail); a free stock hotlink (warn: their terms bar images picked by an AI tool) | the real file, or a credited free-licence photo ([imagery-and-material.md](imagery-and-material.md)) | broken proof and licence risk |
| G80 | Rx [R+J] | a drawn illustration: inline SVG 120px or more per side with 3+ curves or 6+ shapes in 3+ fills and no text, unless named chart, map, diagram, logo, icon, flag, QR or avatar | a photograph, the product built, or type at scale | drawn mascots read as generated |
| G81, G82 | Rx [R] | an empty picture (slot 160 x 120 or gradient block 300 x 200 showing only its wash); 24+ identical marks standing for a quantity (or text saying "one mark for each") | the real image or product; set the number in type | a counting device is a number in disguise |
| G83 | Rx [R] | photographs over about a third of the page below the hero (45% on a photograph-led shape), 3+ pictures | cut or shrink; carry the rest in type, figures, product or a table | reads as a stock gallery. Guard: a portfolio of the owner's own work |
| G84, G85 | Rx [J], [R] | a built mock of a product that exists and can run (84); the last section or footer is an email sign-up on a page whose job is not a mailing list (85; guard: the user asked, or the button books, orders or starts the product) | capture the real product; end on what the visitor came to do | fake proof; the stock close |
| F9 | Fl, Fin | fake-human avatar services (pravatar, dicebear, randomuser, ui-avatars, thispersondoesnotexist) are a fail; stock URLs with person keywords warn | the real person's photo or none | generated strangers are fabricated social proof |

## 5. Chrome and copy

| Gate | Tier, class | Check | Fix | Why |
|---|---|---|---|---|
| G19 | Fl [M] | placeholder names (Jane Doe, John Smith); cliche names (Acme, Nexus) unless the page's own title; buzzwords: seamless, robust, empower, supercharge, elevate, effortless, unlock, unleash, next-generation, world-class, best-in-class, industry-leading, mission-critical, future-proof, cutting-edge, streamline, revolutionize, game-changing, enterprise-grade; the rebuttal cadence ("Not X. Y.") 3 times; "quietly trusted"; filler openers ("Whether you're", "Built for the modern", "In today's"); "Say goodbye to", "We've got you covered", "No credit card required", "Everything you need to", "All in one place"; lorem ipsum; a heading "Meet <Name>" or "X. Y. Z."; em or en dashes. Warns: a stock second hero action beside the filled one (Learn more, See how it works, Watch demo, Get started, Book a demo), "Read more" labels twice or more, "All rights reserved" | say what the product does in its own nouns | a recognisable generated voice. User-supplied wording is material: a "copy verbatim" note downgrades these to notes |
| G46b | Rx [J] | a bare figure as the only hero headline; static flags for metric shapes ("3x faster", "trusted by 10,000", "99.9%", "N% uptime", "saves N hours"): verify the user gave the number | pair the figure with its meaning, unit and source | invented proof |
| G69 | Rx [M+J] | one fact (price, time, date, count) printed in four or more sections, or a section's last line restating its heading. Guard: a ledger or table that repeats a value by nature | say each fact once where it does work | repetition reads as filler on a thin brief |
| G70 | Fl [M+J] | a script prints success ("Sent", "Thanks", "Reserved", "You're on the list") with no fetch, XHR, beacon or submit behind it | empty `data-endpoint`; validate, post nowhere, say so; no success state | an invented outcome |

## 6. Motion and interaction

| Gate | Tier, class | Check | Fix | Why |
|---|---|---|---|---|
| G10b | Rx [M] | transitioning or keyframing `margin` or `padding`. Guard: a morph whose outer height stays fixed | `transform` | layout work every frame |
| G11 | Rx [M+J] | the same hover scale on two or more selectors; an image scaling or rotating on hover; the lift-plus-shadow hover on three or more selectors; hover on a non-interactive element | one signal per element, on the container | uniform hover is a template |
| G12 | Rx [M] | `cubic-bezier` with y1 or y2 over 1.05 or under -0.05 on UI state. Playful registers with a declared spring may use it on the primary action and one character moment | exponential ease-out | bounce reads as toy |
| G15, G17, G18 | Fl [M] | a focus ring whose outline or shadow transitions; a tooltip focus delay equal to its hover delay; an infinite loop on a carousel, marquee or ticker with no pause on hover and focus | instant ring; hover 800-1000ms, focus 0; pause on hover and focus plus a visible control past 5 seconds | access and control |
| G16 | Rx [J] | a celebratory toast for an effect the user already sees | silent success | toasts are for failures and invisible effects |
| G28b | Rx [M] | video without `poster` or a priority hint. Guard: below the fold and not the LCP | add them | blank frame, slow first paint |
| G39a, b | Fl, Rx [M+R] | a border width that shifts between states; focus built from `border`; input height unequal to the adjacent button; disabled by opacity alone (a). Control height outside 44-52px on a marketing page; app UI 32-40px with a 44px hit area (b) | constant border, `outline`, shared height, three disabled channels (opacity, `cursor: not-allowed`, native attribute) | layout shift and weak states |
| G49b | Rx [M+R] | a footer link, tab or breadcrumb wrapping. Guard: a real phrase, two lines at most | shorten | rhythm |

## 7. Finish checks (never block; answer each with a reason or fix)

| F | Check | F | Check |
|---|---|---|---|
| F1 | straight quotes in prose | F14 | helper-text slot without reserved `min-height: 1lh` [J] |
| F2 | `...` for an ellipsis | F15 | page invariants: two or more container widths of 900px+; three or more different multi-column gaps of 24px+; more than one primary button style, radius per nesting level; more centred head groups than left-aligned |
| F3 | no `text-wrap: balance` on display heads | F16 | `::selection`, `scrollbar-color`, `caret-color` (with inputs) missing while an accent token exists |
| F4 | two filled primary-button recipes, or two filled buttons side by side | F17 | text squeezed under 8 font-widths wide over 3.6+ lines at 1440 [R] |
| F5 | an icon in a coloured round coin (50% radius, filled, 64px or less) | F18 | a slot under 40px either way, or slots and no slot script [R] |
| F6 | display-size (24px+) figures in stat, price, table or count rules without `tabular-nums` | F19 | more than three weights in running use (30+ characters each) [R] |
| F7 | one container recipe (border, radius, surface, shadow) on 6+ selectors; pill radius on 5+ non-controls | F20 | an orphan item alone on the last row of an equal grid or wrapping row [R] |
| F8 | more than one scroll-choreography pattern | F21 | a skipped heading level |
| F10 | Lottie where CSS or SVG would do [J] | F22 | justified text without `hyphens: auto` |
| F11 | highlighter band at the baseline not behind the x-height; underline over 2px or offset over 0.25em [J] | F23 | no `lang`, `<title>` or meta description |
| F12 | unequal-height flex row without `align-items: center` [J] | F24 | a hairline border under a wide soft shadow (24px+ blur) on one surface |
| F13 | the outlier face carrying more than one role [J] | F25, F26 | content a phone never gets; a stub last line: see [render-measurements.md](render-measurements.md) |

## 8. Scope notes

- A single **component** skips page-only gates (G3, 8, 9, 25, 28, 32, 34, 42, 44, 46b, 47b, 47c, 49, 50, 54, 55, 56, 58, 59, 65, 66, 68, 69, 71, 77-83, F7, F8, F15, F16, F20) and keeps the floor. An **app screen** skips G1, 6, 8, 9, 32, 42, 44, 46b, 58, 59, 66, 68, 77-79, 81-83, 85, F8, F15, F20; everything else binds ([modes-and-direction.md](modes-and-direction.md) for the Operate rules).
- Where an earlier layout is kept (polish, restyle) the structural gates become notes: [redesign-record.md](redesign-record.md).
- A retired gate number is never reused, so an older report still reads. Source tiers and the 24-item floor were compared on 2026-12-02; the linter's own tier map wins over this table if they differ, and the source's linter was not run here.
