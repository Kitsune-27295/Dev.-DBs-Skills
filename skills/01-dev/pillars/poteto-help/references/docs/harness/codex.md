# Codex & Generic CLI Harness Adapter

In Codex CLI and generic `.agents/skills/` harnesses:

- **Global skills path:** `~/.agents/skills/<skill>/`.
- **Workspace skills path:** `<workspace>/.agents/skills/<skill>/`.
- **Subagent dispatch:** Replace Cursor-specific `Task` / `poteto-agent` / `comment-sicko` names with the host's native worker/subagent runner in a fresh context, passing explicit file/diff scope and returning a concise summary.
- **Model routing:** Resolve tier aliases (`fast` / `balanced` / `advanced`) to the host's configured models instead of Cursor-specific slugs.
