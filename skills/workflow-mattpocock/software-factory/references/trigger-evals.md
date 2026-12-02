# Trigger evals: Software Factory (`software-factory`)

## Should trigger

1. "Help me design a software factory that turns tickets into merged PRs." Expected: `software-factory`.
2. "Which runner, orchestrator and ticket tracker should an all-GitHub agent factory use?" Expected: `software-factory`.
3. "What tasks should my factory run first: review, triage, ratchet?" Expected: `software-factory`.

## Near-miss (should not trigger)

1. "Coordinate three subagents on one feature with clear hand-offs." Expected neighbour: `multi-agent-coordination`.
2. "Our CI tests are flaky; make the pipeline reliable." Expected neighbour: `ci-test-reliability`.
3. "Pick the model and effort for each agent call to cut cost." Expected neighbour: `model-effort-routing`.
