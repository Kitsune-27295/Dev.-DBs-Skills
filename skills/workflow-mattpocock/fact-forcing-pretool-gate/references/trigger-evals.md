# Trigger evals - fact-forcing-pretool-gate

Authored 2026-12-01, **not run against a host**. (train) items tune the description; (held-out) items do not. Expected skill in brackets.

## Should trigger
1. (train) "The agent keeps changing files without checking who imports them. Make it look first." [fact-forcing-pretool-gate]
2. (train) "Write a PreToolUse hook that denies the first edit of each file until the agent states what else changes." [fact-forcing-pretool-gate]
3. (train) "Force the agent to confirm the data shape before it writes to the config." [fact-forcing-pretool-gate]
4. (held-out) "Is a deny-once edit gate worth the extra turns for our team?" [fact-forcing-pretool-gate]
5. (held-out) "Hook that makes Claude justify its first Write to every file." [fact-forcing-pretool-gate]

## Near misses
1. (train) "Block git push and reset --hard from the agent." [git-guardrails-claude-code]
2. (train) "Before running rm -rf or a production write, show what is lost and wait for a yes." [ops-safety]
3. (train) "Does the agent actually read files before editing? Measure it from traces." [rule-compliance-measurement]
4. (held-out) "Which rules in CLAUDE.md should be enforced by a hook?" [skill-orchestrator]
5. (held-out) "Show evidence that this fix passes each criterion." [verification-loop]
