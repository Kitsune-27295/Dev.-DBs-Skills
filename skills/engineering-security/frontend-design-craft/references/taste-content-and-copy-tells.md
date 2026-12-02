# Content density, copy and the generated-page tells list

Read when writing or reviewing the words and small furniture of a landing page or portfolio: how much text per section, long lists and spec tables, quotes, demo data, labels, separators, scroll cues, captions and punctuation. Every item is a **taste default** from a user-level skill; the pack's floor and reflex lists ([floor-and-gates.md](floor-and-gates.md)) already hold the larger tells (eyebrows, tracked caps, middle-dot strings, status dots, fake window chrome, scroll cues in the reflex list), so this file keeps only what they do not state. A pinned brief or brand overrides any of it, on the record.

## 1. Content density

- **Per section by default:** a headline of eight words or fewer, a sub-paragraph of about 25 words or fewer, plus one visual or one CTA. More needs a reason tied to the section's job. (The pack's copy budget, about 80 words per screen, is the screen-level equivalent.)
- **No data-dump sections** on a marketing page: a 20-row publication table, a 30-row award list or a huge pricing matrix. Use the top three to five highlights with a "view all" link, a marquee or carousel for breadth, or a separate page if the data is the product.
- **A long list needs a different component, not a longer list.** For more than five items, a plain bullet list or a rule-per-row list is the lazy default. Choose one of: a two-column split with grouped items; a card grid with image and label; tabs or an accordion when items are categorisable; horizontal scroll-snap pills; a carousel for breadth (testimonials, logos, capabilities); a marquee for "many things that need no individual attention".
- **Spec sheets** (cookware, hardware, apparel, artisan goods): a ten-row table with a hairline under every row is the weakest default. Alternatives: a two-column card grid (spec name, large value, one line on why it matters); scroll-snap pills; three or four grouped clusters ("Materials", "Cooking", "Warranty") each with one soft divider and a heading; featured-versus-rest (three or four large tiles, the remainder under a "full specifications" disclosure).
- **Dividers:** do not put both a top and a bottom border on every row of a long list; pick one and use it sparingly.
- **Scoring bars with filled background tracks** (a grey track with a partial fill) are dashboard clutter on a landing page: use a number plus a small icon, or a tiny inline bar without a track. See [responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 3 for real charts.

## 2. Copy self-audit (before declaring done)

Re-read every visible string: headlines, subheads, button labels, body, captions, alt text, footer text, error messages. Flag any that is grammatically broken, has an unclear referent ("we plan to stay that way" with no antecedent), sounds like machine wordplay (a cute but wrong phrase, a forced metaphor that does not track), or reads like a model trying to sound thoughtful (performed humility, fake craftsman labels, mock-poetic micro-meta). Rewrite each flagged line as a plain functional sentence: boring and correct beats cute and wrong.

- **One copy register per page.** Do not mix technical mono ("47 tasks, 0.6 context switches a day"), editorial prose and marketing punch unless the brand voice calls for it.
- **Fake-precise numbers.** Figures like `92%`, `4.1x`, `48k`, `5.8 mm` are acceptable only if they come from real data, or are labelled mock or sample; otherwise they are invented specifics (pack floor item 10).
- Filler verbs ("elevate", "seamless", "unleash", "revolutionize") and placeholder brand or person names ("Acme", "Nexus", "John Doe") are already gate G19 in [gates-extended.md](gates-extended.md) and rule 27 in [ui-antipattern-catalogue.md](ui-antipattern-catalogue.md); not repeated here.

## 3. Quotes and testimonials

Only quotes that were supplied (pack: never write or paraphrase one). Form rules: at most three lines of quote body (a snippet, not the review); a very small footer-style quote may stretch slightly, the test is "fits in a glance"; attribution is name plus role (plus company if wanted), never a bare first name; typographic quotation marks or none, never straight ASCII quotes; no dash flourishes inside the quote text.

## 4. Demo data

For a built, labelled product sample, prefer realistic, locale-appropriate names and organic-looking values (`47.2%`, a plausible phone format) over too-perfect numbers (`99.99%`, `50%`, `1234567`) and stock "egg" avatars or a bare user glyph. **Reconciliation:** this applies to in-product demo data that is labelled as a sample. For anything a visitor could read as a claim about the owner's business, the pack wins: no invented customers, metrics or people ([imagery-and-material.md](imagery-and-material.md) section 3, [modes-and-direction.md](modes-and-direction.md) section 2). Placeholder names as such are gate G19.

## 5. Tells the pack's floor and gates do not list

Already owned elsewhere, so not repeated: decoration text (rotated vertical text, scroll cues, version or beta pills in the hero, weather or locale strips, credit lines under stand-ins, "01 / 4" counts on tiles) is gate G66 in [gates-extended.md](gates-extended.md); numbered chapter labels are rule 25 in [ui-antipattern-catalogue.md](ui-antipattern-catalogue.md); eyebrows, tracked caps, middle-dot strings, status dots and fake window chrome are floor items 14, 15, 19 and 20. What remains is below. Treat as defaults to avoid unless the brief calls for them:

| Group | Avoid |
|---|---|
| Counters and stamps | live-stock counters ("Reservation 412 of 800") unless it is a real limited-run waitlist; version footers (`v1.4.2`, `Build 0048`, `last sync 4s ago`) on marketing pages; "Brand · No. 01" micro-meta lines |
| Hero furniture | a decorative strip at the bottom of the hero (`BRAND. MOTION. SPATIAL.`) unless it is real navigation or real status; a city or clock strip unless the business is place-based (a single contact address in the footer is fine) |
| Labels | step labels such as "Stage 1", "Step 1", "Phase 01", "Pass One" (name the step by its verb-noun: Install, Configure, Ship); poetic section labels ("From the field", "On our desks", "Loose plates") instead of plain ones ("Testimonials", "Latest writing", "Now working on"); "Quietly in use at" headers (use "Trusted by", "Used at", "Customers include", or no heading) |
| Sentences | micro-meta sentences under a heading ("Each of these ships today, not a roadmap promise. The list will stay short on purpose."): heading and body are enough; mock-humble industry asides ("We respect the French ones") |
| Overlays and captions | pills or tags laid over photographs (`Brand · 02`, `PLATE · BRAND`): let the image speak or caption it below, outside the frame; photo-credit-style captions as decoration (`Field study no. 12 · Ines Caetano`, `Frame XII · 35mm`); real credits only for real photographers, in the footer |
| Page furniture | crosshair or hairline grid lines drawn only to feel designed; broken-and-italicised headlines as a default flourish (`for thirty<br><em>years.</em>`); a tiny paragraph floating in a section header's top-right corner with no alignment to anything |
| Dots | a middle dot at most once per metadata line, never as the universal separator; zero decorative status dots by default, one per section at most when the dot is a real live state |

## 6. Dash alternatives (house default, stricter than the advisory rule)

Em and en dashes in page copy already fail gate G19, and the catalogue's advisory threshold (rule 26) is looser. If a project follows the strict form, the substitutes are: a full stop, a comma, parentheses or a colon in running text; a hyphen with spaces, or a line break with a lighter-weight name, for attribution; a hyphen for ranges (`2018-2026`, `40-80k`). Only the hyphen and a true minus in maths remain. Record a brief override when the brand uses dashes on purpose; a grep for the two characters in page copy (not code comments or licence text) is a cheap check.

## 7. Quick checks

- [ ] Every section within its word budget; long lists use a fitting component.
- [ ] Copy self-audit done; one register; no filler verbs or placeholder names.
- [ ] Quotes short, attributed with name and role, supplied not invented.
- [ ] None of the section 5 tells present (or each is justified by the brief).
- [ ] Dash policy applied if it is in force for this project.
