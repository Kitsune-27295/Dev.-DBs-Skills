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
