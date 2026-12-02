# Hero, section, bento and CTA discipline (taste rules)

Read when composing or reviewing a landing page or portfolio: hero content and sizing, how many layout families a page uses, bento grids, section headers, button labels and form contrast. These are **taste defaults** from a user-level skill, written as pass-or-fail checks so a reviewer can count them. The pack's compositions, hero postures and floor ([layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md), [floor-and-gates.md](floor-and-gates.md)) are the owners; where a rule below is stricter or differs, it is marked **stricter** or **conflict** with who wins.

## 1. Hero

| Rule | Check | Relation to the pack |
|---|---|---|
| Fits the first viewport | headline at most two lines on desktop, subtext at most 20 words and four lines, CTAs visible without scrolling | pack item 9 (same intent). If the copy is too long, cut copy or lower the font scale; a value proposition that cannot be said in 20 words of subtext is unclear, not the rule too tight |
| Plan type size and image size together | for a large hero asset and a headline over six words, do not start at the largest display size; a mid range of display sizes for most heroes, the largest size only for a 3-5-word headline | a four-line hero headline is a font-size error, not a copy-length error |
| Top padding capped | at most about 6 rem at desktop | more makes the hero float mid-viewport and read as a bug; if it needs air, enlarge type or the asset |
| Text stack of at most four | eyebrow or brand strip (zero or one) + headline + subtext + CTAs (one primary, at most one secondary) | **stricter** than the pack's "one headline, one sentence, one or two actions" only in allowing a pre-headline element; the pack's floor item 15 (no eyebrow) wins unless the brief pins one |
| Banned inside the hero | a tiny tagline under the CTAs, a trust micro-strip, a pricing teaser, a feature bullet list, an avatar row of social proof | they belong in the sections directly below. If both an eyebrow and a tagline exist, drop the tagline |
| Logo wall sits under the hero | never inside the hero's flex row | and only the owner's real logos: see [taste-imagery-and-social-proof.md](taste-imagery-and-social-proof.md) |
| Needs a real visual | text on a gradient blob is a placeholder, not a hero | see imagery order in [imagery-and-material.md](imagery-and-material.md) |

## 2. Navigation

One line at desktop (at 1024 px if that is the desktop breakpoint): condense labels, drop secondary items or move to a menu rather than wrap. Height at most 80 px, default 64-72; no tall "agency" bar eating a sixth of the viewport. The pack's nav range is 56-80 px ([layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md) section 7).

## 3. Section rhythm

- **Layout families:** a layout family (three image cards, full-width quote, text-and-image split) serves **at most one section per page**, so "selected work" never looks like "what we do"; a page of eight sections uses at least four families. **Stricter** than the pack ("never more than two neighbours with the same skeleton, three to six compositions per page"); use the strict form for portfolio and agency pages, the pack form elsewhere.
- **Zig-zag cap:** at most two consecutive sections of image-and-text split (left image then right image). The third in a row fails; break it with a full-width band, a vertical stack, a bento, a marquee (at most one per page) or another family.
- **Explicit mobile collapse per section:** every multi-column section declares its behaviour below the tablet width in the same component. "Tailwind will handle it" is not a declaration.
- **Content density per section:** headline of eight words or fewer, a sub-paragraph of about 25 words or fewer, plus one visual or one CTA, unless the section's job needs more. Details and the long-list alternatives: [taste-content-and-copy-tells.md](taste-content-and-copy-tells.md).

## 4. Eyebrows and split headers

- **Eyebrow restraint.** An eyebrow is the small, uppercase, wide-tracked label above a section head. If a brief pins eyebrows, the cap is **one per three sections, the hero counting as one** (a nine-section page has at most three). Mechanical check: count the small-caps or tracked-caps labels above headlines across section components; the count must not exceed `ceil(sections / 3)`, and two sections in a row after one never carry one. Better: drop it and let the headline do the work. **Conflict:** the pack's floor item 15 is stricter (no eyebrow, default tier D), and item 14 bans tracked caps on labels; the pack wins, and this cap is only the fallback when a brief or brand pins the device.
- **Split-header caution.** The "big headline on the left, small explainer floating on the right" header should not be the default; one section, one message. If both are needed, stack them (headline, then body at 65 characters). Use the split only when the right column carries something real (a visual, a control). **Conflict:** the pack's section anatomy allows a split head block as one option ([layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md) section 3); treat the pack as the owner and this as a caution against using the split everywhere.

## 5. Bento grids

- **Rhythm:** do not stack six rows of left image and right text; alternate full-width feature rows, unequal tiles and vertical breaks.
- **Exact cell count:** a bento has exactly as many cells as there is content: three items, three cells (1+2, 2+1 or an asymmetric trio); five items, five cells (2+3, 3+2, hero plus four). An empty cell in the middle or at the end means the grid was planned wrong: reshape it, do not paste a blank tile.
- **Background diversity:** a multi-cell grid cannot be six white-on-white text cards. At least two or three cells need real variation: a real image, a brand-appropriate gradient (not the default purple), a pattern or a tinted ground. A cream-on-cream bento with only type is the default look even on a good page. The pack's bento composition ("four to six tiles, at least two with a visual, one clearly the lead") agrees.

## 6. Calls to action and controls

| Rule | Check |
|---|---|
| Button contrast | verify the label against its background before shipping: no white text on a white button, no transparent button with no border on the page ground; 4.5:1 for body-size text, 3:1 for large (18 px and above) text; ghost buttons over photography need a scrim, backdrop or stroke. Measuring: pack floor item 18 |
| One line | labels do not wrap at desktop; shorten (three words at most for primary CTAs, ideally one or two) or widen the button, never cap its width artificially. Pack floor item 23 |
| One label per intent | two CTAs with the same intent on a page fail: "Get in touch", "Contact us", "Let's talk", "Start a project", "Reach out" are all the contact intent, so pick one label and use it in nav, hero and footer. The same for "Try free", "Get started", "Sign up free" (sign-up) and "View work", "Browse projects" (portfolio) |
| Tactile press | on `:active` a 1 px downward shift or a scale of about 0.98 simulates a push (pack: a 1 px drop on press) |
| Form contrast | inputs, placeholder text, focus rings, helper and error text all pass AA against the section ground; light placeholder on a near-white form, white form on a white section and labels greyer than 4.5:1 all fail |
| Form layout | label above the field, helper optional but present in markup, error below, a consistent gap; never placeholder-as-label. Full field rules: [interaction-states-and-motion.md](interaction-states-and-motion.md) section 2 |
| Loading, empty, error | skeletons in the final layout's shape instead of generic spinners; composed empty states that say how to fill them; inline errors, toasts only for transient ones (pack sections 1 and 3 of the same file) |

## 7. Pre-ship counts (mechanical where possible)

- [ ] Hero: headline lines, subtext words, text elements, top padding, CTAs above the fold.
- [ ] Eyebrow count against `ceil(sections / 3)` (only if eyebrows are pinned).
- [ ] Layout families used (at least four on an eight-section page, if the strict form applies); zig-zag run length at most two.
- [ ] Bento: N items, N cells, at least two varied cells.
- [ ] Distinct CTA intents each have one label across nav, hero and footer.
- [ ] Every button and form field checked for contrast and for single-line labels.
