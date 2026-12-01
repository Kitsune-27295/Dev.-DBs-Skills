# Trigger evals — playwright-qa-orchestrator

Should trigger (expected skill: `playwright-qa-orchestrator`):
1. "Test the new checkout flow in the browser and tell me if it works."
2. "Three Playwright tests started failing after the redesign. Figure out why and fix them."
3. "Set up an end-to-end suite for this app; use the Playwright agents if they are available."

4. "Give me a SHIP or NO-SHIP call on this PR after checking it at phone, tablet and desktop widths." 
5. "Our end-to-end tests have page objects in one spot, traces upload in CI, and we want a plan for the flaky ones."

Near misses (expected skill in brackets):
1. "Our tests fail only on CI when two jobs share a port." [`ci-test-reliability`]
2. "Write route-level tests for the payment webhook against a real database." [`integration-tests`]
3. "Audit this page for WCAG contrast and keyboard order." [`ui-audit`]

Last verified 2026-11-27 (reasoned against the description; not run on a host).
