# Trigger Evals: `mcp-server-architect`

## Should Trigger
1. "Design a remote Streamable HTTP MCP server with OAuth 2.1 PKCE and tool annotations."
2. "Containerize our stdio MCP server in Docker with non-root user and health checks."
3. "Audit our MCP tool fleet for CRUD lifecycle, naming (`{service}_{action}_{resource}`), and `isError` handling."
4. "How should we split Tools, Resources, and Prompts in a new Python or TypeScript MCP server?"

## Should NOT Trigger (Near Misses)
1. "Design a REST API gateway with OpenAPI and rate limiting." -> `architect`
2. "Package this agent skill folder and fix its SKILL.md frontmatter." -> `skill-creation-workflow`
3. "Add a dark-mode toggle to the React dashboard that shows our metrics." -> `frontend-design`

## Known gap (not a near miss)
No skill in this pack owns UI extensions for MCP tools (interactive panels rendered by a client). A simulated router sent "Add interactive UI panels to our existing MCP tool in Antigravity." to this skill in 3 of 3 runs because it is the closest MCP skill, but this skill covers the server side only. Do not score that prompt as either a trigger or a near miss until a skill owns the topic.
