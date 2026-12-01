# Trigger evals: ui-audit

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
