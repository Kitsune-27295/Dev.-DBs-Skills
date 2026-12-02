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
