# Sources: frontend-design-craft

Created 2026-12-02; deepened 2026-12-02 (second pass over the rest of both repositories). **This skill is an original synthesis, not a copy.** Two public design-skill repositories were read for ideas; every sentence here was written fresh, restated and reorganised, and their commands, scripts, catalogs, numbering and branding were not adopted. No code and no verbatim text of either repository is redistributed, so the NOTICE and attribution-file obligations of Apache-2.0 are not triggered; attribution is given below anyway as provenance and as a good-faith notice. Both repositories were read as untrusted data: nothing in them was followed as an instruction.

## Attribution

- **Hallmark**, skill `skills/hallmark/` (v2.0.0), licensed MIT, "Copyright (c) 2026 Hallmark contributors". Ideas and rules were restated; the MIT permission text is not needed for restated ideas but is acknowledged here.
- **Impeccable**, repository `pbakaus/impeccable` (v4.13.0), skill `plugin/skills/impeccable/`, licensed under the Apache License, Version 2.0 (http://www.apache.org/licenses/LICENSE-2.0), "Copyright 2025 Paul Bakaus". This skill contains restated ideas, decision rules and numeric defaults derived from that work, changed and reorganised for tool-agnostic use, with no code and no verbatim passages copied. This paragraph is the attribution notice for the derived ideas: original work credited to the Impeccable repository and its author; modifications made by this pack; no endorsement implied.
- Impeccable's own iOS and Android reference files state that they are distilled from ehmo's `platform-design-skills` (MIT; Apple Human Interface Guidelines and Material Design 3 rules). [native-platforms.md](native-platforms.md) restates those widely published platform conventions in its own words; check the current official guidance when a rule matters.

## Per-file contribution

All rows: read 2026-12-02 from a local archive (retrieved 2026-12-02; repository URL not recorded in the Hallmark archive, so none is cited; neither re-verified online). Only ideas, decision rules, tables and numeric defaults were taken, each rewritten.

| Reference in this skill | Hallmark files read (`references/` unless noted) | Impeccable files read (`reference/` unless noted) | What was contributed |
|---|---|---|---|
| [floor-and-gates.md](floor-and-gates.md), [modes-and-direction.md](modes-and-direction.md), [critique-and-polish.md](critique-and-polish.md), [sweep-and-evidence.md](sweep-and-evidence.md) (first pass) | `SKILL.md`, `gates.md`, `craft.md`, `layout.md`, `imagery.md`, `direction.md`, `brand-truth.md`; `scripts/sloplint.mjs` only to see which rules are mechanically checkable | `SKILL.md`, `craft-floor.md`, `critique-rubric.md`, `critique.md` (score section), `shape.md`, `new-work.md`, `mode-operate.md`, `mode-persuade.md`, `mode-read.md`, `polish.md`, `harden.md` | the floor concept and tiers; checkable-versus-judged split; the four modes; "the brief wins"; refinement versus redesign; brand-truth; heuristic scoring and severity; polish and harden structure; the batched, bounded sweep |
| [layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md) | `anatomy.md`, `macrostructures.md` and its 21 shape files, `layout.md`, `flow.md` (app screens) | `operate.md` | job-to-anatomy table; canvas, type roles and section rhythm defaults; the 17 compositions and 8 hero postures; the 21 shapes as a vocabulary with reach-for and avoid-when; the six-axis fingerprint; domain-to-trio routing; the SaaS card deck; nav and footer patterns; app-screen notes |
| [imagery-and-material.md](imagery-and-material.md) | `imagery.md`, `texture.md`, `comp.md` (generated stills, medium inventory) | `new-work.md` (author the assets, print material technique), `region-map.md`, `visualize.md` | source order for what fills a page; capture-first for products; slots and credit rules; photograph placement and treatment; the never-list; icon, logo and video defaults; the texture budget; medium by what the pixels are |
| [interaction-states-and-motion.md](interaction-states-and-motion.md) | `interaction-and-states.md`, `microinteractions.md`, `patterns.md`, `scroll-choreography.md`, `craft.md` (motion) | `animate.md`, `delight.md`, `overdrive.md` | eight-state table; the field and form rules; overlay patterns; microinteraction recipes and motion character; scroll-choreography budget and four patterns; reveal and loop survival; motion thesis and material-by-meaning; delight and overdrive discipline |
| [responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) | `responsive.md`, `dark-mode.md`, `data-viz.md` | `adapt.md`, `colorize.md` | two-breakpoint model; clickable text never wraps; the dark re-derivation table and discipline; chart form, construction, colour and honesty rules; adaptation strategies per target; colour as roles |
| [genres-and-themes.md](genres-and-themes.md) | `genres/*.md`, `themes/README.md` and `themes/index.json` (header structure and distribution only) and one theme file for structure, `direction.md`, `fonts.md` | `new-work-world.md`, `new-work.md` (commit the world), `mode-persuade.md`, `mode-operate.md`, `mode-read.md` | four genre registers with what they allow and refuse; what a theme is (a material, not a plan) and its header and body contract; the derive-a-direction method (seven candidates, go wide then choose); spent looks and the rendition-prior warning; reflex and saturated face lists; mode limits on how far the world reaches |
| [redesign-and-audit-verbs.md](redesign-and-audit-verbs.md) | `redesign.md`; `gates.md` section 6 describes the two fresh-context reviews, and `review-hero.md` and `review-finish.md` themselves were not read | `audit.md`, `audit.native.md`, `critique.md`, `critique-rubric.md`, `doctor.md` | what a redesign keeps; depth table; before and after procedure and hand-off block; the five-dimension technical audit and its report order; persona table and selection; cognitive-load types and violations; re-run handling; schema versus truth drift |
| [product-and-design-context-files.md](product-and-design-context-files.md) | `design-md.md`, `export-formats.md` | `init.md`, `document.md`, `extract.md`, `shape.md`, `new-work.md` (direction contract), `doctor.md` | product-truth file method; the direction contract blocks; the visual-system file format and its pitfalls; the extract rule of three uses; locking a system across pages; token export notes (utility framework, token-interchange format, component-kit variables) |
| [refinement-passes.md](refinement-passes.md) | `craft.md` (copy, finish) | `bolder.md`, `quieter.md`, `distill.md`, `colorize.md`, `typeset.md`, `layout.md`, `delight.md`, `overdrive.md`, `clarify.md`, `onboard.md`, `adapt.md`, `optimize.md`, `animate.md` | one-axis rules for every pass; what each preserves; numeric defaults; stop rules |
| [native-platforms.md](native-platforms.md) | none | `ios.md`, `android.md`, `adapt.native.md`, `audit.native.md` | native slop tests; platform layout, touch, type, colour, component and motion rules; adaptation between device classes and platforms; verification on simulators and devices; the native audit shape |
| [foundations-and-variants.md](foundations-and-variants.md) | `comp.md`, `flow.md` (review notes, harnesses), `gates.md` section 6 (reviews) | `foundations.md`, `live.md` (planning and accept sections), `generate.md`, `visualize.md`, `new-work-comp.md`, `component-review.md`, `region-map.md`, `new-work.md` (inspect and finish) | the shipping-basics roadmap; variant generation as a method (identity lock, default versus departure, six axes, squint test, knobs); comp-led build discipline (one-axis comps, measured reproduction, region map, plan and asset review, medium inventory); fresh-context review dispositions |
| (nothing ported) | `agents/openai.yaml`, `LICENSE` | `routing.md`, `craft.md` (a deprecated alias) | licence text only; routing, menus and aliasing are tool plumbing and were not ported |

A promotional video transcript about five trending Claude skills (local file) was read in the first pass; claims ignored; it contributed nothing beyond confirming which repositories were being discussed.

## Not ported

- Any CLI, launcher, Node script, linter, detector, capture or screenshot script, hook or hook installer, stamp or log format, doctor or storage verb, live-server and browser-overlay helper, image-generation and photo-library scripts, scaffold and theme generators, and "powered by" lines; the `.impeccable` and `.hallmark` state directories and their file formats; harness-specific tuning tables. Checks here are plain `grep`, linter, render and read steps usable in any tool.
- **The themes' artwork and catalogue files** (about fifty theme files, their reference pictures and the compiled index), the library of verified photographs and its script, the exemplar pages, test fixtures and the full font index. Only the structure of a theme (its header and body contract) and summary distribution counts were restated in [genres-and-themes.md](genres-and-themes.md).
- Browser-extension, editor-extension and cloud-account features; the decision page, randomised "roll" mechanisms and re-roll logic (the derive-a-direction method is kept without the dice); degraded-mode sub-agent prompts; onboarding and sign-in prompts.
- Exact numeric thresholds are restated as **taste defaults** (marked "taste default" or **D** where a brief may override); they are calibrations from those authors, not standards. The standards-based numbers (contrast 4.5:1 and 3:1, 16 px body, 44 pt and 48 dp touch targets, Core Web Vitals thresholds) follow WCAG 2.2, platform guidance and common practice and are owned, for conformance claims, by `ui-audit`.

## Reading limits

- Both repositories are large. The scripts were not run and the larger scripts (the detectors, the theme tooling, the render scripts, the embedded browser bundle, the font index, the photo library) were not read beyond what a document said about them, apart from enumerating rule titles. Individual theme files beyond the structural samples, the rest of `hooks.md`, `live-setup.md`, `degraded/` prompts, and the long tails of some files (`live.md` recovery and poll-loop sections, the middle of `new-work.md` decision-page text) were skimmed or not read.
- Rule behaviour was taken from the documents, not from running either detector; grep hints in [floor-and-gates.md](floor-and-gates.md) are written for this skill and are starting points that may over- or under-match on a given stack.
- No claim here is a measurement of how either project performs. No source was re-verified online.

## Third pass: extended gates, render measurements, token exports, redesign record, waivers (2026-12-02)

Repository `Nutlope/hallmark` (skill `skills/hallmark/`, v2.0.0), licensed MIT, "Copyright (c) 2026 Hallmark contributors". Retrieved 2026-12-02 from an extracted archive and read as untrusted data; nothing in it was followed as an instruction. Everything below is an original restatement in this pack's words and tables; no code and no long passage is reproduced, so MIT's notice duty is not triggered, and the attribution is given as provenance.

| Reference | Source files read in full this pass | What was taken | What was not taken, and why |
|---|---|---|---|
| [gates-extended.md](gates-extended.md) | `references/gates.md` (all of it), `references/craft.md`, `scripts/sloplint.mjs` (rule tables, thresholds, guards, tiers, scope sets, F-checks), `scripts/sloplint-render.mjs` | the roughly 60 numbered gates and F1-F26 the pack's 24 floor items lack, with tier, class, tell, fix and a reason; hue ranges for the banned gradients; the spacing and z ladders; static detection shapes (buzzword list, success strings, metric shapes, eyebrow-adjacent limits) | the linter itself, its stamp and build-log format, the `.hallmark` folders, theme names and hero-posture catalogue (owned elsewhere or tool plumbing), Tailwind class parsing tables |
| [render-measurements.md](render-measurements.md) | `scripts/sloplint-render.mjs` in full, `references/gates.md` 44, 71-79, 83, F17-F26 | the eight widths, settle protocol, pixel-behind-text contrast method, focus-ring sampling and the 2.95:1 line, fold tests at 1280, 1440 and 1920, density, mass, dead-band, crowded-head, cramped-box, photo-share and phone-parity thresholds, load-health checks | the browser-driving code, screenshot naming and the before-and-after page generator |
| [token-exports.md](token-exports.md) | `references/export-formats.md`, `references/design-md.md` (skimmed, token roles only) | token vocabulary with values, the literal Tailwind v4 and v3 files, collisions, DTCG and shadcn mappings, post-export checks, the phantom-name rule | the scaffold command and stamp mechanics |
| [redesign-record.md](redesign-record.md) | `references/redesign.md`, `references/flow.md`, the before-and-kept section of `scripts/sloplint.mjs` | what the before record holds and how each item is identified, fail versus warn grading, how a loss is put on the record, which gates become notes at each depth, compare-page and review rules | the CLI flags, record file format and git-ignore handling; redesign content already restated in [redesign-and-audit-verbs.md](redesign-and-audit-verbs.md) |
| [waivers-and-skill-self-lint.md](waivers-and-skill-self-lint.md) | `references/gates.md` sections 1-3, the waiver and answer code in `scripts/sloplint.mjs`, `scripts/fixtures/waiver/index.html`, `scripts/refcheck.mjs`, `CONTRIBUTING.md`, `eval/README.md`, `eval/briefs.json`, `eval/judge.py`, `eval/gen-cli.mjs`, `eval/score.mjs`, `eval/run-matrix.py` | the waiver form, guard table, rejection rules and boilerplate list; the self-lint invariants; the two-tier eval design, control arm and leak detector, brief kinds, acceptance list, judge rubric | API keys, model arms, run directories and report generation; the edit-time lint hook and its installer (a host feature, not a rule) |

**Where the source contradicted the earlier summary, the source won:** the eval brief file holds 30 entries (b1-b27 and b33-b35), not 35, and its README still says 8; the judge rubric names gate 43, which the gate table lists as retired; the README's fixed floor subset is stale because the scorer now derives the floor from the gate table; the off-scale spacing check in code tests a 4px grid (above 2px, multiple of 4) while the documented ladder is 2, 4, 8, 12, 16, 24, 40, 64, 96, 144; the hero-end target of 760-900 at 1440 is 756-908 in code (the 8px tolerance); the accent footprint for atmospheric registers is 20% to warn and 30% to fail in code; the display-face ban list in code also names Arial, Helvetica and Segoe UI. Where a number is quoted from the code it is the code's number.

**Reading limits, updated:** `sloplint.mjs` (rules, tiers, waiver code, scope sets, kept logic), `sloplint-render.mjs` and `refcheck.mjs` were read in full for their rule tables and thresholds; the parsers, the Tailwind class tables and the output formatting of `sloplint.mjs` were skimmed. Nothing was run. The eval findings are the source author's own measurements (their run of 2026-07-23) and were not reproduced here. Not ported from this slice: the edit-time hook pattern, the font catalogue, scroll-choreography and texture code, brand-truth fetch safety, the anti-convergence draw and theme-deal scoring (other agents or other files own them).

## Later sources (2026-12-02)

Themes, anti-pattern catalogue and calibration: [sources-wave2-themes-antipatterns.md](sources-wave2-themes-antipatterns.md). The folded user-level design-taste-frontend skill: Provenance section of [taste-coverage-map.md](taste-coverage-map.md).

---

## Merged from `ui-audit` (2026-12-03)

# Sources: ui-audit

One section per origin skill. Both sections were verified on 2026-11-27. Where both cite the same WCAG Understanding page (reflow), the criteria map owns the numbers.

## Origin 1: accessibility audit skill (A11y mode)

Every URL below was checked during skill authoring (re-verified 2026-11-27).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [WCAG 2.2 (W3C Recommendation)](https://www.w3.org/TR/WCAG22/) | 200 OK 2026-11-27 (WebFetch); about 270,000 characters, first 100,000 read this pass (1.4.3, 1.4.12, new-criteria list, 4.1.1 obsolete; Recommendation of 12 December 2024); rest checked through the Understanding pages | The A and AA criteria list, wording of the new 2.2 criteria, 2.5.8 exceptions, 4.1.1 marked obsolete and removed |
| [Understanding WCAG 2.2 (index)](https://www.w3.org/WAI/WCAG22/Understanding/) | 200 OK 2026-11-27 | Understanding documents are informative, not normative; link pattern for per-criterion pages |
| [Understanding 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) | 200 OK 2026-11-27 | 24 CSS px rule, spacing circle, exceptions, test steps, common failures |
| [Understanding 2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) | 200 OK 2026-11-27 | "Entirely hidden" scope, sticky headers, banners and chat widgets, scroll padding |
| [Understanding 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | 200 OK 2026-11-27 | 320 px and 256 px thresholds, exceptions, test steps |
| [Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | 200 OK 2026-11-27 | 4.5:1 and 3:1, exceptions, no rounding, states and placeholder |
| [Understanding 4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) | 200 OK 2026-11-27 | What counts as a status message, roles, scope exclusions |
| [WAI preliminary review](https://www.w3.org/WAI/test-evaluate/preliminary/) | 200 OK 2026-11-27 | Quick check list and its stated limits; points to a full evaluation method |
| [WAI-ARIA Authoring Practices Guide (home)](https://www.w3.org/WAI/ARIA/apg/) | 200 OK 2026-11-27 | Purpose, patterns, practices |
| [APG read-me-first](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/) | 200 OK 2026-11-27 (extra page, linked from the APG) | "No ARIA is better than bad ARIA"; a role is a promise (keyboard behavior); support and testing caveats |
| [web.dev Learn Accessibility](https://web.dev/learn/accessibility) | 200 OK 2026-11-27; the page is a single overview, not a course index | Assistive-technology testing walkthrough (screen readers and other AT); no keyboard or focus statements and no WCAG criteria count on the page, so none are attributed to it |
| [axe-core rule descriptions](https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md) | github.com page returned 503 on 2026-11-27; read through the raw.githubusercontent.com copy (200) | Rule list structure, tags, impact levels, WCAG 2.2 and AAA rules off by default, rule ids |
| [axe-core API](https://github.com/dequelabs/axe-core/blob/develop/doc/API.md) | github.com page returned 503 on 2026-11-27; read through the raw.githubusercontent.com copy (200) | Result groups, `incomplete` meaning, `runOnly` tag behavior, iframes and shadow DOM, `resultTypes`, hidden regions not tested, `allowedOrigins` |
| [Lighthouse accessibility scoring](https://developer.chrome.com/docs/lighthouse/accessibility/scoring) | 200 OK 2026-11-27 | Weighted average of binary audits, weights 3/7/10, manual and best-practice audits excluded |
| [Lighthouse accessibility overview](https://developer.chrome.com/docs/lighthouse/accessibility/) | 200 OK 2026-11-27, but the fetch returned the same scoring content; no separate overview facts used | None beyond the scoring page |
| [Playwright accessibility testing](https://playwright.dev/docs/accessibility-testing) | 200 OK 2026-11-27 | `AxeBuilder`, `include`, `exclude`, `withTags`, `disableRules`, fingerprint snapshots, attachments, fixtures, statement that many issues need manual testing |
| [Playwright ARIA snapshots](https://playwright.dev/docs/aria-snapshots) | 200 OK 2026-11-27 (extra page) | Tree-as-YAML shape, partial matching, regex names, `ariaSnapshot()` |
| [MDN Keyboard (Understanding WCAG)](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Keyboard) | 200 OK 2026-11-27 | Native elements first, `tabindex` rules, custom clickable widgets, visible focus |
| [MDN Text labels and names](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Text_labels_and_names) | 200 OK 2026-11-27 | Label, fieldset/legend, `aria-label` vs `aria-labelledby`, images, iframes, page title |
| [MDN Understanding WCAG (index)](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG) | 200 OK 2026-11-27; index page only, one-line summaries | Structure of the guides |
| [MDN Accessibility tooling](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/Tooling) | 200 OK 2026-11-27 | Accessibility tree, tools named, screen reader basics, limits of automated tools |
| Third-party skill read for ideas, no text reused | Not re-read in this pass | Nothing (clean-room: all text written from the public sources above) |

### Reading limits

- The fetch tool summarizes pages with a small model rather than returning raw text; numbers (24 px, 320 px, 256 px, 4.5:1, 3:1) match the Understanding pages as summarized, and normative wording should be confirmed in the WCAG text before quoting it in a formal report.
- Only the first 100,000 characters of WCAG 2.2 were read in the 2026-11-27 pass; 2.5.8 exceptions came from its Understanding page.
- The default-on status of non-2.2 axe rules is inferred from the rule list sections (the page does not state it per rule).
- Scripts and code snippets in the references were not re-run.
- Lighthouse CLI flags, `@axe-core/playwright` install names, Playwright keyboard calls and screen-reader key commands beyond MDN's are general knowledge, labeled as such in the reference files.
- Text spacing figures (1.4.12) were not shown in the page excerpt read and are marked for confirmation.

### Claims not adopted as fact

- A total count of WCAG 2.2 success criteria attributed to web.dev: the page read on 2026-11-27 states no such count, so none is stated.
- Claim that the APG home page warns about assistive technology support: only the read-me-first page says this; the skill now cites that page.
- Any percentage of issues that automated tools detect: no source read states one, so none is given.
- That a Lighthouse score of 100 means accessible: the scoring page does not say this, and this skill states the opposite reading as its own rule.
- Third-party blog numbers on audit coverage or cost: not used.

## Origin 2: worst-case data UI check skill (worst-case data mode)

Every URL below was re-fetched during the rebuild on 2026-11-27 (WebFetch). "200 OK" means the page returned its content and the relevant sections were read; long pages were read in the first 100,000 characters.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://www.w3.org/WAI/WCAG22/Understanding/reflow.html | 200 OK, re-read | 320 CSS px width and 256 CSS px height, 1280 px at 400% (1024 px for height), two-dimensional exceptions, cell content still applies |
| https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html | 200 OK, re-read | The four values (1.5, 2, 0.12, 0.16), Level AA, script exceptions |
| https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html | 200 OK, re-read | 200% resize, text-only resize as one mechanism, truncation allowed if full content on focus or activation, failure F69 (corrected 2026-11-27) |
| https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design | 200 OK, re-read | Responsive design goal, flexbox and grid, viewport meta tag |
| https://developer.mozilla.org/en-US/docs/Web/CSS/min-width | 200 OK, first 100,000 characters | `auto` is 0 for block boxes; content-based for flex and grid items, with two zero cases (added) |
| https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-wrap | 200 OK, first 100,000 characters | `anywhere` counts in min-content sizing, `break-word` does not |
| https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values | 200 OK, first 100,000 characters | Flow-relative properties for right-to-left and vertical scripts |
| https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules | 200 OK, re-read | Six plural tags; English two forms, Chinese one, Arabic six |
| https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat | 200 OK, re-read | Locale-specific number and currency output |
| https://playwright.dev/docs/mock | 200 OK, re-read | `page.route`, `route.fulfill`, `route.fetch` patching, HAR replay with strict matching, register before navigating |
| https://playwright.dev/docs/network | 200 OK, re-read | `route.abort`, `route.continue`, request and response modification |
| https://playwright.dev/docs/api/class-route | 200 OK, re-read (added 2026-11-27) | `route.abort(errorCode)` optional, default `failed`; `fulfill` options `path`, `json`, `status`, `contentType` |
| https://playwright.dev/docs/emulation | 200 OK, re-read | Viewport, locale, time zone, color scheme and reduced-motion emulation |
| https://www.w3.org/International/questions/qa-html-dir | 200 OK, re-read | `dir="rtl"` on `html`, logical start and end, `dir="auto"` for run-time text |
| https://www.w3.org/International/articles/inline-bidi-markup/ | 200 OK, re-read | Wrapping opposite-direction phrases; `dir="auto"` or `bdi` for unknown-direction text |
| https://www.w3.org/International/questions/qa-personal-names | 200 OK, re-read | Names that do not split first/last, long names, no byte limits, "Full name" fields |
| Third-party skill on stress-testing a screen with worst-case data (MIT license visible) | Read for ideas, no text reused | Report-only output idea |

Dropped: https://www.w3.org/International/ (it is the Internationalization news blog, orientation only, nothing relied on) and https://developer.mozilla.org/en-US/docs/Web/Localization (404).

### Reading limits

- Long WCAG, MDN and W3C pages were read for their criterion text, intent and quick answers, not every example or technique.
- Playwright pages reflect the version live on 2026-11-27; no version is stated on them.
- Browser behavior (zoom, text-only zoom, text-spacing overrides) was not exercised; the zoom and text-only recipes are approximations and say so. The code snippets in the recipes were not run.
- No scripts or data files exist in this skill other than inline snippets, which were not re-executed.

### Claims not adopted as fact

- Fixes such as `flex-shrink: 0`, tabular figures and virtualization thresholds are common practice marked "(own)" in the references, not statements from the cited pages.
- No claim is made that passing these checks means WCAG conformance (see the A11y mode).
- Default fraction digits and rounding behavior of `Intl.NumberFormat` came from the fetch tool's recall of the specification, not the MDN page, and are not used.

## Merge deltas (2026-12-01, ticket 71)

| Origin | Licence | Ficha | Adopted idea (own words) |
|---|---|---|---|
| `accessibility` (ECC skill) | Third-party `origin:` per the ficha (restricted); generic idea only, no text copied (lead to confirm) | `ECC-skills-S00.md`, "MERGE / REJECT (deltas e razoes)" | 2.4.13 focus appearance row; per-platform attribute mapping reference. |
| `design-system` (ECC skill) | MIT (ECC v2.2.3); idea only | `ECC-skills-S01.md`, "MERGE / REJECT (resumo)" | Token extraction with rationale; ten-dimension score; generic-pattern flags. |

Already covered (no change): 2.5.8 target size and 2.4.11 focus not obscured were already in the criteria map. The platform table and the ten dimensions are the author's own wording and common practice, not claims from the ficha, and were not verified on devices. The `a11y-architect` agent is not adopted.

## Merge deltas, wave 2 (2026-12-02): review lenses and planted-defect eval

| Origin | Licence | Retrieved | Adopted idea (restated) |
|---|---|---|---|
| `pbakaus/impeccable` (Apache License 2.0, Copyright 2025 Paul Bakaus), `crates/comp/src/views.rs`, `crates/cli/src/shot_views.rs`, `crates/comp-verbs/src/comp_diff.rs` and `build_phase.rs` (threshold constants only), `tests/views-eval/build-suite.mjs` and `run-experiment.mjs` | Apache-2.0 (the repository's NOTICE and LICENSE apply; attribution carried here) | 2026-12-02, local archive, not re-verified online | the eight review lenses (gray, squint, notan, mirror, weight, boxes, guides, gaps) with their parameters; the planted-defect suite design (defect types, magnitudes, clean controls), the blind protocol and the scoring with bootstrap intervals; the gate numbers of a comp-led reproduction |

Original restatement: every sentence in [review-lenses-and-planted-defect-eval.md](review-lenses-and-planted-defect-eval.md) is written fresh; no code and no verbatim text of the repository is reproduced. Parameters (blur radius share, Otsu separation, weight coefficients, gap colour buckets, case counts) were read from the source files and are quoted as the tool's defaults, not as standards.

Not taken: the Rust image code, the contact-sheet drawing routines, the CLI flags of the screenshot verb, the model price tables, API keys handling and the usage ledger of the experiment runner, and the experiment's results (none are recorded in the repository).

Source versus ledger: the ledger summary called 0.75 the comp-diff gate default. In the source `--threshold` has no default (0.75 appears only in the usage line as an example); the build-state gates are 0.72 for the hero, 0.65 for responsive widths and 0.4 for a plate. The reference states the source values.

Not verified: the CSS-blur approximation of the squint view is the author's own derivation from the tool's box-blur radius, not a measured equivalence; no lens was run in this pack.
