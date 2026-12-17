# Pack synthesis for `automate-me`

Multi-host notes on top of `SKILL.md`:

- Always start transcript-mining subagents with a **fresh context window** and return concise evidence-backed pattern lists.
- Map `AskQuestion` and `~/.cursor/skills/` paths to the active host using `poteto-help` harness adapters (`references/docs/harness/antigravity.md`, `claude-code.md`, `codex.md`).
- **Scheduled/file-watcher automations (`automation-builder`):** model every non-trivial automation cleanly as `Trigger -> Actions -> Connections`, guard recurring shell/cron runners with a lockfile against overlapping runs plus bounded retries, and validate dry-run behavior before enabling schedules.
