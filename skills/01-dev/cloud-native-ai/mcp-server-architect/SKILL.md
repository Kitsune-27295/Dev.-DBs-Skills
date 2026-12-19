---
name: mcp-server-architect
description: "Design, document, implement, containerize, and manage the full CRUD lifecycle of Model Context Protocol (MCP) servers across local stdio, remote Streamable HTTP, and hybrid Docker topologies aligned with the 2026-07-28 MCP specification. Not for general REST API design (use architect) or host skill packaging (use skill-creation-workflow). Use when building, auditing, containerizing, securing, or managing an MCP server fleet."
---

# MCP Server Architect

One idea: **separate `Tools`, `Resources`, and `Prompts` strictly, enforce zero-trust defaults per transport (`stdio`, `Streamable HTTP`, Docker), and manage the server fleet with deterministic CRUD.**

## 1. Protocol Primitives & Contract Standards

- **Primitive Separation:** Use `Tools` for actions with side effects, `Resources` for read-only context, and `Prompts` for reusable workflows. Never map REST endpoints 1:1 to tools; bound exposed tool count to protect the agent's context window.
- **Naming & Schemas:** Name tools in `snake_case` as `{service}_{action}_{resource}` with intent-driven descriptions and strict JSON Schemas.
- **Behavior Annotations:** Declare `readOnlyHint`, `destructiveHint`, `idempotentHint`, and `openWorldHint` on every tool. Enforce pagination and response character limits.
- **Domain Errors:** Return `isError: true` with actionable recovery instructions for the LLM rather than opaque protocol failures. For typed errors, paging and coverage of results an agent must trust, see the evidence reference below.

## 2. Transport, Auth & Isolation by Topology

| Topology | Transport | Security & Isolation |
|---|---|---|
| **Local** | `stdio` | Isolated subprocess, zero network exposure, secrets injected via local env vars only |
| **Remote / Cloud** | `Streamable HTTP` (`/mcp`) | OAuth 2.1 with PKCE, audience/expiry token validation, per-user isolation, secret vaults |
| **Hybrid** | Docker (`stdio` or HTTP) | Minimal non-root image, restricted volume mounts, env-gated toolsets, explicit `HEALTHCHECK` |

```mermaid
flowchart LR
  H[MCP Host] --> C[MCP Client]
  C -->|stdio / Streamable HTTP| S[MCP Server]
  S -->|Least Privilege| A[APIs / Data]
```

## 3. Fleet CRUD Lifecycle

1. **Create (Provision):** Register declaratively in `mcp.json` or `docker-compose.yml`, validate schemas, and assign minimum scopes.
2. **Read (Observe):** Inspect `tools/list` and `resources/list`, test interactively with `@modelcontextprotocol/inspector`, and emit structured logs / OpenTelemetry traces.
3. **Update (Version):** Pin image/package versions, rotate credentials/tokens periodically, and preserve backward-compatible input schemas.
4. **Delete (Decommission):** Revoke OAuth/PAT tokens immediately, remove orphan containers/volumes, and clean client host configs. Edit client host configs only through the plan, backup, verify and restore procedure in the safe-merge reference below.

## 4. Required Documentation Deliverable

For any new MCP server, produce Markdown documentation containing: Mermaid architecture diagram, `Tools`/`Resources`/`Prompts` catalog, permission/security matrix, installation guide (local, Docker, remote), and integration test plan. Flag any decision that depends on unstated user constraints.

## Sources & References

- Model Context Protocol Specification (2026-07-28): `https://modelcontextprotocol.io/specification/2026-07-28`
- MCP Architecture: `https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture`
- GitHub Remote MCP Security & Scalability: `https://blog.github.com/ai-and-ml/generative-ai/how-to-build-secure-and-scalable-remote-mcp-servers/`
- Docker MCP Server Best Practices: `https://www.docker.com/blog/mcp-server-best-practices/`
- Official MCP Repos & Beginner Guide: `https://github.com/modelcontextprotocol`, `https://github.com/microsoft/mcp-for-beginners`, `https://github.com/lirantal/awesome-mcp-best-practices`

## Gotchas

- Never log raw `stdout` on a stdio MCP server (reserved for JSON-RPC frames); route diagnostics to `stderr`.
- Never trust client-supplied paths or URLs without workspace/SSRF containment and pinned tool schemas.

## Quick Decision Checklist

- [ ] Every tool schema typed, bounded (`max_chars`/`timeout`), and `readOnlyHint`/`destructiveHint` accurate?
- [ ] Real MCP initialize + `tools/list` + call verified over stdio/HTTP (`Done when:` handshake & roundtrip pass)?

## Deep references

- [references/evidence-returning-tools.md](references/evidence-returning-tools.md): one contract for tool, CLI and guide; summary first and paging under a delivery budget; typed errors that branch on kind and retry class and name the limit; coverage and absence; untrusted target content marker; hot/cold catalogs and client tool-count caps; effect-derived annotations with a reviewed destructive baseline; schemas for portable clients. Read when designing or auditing tools whose results an agent must trust, page or retry, or when the catalog is large enough to cost context or exceed a client cap.
- [references/safe-client-config-merge.md](references/safe-client-config-merge.md): plan-first registration into many client config files, ownership by saved launcher, absolute launcher rather than `npx`, exclusive 0600 backup, atomic write, read-back and restore, preserving comments and CRLF, uninstall of owned entries only, the repair-command trap. Read when building or reviewing a `setup`, `doctor` or `uninstall` command that edits other programs' MCP configs, or before an agent runs one on a real config.
