---
name: handoff
description: "Compact the current conversation into a handoff document in the OS temp directory for another agent to pick up, or launch a fresh background agent that continues the work immediately. Use when ending a long session, switching agents, or handing off in-progress work with pointers to existing artifacts."
---

Write a handoff document summarizing the current conversation so a fresh agent can continue the work. Save to the temporary directory of the user's OS (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows) - not the current workspace.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Optional: launch the next session now

Only when the user is on the Claude Code CLI and asks to start the next session immediately: after writing the document, seed a background agent with it. Command, naming rule and redaction reminder: [references/background-agent-launch.md](references/background-agent-launch.md).

## Related skills in this pack

- `skill-orchestrator`: choosing which skills the next agent should call.
- `implement`, `to-tickets`: the usual work the next session continues.
- `retro`: improve the environment after a session.

## Deep references

- [references/background-agent-launch.md](references/background-agent-launch.md): read when the user wants the next session launched as a background agent (`claude --bg`).
- [references/sources.md](references/sources.md): upstream provenance, MIT license and local differences.
