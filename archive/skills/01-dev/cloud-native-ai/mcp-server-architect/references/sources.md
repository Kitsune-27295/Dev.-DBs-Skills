# Sources

Read when: verifying official MCP specification URLs or transport/security claims in `SKILL.md`. Retrieved 2026-12-15.

| Topic | Source | Retrieved Status |
|---|---|---|
| MCP Specification (2026-07-28) | https://modelcontextprotocol.io/specification/2026-07-28 | Cited by user spec (not scraped in session) |
| MCP Architecture (2026-07-28) | https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture | Cited by user spec (not scraped in session) |
| Remote MCP Security & Scalability | https://blog.github.com/ai-and-ml/generative-ai/how-to-build-secure-and-scalable-remote-mcp-servers/ | Cited by user spec (not scraped in session) |
| Docker MCP Server Best Practices | https://www.docker.com/blog/mcp-server-best-practices/ | Cited by user spec (not scraped in session) |
| Official MCP Reference Repos & Guides | https://github.com/modelcontextprotocol ; https://modelcontextprotocol.info/docs/ ; https://github.com/microsoft/mcp-for-beginners ; https://github.com/lirantal/awesome-mcp-best-practices | Cited by user spec (not scraped in session) |

## Claims Not Adopted Without Verification
- Specific vendor-hosted OAuth provider URLs beyond RFC 8707 / OAuth 2.1 + PKCE depend on the user's deployment target and must be confirmed against current provider docs at implementation time.

## Evidence-returning tools and safe config merge folds (2026-12-19)

`references/evidence-returning-tools.md` and `references/safe-client-config-merge.md` restate, in the pack's own words, design and operations ideas read from two open-source repositories. No text or code was copied; short quotes, if any, are under 15 words.

| Topic | Source read | Licence | Retrieved status |
|---|---|---|---|
| Tool design for agents: one contract source, task shapes, delivery budget versus admission limit, typed refusals, coverage and absence, error recovery design | REA (`morluto/rea`) development guide on tool design, reference pages on limits and recovery and on MCP contracts, error-contract schema | MIT (Copyright (c) 2026 morluto) | Read from a local extract on 2026-12-19; the tool-design guide through an internal batch report, the limits and contract pages partly in full; nothing executed |
| Untrusted target content marker, hot/cold catalog, tool families, client tool-count caps, schema projection for portable clients, effect flags and the reviewed destructive-tool baseline | REA server instructions, MCP contract reference, client configuration guide, tool-contract sources and their test file | MIT | Client caps (VS Code Copilot 128, Windsurf 100, Codex and Cline no limit) read in the product's client guide; not re-verified against the clients' own docs |
| Config-file registration: plan, ownership by saved launcher, absolute launcher, backup naming by hash, atomic write, read-back and restore, uninstall of owned entries only | REA setup, doctor and uninstall layers (via batch reports; backup helper source spot-checked) and Craft Anything (`storytold/craft-anything`) setup crate | REA: MIT. Craft Anything: MIT OR Apache-2.0 | Craft's backup helper and the setup skill text spot-checked in the local extract; client path tables were not adopted |
| The repair-command trap (a doctor-recommended setup drops a user's extra argument) | Craft Anything's installed skill text and setup/doctor notes | MIT OR Apache-2.0 | Confirmed in the skill text; the code path read through a batch report |

Not adopted: tool names and field names beyond what a rule needs, per-client file paths and formats (they change and must be probed), version numbers and byte counts other than the labelled reference-product defaults, product branding, and any code. Claims not verified: client tool-count caps against the clients' current documentation; the reference product's behavior (nothing was run).
