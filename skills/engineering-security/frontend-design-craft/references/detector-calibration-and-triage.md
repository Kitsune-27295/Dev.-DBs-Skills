# Detector calibration, edit-time ladder and triage

Read when you build, tune or adopt a design linter or review checklist, when deciding whether a rule should be a failure, an advisory or retired, when a finding looks wrong, or when wiring an after-edit check. The rules and thresholds being calibrated are in [ui-antipattern-catalogue.md](ui-antipattern-catalogue.md); the floor they serve is [floor-and-gates.md](floor-and-gates.md). A detector result is defect evidence, never proof of quality ([critique-and-polish.md](critique-and-polish.md)). Figures below are the calibration record of one detector and are taste defaults for yours.

## 1. The calibration protocol (how a rule earns its severity)

A rule can be right about the pattern and wrong about the harm. The method that kept the 62-rule set honest:

1. **Corpus.** Scan a fixed set of real sites (hundreds of captures, desktop and phone width, in cohorts, re-run after every change). Never calibrate on the pages you wrote the rule against.
2. **Sample per rule.** Take representatives of each rule's findings, clustered by site and pattern so one noisy site does not dominate (a cluster inherits the label of its representatives).
3. **Two independent judges** (people or models) label each representative: is the pattern present, and is it harmful? Labels: **confirmed-harmful**, **real-harmless**, **pattern-absent** (the rule fired on something that is not the pattern), **disputed**, **unjudged**.
4. **Decide per rule** from the labels, then change the rule and replay (section 3).

| Judged result | Decision | Recorded example |
|---|---|---|
| Pattern real, almost never harmful | **advisory**: still detected and listed, never counted, never in the exit code | `bounce-easing` 160 findings on 13 sites, harm 0%; `layout-transition` 1,435 findings, harm 9% |
| Zero harm on later cohorts | **retire**: remove the rule (ids stay parseable in ignore lists) | `layout-transition` after two more cohorts of 35 and 38 representatives, all harmless; `image-hover-transform` (a convention) |
| Harm in one shape only | **narrow**: carve out the harmless shape, keep the rest | tight-leading carve-outs (display type, lead text, single-line text, hidden text, heading context); `justified-text` limited to narrow columns |
| Every hit harmless, threshold at the edge | **move the threshold** to just past the harmless population | `all-caps-body`: 109 findings, all labels, the longest at 71 chars, so the floor is 80; `extreme-negative-tracking`: -0.05em is a common utility, so the floor is -0.07em (-0.09em at 40px and up); `dark-glow`: every visible glow scored >= 3.0px of light within 1.8x its element, every invisible one <= 2.1 or >= 2.2x (an indicator light); radial glow: harmless washes carried 0.05-0.14 alpha and <= 1.23 contrast, the harmful one 0.16 and 1.33 |
| Pattern right, size just under the bar | **advisory band** | contrast within 0.3 of 4.5:1 (4.2-4.5) or 0.2 of 3:1 (2.8-3.0), printed value decides; bold display text at 700+ above about 36px keeps failing |
| Hits concentrated in a script or role | **exempt by role, not by tag** | 947 `justified-text` hits on four CJK sites: skip CJK, Thai and Arabic, fire only at <= 45 chars per line; a heading's text sits in a child link as often as in the heading, so the test is an ancestor and ARIA-role test, not a tag test |
| Reports on what no visitor sees | **gate on painted** | text in closed menus, parked slides, `display: none`, under covering layers or at opacity <= 0.02 is out of scope |

Principles that fall out: report once per page per cause ("and N more"); give near-miss values an advisory band rather than a cliff; exempt by what the element does (label, lead text, badge, mockup, indicator), never by its tag; let one rule own a cause (a vanishing-ink `low-contrast` owns the size findings on that element); keep a hard-offset shadow, grid or serif italic reviewable but waivable by a declared material.

## 2. Applying it without a corpus

