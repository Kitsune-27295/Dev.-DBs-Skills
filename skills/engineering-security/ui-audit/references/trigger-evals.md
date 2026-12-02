# Trigger evals: ui-audit

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 10/10 (train 6/6, validation 4/4); should-not-trigger 4/4 (train 2/2, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27. Prompts are starting points, not a scored run.

## A11y mode

Should trigger (`ui-audit`, A11y mode):
1. "Check our checkout flow against WCAG 2.2 AA before Friday's release and give me a report."
2. "Lighthouse says 100 for accessibility but a colleague cannot tab into the date picker. What is going on?"
3. "Triage this axe JSON: 40 violations, 12 'incomplete'. Which are real?"

Near-miss (other skill):
1. "Add Playwright tests for the login page and heal the flaky ones." Expected: `playwright-qa-orchestrator`.
2. "Our form accepts any value if JavaScript is off." Expected: `never-trust-the-client`.

## Worst-case data mode

Should trigger (`ui-audit`, worst-case data mode):
1. "Before release, try this user list with a 90-character name, an empty list and 5,000 rows and tell me what breaks."
2. "Does the card layout survive a really long e-mail address or an Arabic name at 320 px?"
3. "Check how the dashboard looks when the API returns null for the score and the request is slow."

Near-miss (other skill):
1. "Add a committed Playwright test for the checkout flow." Expected: `playwright-qa-orchestrator`.
2. "The score shows 0 but the database has null; find where it turns into 0." Expected: `cross-layer-value-trace`.

## Near-misses between the two modes (pick the mode, still `ui-audit`)

1. "Does the table still lay out at 320 px with a 90-character name, and is it WCAG reflow-conformant?" Run worst-case data mode for the layout breaks, then A11y mode for the reflow criterion; report the two parts separately.
2. "Lighthouse is green, but the page scrolls sideways at 200% zoom with long German labels." Start in worst-case data mode (long values at 200%); switch to A11y mode only if the user wants a conformance finding for 1.4.4 or 1.4.10.
3. "Audit this page for WCAG 2.2 conformance: contrast, focus order, target size." A11y mode only; no hostile data needed.
4. "Which fields on this screen overflow when the name is huge or the list is empty?" Worst-case data mode only; no conformance claim.

## Added with the 2026-12-01 merge (ticket 71)

1. "Pull our colors and spacing out of this app into tokens and score the UI; it looks like a template." Expected: `ui-audit`, design-system pass.
2. "Audit the iOS and Android screens for names and roles, and tell me the matching web attributes." Expected: `ui-audit`, platform attribute mapping.
3. "Do we meet the 2.2 target-size and focus-appearance criteria?" Expected: `ui-audit`, A11y mode (2.5.8 AA; 2.4.13 only as AAA).

## Added with wave 2 (2026-12-02): lenses and planted-defect eval

1. "Squint at this screenshot and the gray and notan versions: is the hierarchy still clear, and where is the visual weight?" Expected: `ui-audit`, review lenses (report only, no fixes).
2. "Plant a few known defects (a 4 px shift, one off-scale gap, a different radius) in our clean pages and see whether our reviewer catches them, with clean controls for false positives." Expected: `ui-audit`, planted-defect eval.
3. Near-miss: "Make this page bolder and fix the spacing." Expected: `frontend-design-craft` (a build or refine ask, not a read-only audit).
