# Trigger evals - agent-eval-harness

Authored 2026-12-01, **not run against a host**. Split fixed 60/40: items marked (train) are for tuning the description, items marked (held-out) are not to be used for tuning. Expected skill in brackets.

## Should trigger
1. (train) "Define pass/fail criteria for our support agent before I touch its prompt." [agent-eval-harness]
2. (train) "Did switching to the smaller model regress our triage agent? Set up the comparison." [agent-eval-harness]
3. (train) "Should the release gate use pass@3 or pass^3?" [agent-eval-harness]
4. (held-out) "Build a regression suite from the last ten production failures of our coding agent." [agent-eval-harness]
5. (held-out) "How do I grade free-text answers without trusting one LLM judge blindly?" [agent-eval-harness]

## Near misses
1. (train) "Is this bug fix really done? Show evidence for each acceptance criterion." [verification-loop]
2. (train) "Does my new skill's description trigger on the right prompts?" [skill-creation-workflow]
3. (train) "Does our agent actually follow the rule 'read the file before editing'? Check the traces." [rule-compliance-measurement]
4. (held-out) "Make this pipeline 3x faster without losing correctness." [benchmark-optimization-loop]
5. (held-out) "Write unit tests for this function first." [tdd]
