# Trigger Evals: safe-hook-authoring

Last verified 2026-12-01. Check the description against these before editing it. Held-out near-misses are marked.

## Should trigger

1. "Write me a hook that blocks any command touching the production folder." -> `safe-hook-authoring`
2. "My PreToolUse hook freezes the session sometimes. Why?" -> `safe-hook-authoring`
3. "Review the hooks in this repo before I share it with the team." -> `safe-hook-authoring`
4. "Should this formatter hook fail open or closed?" -> `safe-hook-authoring`

## Near misses (another skill owns it)

1. "Stop Claude from running git push and reset --hard." -> `git-guardrails-claude-code`
2. "Which hooks and MCP servers should this project have?" -> `codebase-automation-recommender`
3. "Validate this webhook payload before processing." -> `validator-input-parser`
4. (held out) "Write a skill that teaches the agent our release steps." -> `skill-creation-workflow`
5. (held out) "Set my permission allowlist so fewer prompts appear." -> no skill (host settings)
