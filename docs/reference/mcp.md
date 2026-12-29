# MCP interface

Transport: stdio. Server name: `dev-dbs-skills`. Built on the official TypeScript SDK
([ADR 0003](../adr/0003-official-mcp-sdk.md)).

## Protocol

| Client | How it is served |
|---|---|
| `2025-11-25` and earlier | `initialize` handshake. An unknown requested version negotiates `2025-11-25` |
| `2026-07-28` | No handshake; `server/discover`, per-request `_meta` |

## Tools

All are read-only. Unknown arguments are rejected. Domain errors return `isError: true` with the valid choices.

| Tool | Arguments | Returns |
|---|---|---|
| `list_skills` | `query?` | `name`, `description`, `uri` of each skill |
| `search_skills` | `query`, `limit?` (1 to 100, default 10) | Matches with a score |
| `get_skill` | `name` | `SKILL.md` followed by the list of bundled files |
| `read_skill_file` | `name`, `path` | One file from that list; nothing else can be read |

## Prompts

One per skill, named after it, with an optional `context` argument.

## Resources and the skills extension

`skill://<name>/<path>`. Each `SKILL.md` appears in `resources/list`. The server declares
`io.modelcontextprotocol/skills` and answers `skills/list` and `skills/get` with a SHA-256 digest per file.

## Domain packs

The server serves `skills/` only. Start it with `--packs a,b` (or `all`), or set `DEVDBS_PACKS`, to add the opt-in
[domain packs](../../packs/README.md). A skill name exists once across the core and the packs.
