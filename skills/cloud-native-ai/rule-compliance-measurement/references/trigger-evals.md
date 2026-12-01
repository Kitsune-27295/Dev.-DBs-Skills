# Trigger evals - rule-compliance-measurement

Authored 2026-12-01, **not run against a host**. (train) items tune the description; (held-out) items do not. Expected skill in brackets.

## Should trigger
1. (train) "Is our 'read the file before editing' rule actually being followed? Check from tool-call traces." [rule-compliance-measurement]
2. (train) "Audit AGENTS.md compliance: which of these rules does the agent ignore under pressure?" [rule-compliance-measurement]
3. (train) "Compare a strict and a loose wording of the same rule and measure which one the agent obeys." [rule-compliance-measurement]
4. (held-out) "Which of our advisory rules slip often enough to deserve a hook?" [rule-compliance-measurement]
5. (held-out) "Verify the new skill is used the way its text says, from execution traces." [rule-compliance-measurement]

## Near misses
1. (train) "Which of these rules should be in CLAUDE.md and which enforced by a hook?" [skill-orchestrator]
2. (train) "Build a regression suite for the agent and choose pass@k or pass^k." [agent-eval-harness]
3. (train) "Does my skill's description trigger on the right prompts?" [skill-creation-workflow]
4. (held-out) "Show evidence that each acceptance criterion of this fix passes." [verification-loop]
5. (held-out) "Block git push from the agent." [git-guardrails-claude-code]
