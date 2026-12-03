# Trigger evals

Last verified 2026-11-27. Starting points for tuning the description, not laws.

Should trigger:
1. "Our CI fails about one run in ten on a port-in-use error, but never locally." -> `ci-test-reliability`
2. "Tests pass alone but fail with `--shard` and four workers; they share a temp folder." -> `ci-test-reliability`
3. "Should I add `retry: 3` to the Vitest config so the build goes green?" -> `ci-test-reliability`

Near-misses:
1. "Which tests should I write for this new service: unit, integration or end to end?" -> `testing-pyramid-and-shapes`
2. "Playwright test needs traces and a retry policy for a flaky locator." -> `playwright-qa-orchestrator`
3. "Two requests update the same order row at once and one write is lost." -> `write-integrity-fix`

---

## Merged from `testing-pyramid-and-shapes` (2026-12-03)

# Trigger evals — testing-pyramid-and-shapes

Should trigger (expected skill: `testing-pyramid-and-shapes`):
1. "Our CI takes 50 minutes and half of it is browser tests. How should we rebalance?"
2. "Is this check a unit test or an integration test, and where should it live?"
3. "We have 12 microservices. Pyramid, trophy or honeycomb?"
4. "The AI wrote this endpoint and also reviewed it. What tests do we need before we trust it, and how do we test without a real database?"

Near misses (expected skill in brackets):
1. "Write tests for our payment webhook against a real database." [`integration-tests`]
2. "Tests pass locally but fail randomly on CI workers." [`ci-test-reliability`]
3. "Add a Playwright test for the login page." [`playwright-qa-orchestrator`]

Last verified 2026-11-27 (reasoned against the description; not run on a host).

---

## Merged from `test-collaboration` (2026-12-03)

# Trigger evals: test-collaboration

Authored as a held-out set; not yet run through a scored trigger eval.

## Should trigger
1. "Which tests protect the refund-limit rule? I can't tell what covers it." Expected: this skill.
2. "How do I close this bug so it can't come back, with a regression guard?" Expected: this skill.
3. "Our client and server both need to test against the same API contract without copying fields." Expected: this skill.

## Near-miss (should not trigger)
1. "Should this check be a unit test or an end-to-end test?" Expected: `testing-pyramid-and-shapes`.
2. "Add tests on checkout and payment webhooks against a real database." Expected: `integration-tests`.
3. "After changing module A, which downstream modules' tests must run?" Expected: `module-regression`.
4. "How do I write the OpenAPI spec and validate it in CI?" Expected: `arc42-api-contracts-architecture`.

---

## Merged from `module-regression` (2026-12-03)

# Trigger evals: module-regression

Authored as a held-out set; not yet run through a scored trigger eval.

## Should trigger
1. "I changed the billing module and the invoicing module broke. How do I stop that happening?" Expected: this skill.
2. "Which tests should I run after this change in our monorepo?" Expected: this skill.
3. "Organise our acceptance commands by dependency so changes run their consumers." Expected: this skill.

## Near-miss (should not trigger)
1. "Do we have too many end-to-end tests compared with unit tests?" Expected: `testing-pyramid-and-shapes`.
2. "Our CI tests pass locally but fail intermittently in parallel shards." Expected: `ci-test-reliability`.
3. "Which tests protect this business rule, and how do we close this bug with a regression test?" Expected: `test-collaboration`.
4. "Add tests on signup and checkout that must never break." Expected: `integration-tests`.
