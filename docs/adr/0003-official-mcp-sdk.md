# ADR 0003: Serve skills with the official MCP TypeScript SDK

- Status: accepted (2026-12-28)

## Context

The hand-written server advertised protocol `2026-07-28` without implementing it: no `server/discover`, and it
answered an unknown version on `initialize` with `2026-07-28`, a revision that has no `initialize`
([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

## Evidence

A throwaway prototype on `@modelcontextprotocol/server` 2.6.0 over stdio showed: a `2025-06-18` client is served
with `initialize`; an unknown version negotiates `2025-11-25`; a `2026-07-28` client gets `server/discover`,
`resultType` and cache fields; the `io.modelcontextprotocol/skills` extension lists skills with digests; a path
traversal in `resources/read` is refused. Its strict loader rejects invalid YAML, a name that differs from the
folder and a missing description. The contract tests now hold these properties.

## Decision

1. Use `serveStdio`, which serves both protocol eras, and the SDK skills extension for discovery, frontmatter,
   digests and resources. Pin exact versions and commit the lockfile.
2. Keep the tool names `list_skills`, `search_skills`, `get_skill` and `read_skill_file`, and one prompt per
   skill. Callers depend on them.
3. Remove `install_skills` and `check_installed_skills` from the MCP surface. A tool that deletes and writes
   under any path does not belong on a read-only skill server. `bin/cli.mjs install` replaces the first.
4. The server reads the catalog once at startup. Restart it to pick up changes.

## Consequences

- The "no runtime dependencies" property is gone: a clone needs `npm ci`.
- The skills extension is marked experimental in the SDK. The version is pinned, and the contract tests fail if
  an upgrade changes the wire.

## Rejected

- Patching the hand-written server: conformance to a moving specification would stay our job.
