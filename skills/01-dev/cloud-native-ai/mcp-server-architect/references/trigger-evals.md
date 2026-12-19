# Trigger Evals: `mcp-server-architect`

## Should Trigger
1. "Design a remote Streamable HTTP MCP server with OAuth 2.1 PKCE and tool annotations."
2. "Containerize our stdio MCP server in Docker with non-root user and health checks."
3. "Audit our MCP tool fleet for CRUD lifecycle, naming (`{service}_{action}_{resource}`), and `isError` handling."
4. "How should we split Tools, Resources, and Prompts in a new Python or TypeScript MCP server?"

## Should NOT Trigger (Near Misses)
1. "Design a REST API gateway with OpenAPI and rate limiting." -> `architect`
2. "Package this agent skill folder and fix its SKILL.md frontmatter." -> `skill-creation-workflow`
3. "Add interactive UI panels to our existing MCP tool in Antigravity." -> no skill (UI extensions for MCP tools are not covered by this pack; front-end work is not this skill's scope)
