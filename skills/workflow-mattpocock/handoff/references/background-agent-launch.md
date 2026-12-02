# Hand off to a fresh background agent (Claude Code CLI)

Read when the user is on the Claude Code CLI and wants the next session to start immediately, not only a document to paste later. Origin: `in-progress/claude-handoff` of mattpocock/skills (MIT; see [sources.md](sources.md)); upstream marks it in progress, so the flags may change.

Everything in `SKILL.md` still applies: redact secrets, do not duplicate other artifacts (reference specs, plans, ADRs, issues, commits and diffs by path or URL), include a "suggested skills" section, and tailor the summary to the arguments the user gave.

## Steps

1. Write the handoff summary of the current conversation so a fresh agent can continue the work, and save it to the temporary directory of the user's OS (not the current workspace).
2. Launch a background agent seeded with that file as its prompt:

   `claude --bg --name "<descriptive name>" -- "$(cat <summary file>)"`

3. Always pass `-n` or `--name` with a descriptive name, for example `--name "Fix login bug"`. It sets the display name shown in the job list, the session picker and the terminal title.
4. Passing the file keeps the shell from running backticks or expanding `$` in the summary. The agent starts in the current working directory and the command returns immediately; the user manages the job with `claude agents`.

The summary becomes the agent's prompt, so redact API keys, passwords and personally identifiable information before launching. Launch only when the user asked for it.
