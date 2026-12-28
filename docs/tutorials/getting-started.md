# Getting started

You will clone the repository, prove it works and load a skill from an agent. About five minutes.

## 1. Clone and install

```bash
git clone https://github.com/Kitsune-27295/Dev.-DBs-Skills
cd Dev.-DBs-Skills
npm ci
```

## 2. Prove it works

```bash
npm run doctor
```

It checks the Node version and the catalog, starts the server, performs a legacy and a `2026-07-28` handshake and
prints an `mcpServers` block. It writes nothing outside the checkout.

## 3. Register the server

Paste the printed block into your client's MCP configuration, or for Claude Code run the `claude mcp add` line that
`doctor` prints. Restart the client.

## 4. Use a skill

Ask the agent: *"Search the skills for writing an AGENTS.md and load the best one."* It calls `search_skills`, then
`get_skill`, and reads bundled files with `read_skill_file` when the skill says to. In Claude Code each skill is also
a prompt, listed as `dev-dbs-skills:<name> (MCP)`.

## If it fails

| Symptom | Cause and fix |
|---|---|
| `Cannot find package '@modelcontextprotocol/server'` | Dependencies are missing: `npm ci` |
| `Node 22 or later is required` | Upgrade Node |
| The client lists no server | Use the absolute path `doctor` printed, then restart the client |
