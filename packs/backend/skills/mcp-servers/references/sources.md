# Sources

Ideas restated; no text copied. Read 2026-12-28.

| Path | Contribution | Licence |
|---|---|---|
| `archive/skills/01-dev/cloud-native-ai/mcp-server-architect/SKILL.md` | primitives, transports, lifecycle, stderr gotcha (handshake-based check updated) | MIT |
| `.../mcp-server-architect/references/evidence-returning-tools.md` | delivery budget, errors, coverage, catalog size | MIT (ideas from `morluto/rea`, MIT) |
| `.../references/safe-client-config-merge.md` | plan, ownership, backup, repair trap | MIT (ideas also from `storytold/craft-anything`, MIT OR Apache-2.0) |
| `.../references/sources.md` | provenance; its spec links were never fetched | MIT |
| `.../references/trigger-evals.md` | nothing: routing prompts for the old skill | MIT |
| `upstream/ecc/skills/mcp-server-patterns/SKILL.md` | SDK drift warning, schema-first, transport independence (old package name replaced) | MIT |
| MCP specification 2026-07-28 changelog; TypeScript SDK README | protocol facts and v2 packages | referenced only |

## Executed 2026-12-29

The TypeScript example (server 2.6.0, `node:24-bookworm-slim`) type-checked and answered the raw line,
`server/discover`, `tools/call` and a 2025-11-25 `initialize` over stdio. Not run: Streamable HTTP, other SDKs.