Pull 20-30 hits per rule from real pages (yours, a competitor's, a published sample), label each as above, and compute the harmless share. As a starting point of your own (the source records decisions, not a percentage rule): nearly all harmless and none confirmed-harmful, make it advisory; zero harm on two cohorts, drop it. A threshold that sits inside the harmless population moves past it. Write the decision down with the numbers, so the next person can reverse it with new evidence rather than taste.

## 3. Ratchet: changing a rule safely

1. Write or extend a fixture for the rule with two columns, **should flag** and **should pass**, unique headings and explicit pixel sizes, before touching the check.
2. Replay the corpus with the old and new rule. Record, per rule: base count, removed, added, **violations**, and removals by label.
3. A **violation** is a removal that was judged confirmed-harmful. Before calling it a regression check whether it is a duplicate whose twin still reports, or the same finding re-reported with a new snippet (a renamed finding is not a loss). Every other removal must be pattern-absent, real-harmless or unjudged.
4. Open the crops of removed findings and confirm they show nothing of the finding at rest; explain every addition; list severity moves; review every changed golden finding by finding.
5. Record known limits at merge (what a file scan cannot see, what a family name does not reveal about a loaded face) so the next change starts from them.
6. Cost: a text or static-HTML rule runs on every edit. Measure the rule before and after in milliseconds (mean and p95) and prefer one regex over many, a property-gated check over a per-element walk. A check that needs layout or pixels belongs in the browser pass, not the edit hook.

## 4. The edit-time ladder

| Step | Rule |
|---|---|
| Tiers | the per-edit pass shows only the **immediate tier** (12 rules: broken output, contrast and legibility, gradient text, glow, design-system drift); everything else waits for **one deep pass** at the end of the session, over every UI file touched, deduplicated against what the per-edit pass already said. A session with nothing left stops silently |
| Output limits | at most 5 findings, 8,000 characters, files up to 131,072 bytes per scan; the deep pass reads at most about 20 touched files; advisory rules are excluded unless asked for |
| What it scans | `.tsx .jsx .html .htm .vue .svelte .astro .css .scss .sass .less`, and plain `.ts` and `.js` in a project with a product or design context file, quietly unless something fires; a template stack (Blade, Twig, ERB, Handlebars) must be declared by extension |
| What it skips | `.env`, `.git`, `*.pem`, `id_rsa`, files named secret or credential; generated and minified output, `node_modules`, `dist`, `build`, `.next`, lockfiles |
| Posture | it never blocks an edit; it emits a reminder after the edit. It runs unsandboxed with the agent's environment and network access: never describe it as sandboxed. A downloaded engine is verified against pinned checksums before first run |
| No hook available | run the detector once at the end and say so; a hook-less harness gets the same rules by hand from the catalogue |

### Triage of one finding

1. **Real problem: fix it.** Never add an ignore to push a write through.
2. **Confident false positive or sanctioned exception** (an intentional demo or fixture, documentation of bad design, domain-literal motion such as a bouncing ball, a choice the user already confirmed): record the **narrowest** ignore and disclose it. The reason is `"<who decided>: <evidence>"`; write "user confirmed" only when the user did.
3. **Unsure: leave it standing** and say why in one line; ask only when you genuinely cannot decide.

Narrowest first: (a) rule plus value (a specific face for `overused-font`, a specific animation for `bounce-easing`; never a whole-rule ignore for a single value); (b) one rule in one file (`value "*"` with a file glob; a bare `"*"` without a file is refused); (c) a whole file, only when it is out of review scope (fixture, generated artifact, deliberate slop demo), and only with the user's say-so because it silences rules not yet written; (d) a whole rule project-wide, only when the user asks. A waiver that must travel with one exported file may be an inline comment (`disable` for the file, `disable-line` or `disable-next-line` for one line, any comment syntax, optional reason after a colon or two hyphens); config ignores are preferred because they live in one reviewable place. Run the unused-ignore report now and then: a waiver that waives nothing is clutter.

### CLI facts worth knowing

Exit **0** scan completed with no primary findings (advisories may be listed); **1** a requested target could not be scanned (a failed scan never reads clean); **2** findings. Useful flags: scope to `type` or `layout`, a viewport (a phone-width pass), JSON, GitHub annotations, SARIF, list the catalogue, hide advisories, bypass project config for a raw run, scan the changed files only, attach to a running Chromium-based app by DevTools port. File scans run pattern rules only; contrast, `tiny-text`, line breaks and geometry need a rendered scan; static HTML resolves one environment (screen, light scheme, 1280 x 800) and one state. CI recipe: write SARIF and treat exit 2 as findings, not a crash (`... --sarif > out.sarif || test $? -eq 2`), upload with a category, grant the security-events write permission.

## 5. Scan hygiene: refuse to describe the wrong page

A clean result must describe the real site. Refuse to report on a bot-challenge page, a WAF block page, an HTTP error page or a page that is only a consent wall: header and status signals stand alone, titles and markers count only on a small page (under about 3,000 visible characters), and a known challenge sheet counts on any page. A consent wall is a known manager holding at least 100 characters with fewer than 20 visible characters, no form control and no image of 10,000 px2 or more outside it. Before the scan, hide known consent banners by vendor-specific selectors only (never a generic word such as "cookie" or "banner"), recognise a site's own cookie notice by what it does (a fixed or covering layer naming cookies and offering a choice), never click, set a cookie or record a consent choice, and also set aside product tours, site-builder badges, preloaders and splash intros, reporting that you did.
