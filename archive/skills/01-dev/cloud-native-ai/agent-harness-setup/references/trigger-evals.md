# Trigger evals: `agent-harness-setup`

Read when editing the description. Scored 2026-12-22 (one blind run, a small model reading descriptions only, 7 competing skills): 14 of 14 routed as listed.

Output eval, same day, one run per arm on identical throwaway projects ("never write under sources/, both hosts"):

| | With skill | Without |
|---|---|---|
| Tool calls, tokens, time | 7, 70k, 37 s | 19, 108k, 104 s |
| Both hosts configured, deny answered in each format, `onFailure` | yes | yes |
| Shell command naming the protected folder | missed | refused |
| Native `permissions.deny` rule | missed | added |
| Antigravity guard that cannot start | allowed | refused |

The three misses were folded back into the script. Not re-run after that change. No live host session in either arm.

## Should trigger

1. "Set up the standard AI harness in this repo."
2. "Add guardrails so the agent can't touch `sources/` in my vault, in Claude Code and Antigravity."
3. "My PreToolUse hook works in Claude but Antigravity writes the file anyway."
4. "Boot a harness for this new LLM project before we start."
5. "Check whether the hooks in this project really block anything."
6. "Stop agents in this repo from calling MCP servers I did not approve."
7. "Monta o harness de IA neste projeto."

## Should NOT trigger

1. "Shorten my CLAUDE.md." -> `agent-rules-authoring`
2. "Write an eval set and a judge for our RAG bot." -> `ai-evals`
3. "Build an MCP server with OAuth." -> `mcp-server-architect`
4. "Which model should each subagent use?" -> `setup-pstack`
5. "Run Claude Code headless from CI." -> `headless-agent-driving`
6. "Create a test harness for this parser." -> no skill (test code)
7. "Make a verification skill that drives my app." -> `create-verification-skill`

## Baseline observed (why the skill exists)

In one real three-repo project built without it: the guard was installed for Claude Code only; it blocked with exit 2, which Antigravity ignores; the installer was copied between two repos; the first permission rules used a form the host does not match; `onFailure` was missing until a later review.
