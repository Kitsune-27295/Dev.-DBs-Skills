# Architecture

```mermaid
flowchart LR
  C[MCP client] -->|stdio| B[bin/mcp-server.mjs]
  B --> S[src/server.mjs<br/>tools and prompts]
  S --> K[src/catalog.mjs<br/>load, search, read]
  B --> X[MCP SDK<br/>protocol and skills extension]
  L[bin/cli.mjs] --> CK[check, doctor, install, sync]
  CK --> K
  K --> D[(skills/)]
  K -. --packs .-> P[(packs/*/skills/)]
```

## Boundaries

| Module | Knows about | Does not know about |
|---|---|---|
| `src/catalog.mjs` | Skill folders, the SDK loader | Tools, prompts, the CLI |
| `src/server.mjs` | MCP tools and prompts over a catalog | The file system |
| `src/check.mjs` | Repository rules | The protocol |
| `skills/<name>/` | Its own files | The repository code and other folders |

A skill folder can be copied to any host on its own. Two exceptions couple the repository to content, on purpose:
CI runs the Python checks bundled in `skill-creation-workflow`, and `check` reads the folder names in
`archive/skills/` to reject references to them.

## Invariants

| Invariant | Held by |
|---|---|
| Only skills under `skills/` are served, plus the packs asked for | `skillRoots`; the contract test lists the core names |
| A skill name exists once across the core and the packs | The catalog throws; `check` reports it |
| A read cannot leave a skill | `catalog.read` accepts only paths the loader listed |
| A broken catalog never serves | Strict loading throws at startup |
| stdout carries only protocol frames | Diagnostics use stderr |

## Limits

- The catalog is read once. Restart to pick up changes.
- The SDK skills extension is experimental; its version is pinned.
- Only stdio. There is no HTTP transport and no authentication, because nothing listens on a network.
- No request tracing: errors go to stderr.
