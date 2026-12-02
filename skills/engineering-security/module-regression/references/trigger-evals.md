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
