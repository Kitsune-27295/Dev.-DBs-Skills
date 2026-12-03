# Sources and evals, wave 2: material specs, anti-pattern catalogue, calibration, reviewer contract

Retrieved 2026-12-02 from local archives (not re-verified online). This file belongs to `frontend-design-craft` and is read together with [sources.md](sources.md) (wave 1 attribution, which stays the owner of the licence statements) and [trigger-evals.md](trigger-evals.md). Every sentence in the new references was written fresh; no code and no verbatim passages of either repository are reproduced. Numbers are restated as the tool's defaults, not as standards.

## Attribution

- **Hallmark** (MIT, "Copyright (c) 2026 Hallmark contributors"; the repository location appears in one of its scripts as github.com/Nutlope/hallmark), skill `skills/hallmark/`.
- **Impeccable** (Apache License 2.0, "Copyright 2025 Paul Bakaus"; repository `pbakaus/impeccable`, package v4.13.0, engine 0.1.34). Derived ideas, thresholds and decision rules, changed and reorganised for tool-agnostic use; the Apache-2.0 notice applies to the derived material and is carried here.

## Per-file contribution

| New reference | Files read | Taken | Not taken |
|---|---|---|---|
| [theme-material-contract.md](theme-material-contract.md) | Hallmark `themes/README.md` (full), `coral.md`, `newsprint.md`, `terminal.md`, `scripts/theme.mjs` (the validate function) | skeleton, token groups, the validation checklist, failure patterns | the CLI, scaffold generator, the picture-compositing script, the catalogue as product |
| [photo-treatment-and-material-archetypes.md](photo-treatment-and-material-archetypes.md) | `themes/index.json` (all 50 headers), `references/imagery.md`, `scripts/theme.mjs` (treatment and dial mapping), one generated `base.css` | treatment grammar and CSS mapping, material-to-treatment table, 12 archetypes condensed from 50 | the 50 theme bodies, the reference pictures, the photo library and its script, texture recipes |
| [material-donts-and-accent-budget.md](material-donts-and-accent-budget.md) | Hallmark `arcade`, `coral`, `darkroom`, `newsprint`, `terminal`, `halftone`, `solstice`, `sport`, `vellum` | the do-nots as testable rules, accent-budget patterns, the colourways and dials | the build hints and token blocks, the other 41 themes |
| [ui-antipattern-catalogue.md](ui-antipattern-catalogue.md) | Impeccable `crates/live/assets/antipatterns.json` (all 62), `crates/foundation/src/registry.rs`, `constants.rs`, `rules/text.rs`, `rules/types.rs`; in `crates/core/src`: `checks/rules.rs`, `text_rules.rs`, `measures.rs`, `html_patterns.rs`, `css_scan.rs` (selected rules), `browser/quality.rs`, `page_checks.rs`, `driver.rs`, `painted.rs`; `crates/detect/src/regex_matchers.rs` | id, scope, tag, threshold and exemption per rule; the immediate tier; reporting and engine rules; fix directions | the Rust code, the wasm bundle, the browser-engine plumbing; the long tail of exemptions in `element_checks.rs`, `text_layers.rs`, `visual.rs`, `design_system.rs` (about 119,000 lines were not read end to end: constants and the named rules only) |
| [detector-calibration-and-triage.md](detector-calibration-and-triage.md) | `tests/oracle/DELTAS.md` (7,604 lines: opening, the tight-leading, motion, tracking, all-caps, justified, glow, contrast, painted-gate and heading-rhythm entries, the corpus ratchet sections of runs 16, 20 and 28, and the layout-transition retirement, with searches over the rest), `skill/reference/hooks.md` (full), `docs/CLI-CONTRACT.md` (usage and flags, hook constants), `CLAUDE.md` (rule-change section), `crates/browser/src/validity.rs`, `consent.rs`, `overlays.rs` (headers) | the judging protocol, decision table, ratchet method, edit-time ladder, triage order, exit codes, scan hygiene | harness install matrices, account, telemetry and live-mode material, the golden-file mechanics |
| [fresh-eyes-review-contract.md](fresh-eyes-review-contract.md) | Impeccable `skill/agents/impeccable-finish-reviewer.md` and `impeccable-motion-reviewer.md` (full) | evidence-first rule, checks, derived dispositions, verdict pass, five motion failure shapes | the file layout under `.impeccable`, the comparison tool's flags, harness-specific agent frontmatter |

