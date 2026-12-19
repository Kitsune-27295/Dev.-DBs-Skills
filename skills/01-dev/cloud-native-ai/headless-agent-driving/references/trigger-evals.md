# Trigger evals: headless-agent-driving

Prompts for the description, in plain user language. Expected skill in brackets. Not yet run against a router: see the run note at the end.

## Should trigger

1. "I want my CI job to call `claude -p` and stream the JSON output into a dashboard. What flags do I need so it can't hang waiting for me to approve something?" [headless-agent-driving]
2. "Write a Python wrapper that launches `codex exec` for each ticket, feeds the prompt on stdin and reads the events." [headless-agent-driving]
3. "Copilot CLI only has `--acp --stdio`. How do I talk to it from my own tool, including the permission requests?" [headless-agent-driving]
4. "Our orchestrator starts Gemini, Aider and Claude Code the same way. Which of them can actually be told to ask us before running shell commands?" [headless-agent-driving]
5. "How do I stop a spawned coding agent that ignores SIGTERM, and how do I notice it is stuck rather than just thinking?" [headless-agent-driving]
6. "My wrapper puts the user's API key in the tool call that configures the agent. Is that okay, and where should the key live instead?" [headless-agent-driving]
7. "Antigravity only works in our pipeline when I pass `--dangerously-skip-permissions`. Should I?" [headless-agent-driving]
8. "Before I run an agent CLI from a script, how do I check it is installed, which version, and whether it has a headless mode?" [headless-agent-driving]

## Near misses (belong to neighbors)

1. "Write the CLAUDE.md for our monorepo so agents stop editing generated files." [agent-rules-authoring]
2. "Design an MCP server that exposes our ticketing API over Streamable HTTP, with OAuth." [mcp-server-architect]
3. "Run three agents on the same task in parallel and merge the best parts." [arena]
4. "Build an eval loop that scores our support agent's answers with an LLM judge." [ai-evals]
5. "Write a Dockerfile for the service that runs our agent workers." [docker-and-podman]
6. "Which Claude model and effort should each subagent in my pstack setup use?" [setup-pstack]

Boundary pairs: a request to spawn subagents inside the current Claude Code session (not a subprocess CLI) is not this skill; a request to register an MCP server in a client's config file belongs to `mcp-server-architect`.

## Run note

Not run. Prompts are written by the same author as the description, so any later score is likely optimistic; add prompts from real users and rerun when the description changes (method: `skill-creation-workflow`, step 7: simulated router, three runs, held-out set).
