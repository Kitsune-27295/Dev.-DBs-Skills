# Trigger evals: Software Factory (`software-factory`)

## Should trigger

1. "Help me design a software factory that turns tickets into merged PRs." Expected: `software-factory`.
2. "Which runner, orchestrator and ticket tracker should an all-GitHub agent factory use?" Expected: `software-factory`.
3. "What tasks should my factory run first: review, triage, ratchet?" Expected: `software-factory`.

## Near-miss (should not trigger)

1. "Coordinate three subagents on one feature with clear hand-offs." Expected neighbour: `multi-agent-coordination`.
2. "Our CI tests are flaky; make the pipeline reliable." Expected neighbour: `ci-test-reliability`.
3. "Pick the model and effort for each agent call to cut cost." Expected neighbour: `model-effort-routing`.

## Added 2026-12-07 (foundations before automation; not run against a host)

Should trigger:
4. "Before we let agents open PRs on every bug report, what should be in place first?" Expected: `software-factory`.
5. "Our factory's implement task keeps shipping the same workaround, and we keep adding rules. What order should we fix things in?" Expected: `software-factory`.

Near miss (should not trigger):
4. "Write the CLAUDE.md section for our naming conventions, within the size budget." Expected neighbour: `agent-rules-authoring`.
5. "Which tools, rules and hooks can we delete after the model upgrade? What do we measure?" Expected neighbour: `context-and-harness-engineering`.
