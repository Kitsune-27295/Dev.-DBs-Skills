# Trigger Evals: codebase-automation-recommender

Last verified 2026-11-30. Check the description against these before editing it.

## Should trigger

1. "Look at this repo and tell me which hooks and MCP servers would actually help; do not install anything." -> `codebase-automation-recommender`
2. "What automation should this Django project have for Claude Code?" -> `codebase-automation-recommender`
3. "Audit my project setup and recommend skills and subagents for it, with the cost of each." -> `codebase-automation-recommender`

## Near misses (another skill owns it)

1. "Move my Cursor rules and MCP servers to Claude Code." -> `agent-config-migration`
2. "Write a new skill for our release process." -> `skill-creation-workflow`
3. "Which of these installed skills apply to this task, and what goes in CLAUDE.md?" -> `skill-orchestrator`
