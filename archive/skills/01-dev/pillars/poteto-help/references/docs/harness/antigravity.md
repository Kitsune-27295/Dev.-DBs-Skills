# Antigravity Harness Adapter

In Antigravity (`antigravity`), `Dev.-DBs-Skills` runs directly via the `dev-dbs-skills` MCP server or project/global skill installs:

- **Global skills path:** `~/.gemini/config/skills/<skill>/` (fallback: `~/.gemini/antigravity/skills/`).
- **Workspace skills path:** `<workspace>/.agents/skills/<skill>/` (single source of truth; link `.claude/skills` if sharing with Claude Code).
- **Subagent dispatch:** Map generic delegation instructions (`Task`, `poteto-agent`, `comment-sicko`) to `invoke_subagent(TypeName="research"|"self", Role=..., Model="flash"|"inherit"|"pro", Prompt=...)` with explicit fresh-context scoping.
- **Headless CLI delegation (`agy`):** when orchestrating `agy` externally from CI or scripts (`--read-only`, `--sandbox`), probe `agy models` first and detect denied write/MCP tool calls explicitly from logs instead of trusting exit codes blindly.
- **User clarification:** Map `AskQuestion` to `ask_question`.
