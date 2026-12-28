# Trigger evals: `craft-anything-setup-and-operation`

Read when editing the description or when a router mis-sends a request. Status: prompts written, **no scored router run yet** (the scored run, three repetitions with a simulated router and a neighbour roster, is an open step in `EVALS.md` of the build folder). Do not quote a score from this file.

## Should trigger

1. "Install Craft Anything on my Windows 11 machine and make sure the CLI works."
2. "I ran `craft-anything-cli setup --yes` and now Claude Code only has a handful of tools. What happened and how do I get them back?"
3. "Register the Craft Anything MCP server in Codex and Cursor, but show me the plan first."
4. "Craft Anything's doctor says problems found and the build fails with linker cc not found on Ubuntu 24.04."
5. "What's the difference between Clean room and Deep mode, and is Clean room a sandbox?"
6. "Before I install this early-alpha reverse-engineering app that drives Claude Code, what should I review?"
7. "Where does Craft Anything store my API keys and how do I rotate one without typing it into a chat?"
8. "Uninstall Craft Anything cleanly from all my agent apps."
9. "Claude Code shows truncated results from the craft-anything MCP server; how do I read the rest?"

## Should not trigger (near misses)

1. "Use Craft Anything to find out what this unknown executable does and record findings with evidence ids." -> `craft-anything` (investigation method, not setup)
2. "Rebuild this website with Craft Anything until the visual check passes 90 percent." -> `craft-anything-rebuild-workflow` (the loop), not setup
3. "Design and implement my own stdio MCP server with OAuth for a Streamable HTTP transport." -> `mcp-server-architect`
4. "Review this pull request for security problems and vet the new dependencies." -> `interrogate`
5. "Configure which models pstack uses per role and set up the repo's issue tracker." -> `setup-pstack`
6. "Install Ghidra and set JAVA_HOME so a decompiler runs." -> a Ghidra setup task; mention only if it concerns Craft Anything's engine folder
7. "Containerize my Rust service with a multi-stage Dockerfile." -> `docker-and-podman`
8. "How do I register any MCP server in Cursor by editing mcp.json?" -> generic MCP client configuration, no Craft Anything named; near miss, answer without this skill unless Craft Anything is the server

## Boundary pairs

- "Connect Craft Anything to Claude Code" fires this skill; "now study this APK with it" hands over to `craft-anything`.
- "Is Clean room a sandbox?" fires this skill (what the mode guarantees); "what do the clean-room tools return for this site" belongs to `craft-anything`.