## Source versus ledger (where the source won)

1. The ledger said the antipattern JSON lists six overused fonts; the **registry constants list sixteen** (the JSON description names only six), so the catalogue uses sixteen.
2. `flat-type-hierarchy` is **advisory when weight separates** headings from body (200 heavier for 80% of headings); the ledger only noted the numbers.
3. `content-hidden-at-rest` has exact thresholds (200 characters, 150 hidden, over 30%); the ledger said "a large share".
4. `tight-leading` carries five exemptions (display type from 24px, lead text 20-23px up to 3 lines at 1.15 or more, caps labels at 1.0 or more, bold titles of two lines or fewer, heading context); the ledger listed three.
5. `marquee` is a `<marquee>` element or an infinite sideways-translating animation; the ledger's "track depth <= 4" belongs to the text-occlusion rule's ticker recognition.
6. The motion reviewer's dispositions are `ship`, `fix`, `recapture`; only the finish reviewer also uses `rebuild`. The ledger gave one four-word vocabulary for both.
7. Theme keyword count: the authoring README says 10 to 25; the shipped validator only refuses fewer than 8.
8. The ledger said the comparison tool's gate defaults to 0.75; in the source the threshold has no default (0.75 is the usage example) and the build-state gates are 0.72 (hero), 0.65 (responsive) and 0.4 (plate). Stated in `frontend-design-craft` as taste defaults.
9. The antipattern JSON in this archive has 62 rules and no `layout-transition`; a decision entry in `DELTAS.md` says the registry counted 59 rules after that retirement; the two counts were not reconciled (the entry may predate later additions). The catalogue follows the JSON and the registry source, which agree on 62.

## Reading limits

Scripts were not run. Calibration figures (percentages, counts of sites, thresholds) are the repository's own records and were not re-measured. The 48-case eval design was read from its builder and runner scripts; no results are recorded in the repository.

## Pointer rows for SKILL.md (added to the Deep references list of SKILL.md on 2026-12-02)

Add one row per file to the SKILL.md `Deep references` list as an ordinary Markdown link to the file under `references/` followed by the read-when text (written here without link syntax because a link from this folder must stay inside `references/`):

- FILE `references/theme-material-contract.md` (link text: theme-material-contract.md): read when writing, extending or auditing a reusable theme, preset or material spec (skeleton, validation checklist, failure patterns).
- FILE `references/photo-treatment-and-material-archetypes.md` (link text: photo-treatment-and-material-archetypes.md): read when choosing one treatment for every photograph, or picking a starting material from a prompt (treatment grammar, 12 archetypes).
- FILE `references/material-donts-and-accent-budget.md` (link text: material-donts-and-accent-budget.md): read when writing a material's do-nots, budgeting an accent, or choosing a colourway or dial.
- FILE `references/ui-antipattern-catalogue.md` (link text: ui-antipattern-catalogue.md): read when running or interpreting a design detector or slop review: 62 rules with thresholds, severity and the edit-time tier.
- FILE `references/detector-calibration-and-triage.md` (link text: detector-calibration-and-triage.md): read when tuning a rule's severity, wiring an after-edit check, or deciding how to treat a finding (fix, narrowest waiver, leave).
- FILE `references/fresh-eyes-review-contract.md` (link text: fresh-eyes-review-contract.md): read when briefing, running or acting on a read-only finish or motion reviewer.

## Trigger evals (append to trigger-evals.md under the wave-2 heading)

Should trigger (`frontend-design-craft`):

1. "Our detector fires on every uppercase eyebrow and every glow. Which findings should block an edit and which should be advisory, and how do we decide?" Read `detector-calibration-and-triage.md` and `ui-antipattern-catalogue.md`.
2. "Write a reusable visual theme for our design system: tokens, type, surfaces, controls, do-nots. Photos need one consistent treatment." Read `theme-material-contract.md` and `photo-treatment-and-material-archetypes.md`.
3. "Brief a fresh-context reviewer to judge the finished page and the motion, with a verdict it cannot soften." Read `fresh-eyes-review-contract.md`.

Near-misses:

1. "Is this page WCAG 2.2 AA conformant, and what does axe say?" Expected `frontend-design-craft` (conformance), not this skill's catalogue.
2. "Tune a Playwright suite so the visual checks stop being flaky in CI." Expected `playwright-qa-orchestrator`.
3. "Review this pull request for bugs." Expected `code-review`, not the design reviewer contract.
