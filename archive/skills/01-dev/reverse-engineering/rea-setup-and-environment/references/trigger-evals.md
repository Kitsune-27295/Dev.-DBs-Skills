# Trigger evals: `rea-setup-and-environment`

Read when editing this skill's description or checking whether it fires on the right requests.

> **Scored run: not yet run.** The prompts below were written by the skill author from three realistic requests and the baseline gaps (see the admission record outside this folder). The simulated-router run (3 runs, a shuffled catalog, a separate held-out set) and the paired output eval belong to the pack's evaluation stage and must be reported here when done. Until then treat the description as untested for routing.

## Should trigger

1. "Install REA and connect it to Claude Code on my Windows 11 machine."
2. "I ran `npx rea-agents setup`, restarted Claude, and no rea tools show up. What now?"
3. "rea doctor says healthy: false but I only use Codex. Is something broken?"
4. "Set up Ghidra so REA can decompile Windows executables; I have Ghidra 12.1 and Java 17 installed."
5. "REA keeps saying the provider is ambiguous, and another session says no analysis tool is set up on this computer."
6. "Can REA use Hopper on my Windows PC? If not, what do I install instead?"
7. "Remove REA completely from every agent I registered it in, and clean its caches."
8. "How do I point REA at my Kuna binary when I run everything in WSL2?"
9. "Claude Desktop lost the rea entry after I ran setup. Where does REA write its config on Windows?"
10. "Which Node.js versions does rea-agents accept? I have Node 25 and REA refuses to start."
11. "Update rea-agents to the latest release and refresh the skill in my agents."
12. "REA_JEB_MCP_URL is set but JEB shows not_configured; what values does it accept?"

## Should NOT trigger (near misses)

1. "Use REA to find which module in this Electron app calls the updater." -> `reverse-engineer-anything`
2. "Decompile the function at 0x401230 with REA and explain the switch." -> `reverse-engineer-anything`
3. "Build a TypeScript MCP server with Streamable HTTP and OAuth for our Postgres data." -> `mcp-server-architect`
4. "Write a Dockerfile and compose file for our MCP server." -> `docker-and-podman`
5. "Which pack skill should I load for a database migration?" -> `poteto-help`
6. "Install Node.js on my laptop and set up nvm." -> no skill (generic; the REA ranges only matter when REA is named)
7. "Add the GitHub MCP server to Claude Code." -> no skill (a different MCP server; generic client config)
8. "Write a Ghidra script in Java that renames functions in my own project." -> no skill (Ghidra by hand, not REA)
9. "Configure which models pstack uses for each role." -> `setup-pstack`
10. "Create a new skill that wraps our internal CLI." -> `skill-creation-workflow`

## Boundary pairs

- "REA works but the call timed out while decompiling" is split: raising the client deadline in the registration belongs here; retry, cleanup and resource-limit handling of the call belongs to `reverse-engineer-anything`.
- "Register an MCP server in several agents without losing their config" (generic) belongs to `mcp-server-architect`; the same request about REA belongs here.
