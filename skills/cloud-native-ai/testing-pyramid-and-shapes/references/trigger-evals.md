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
