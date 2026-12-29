# Protocol and SDK

Revision 2026-07-28, changelog read 2026-12-28. Check the current spec and SDK docs.

## What 2026-07-28 changed against 2025-11-25
- No `initialize` handshake and no `Mcp-Session-Id`. Each request carries `io.modelcontextprotocol/protocolVersion` and `.../clientCapabilities` in `_meta`. Servers must implement `server/discover`.
- `ping`, `logging/setLevel` and `resources/subscribe` are gone; change notifications use `subscriptions/listen`.
- Every result has `resultType`; `input_required` replaces server-initiated elicitation, sampling and roots requests (multi round-trip: the client retries with `inputResponses`).
- List and resource-read results carry `ttlMs` and `cacheScope` (`public` only if safe for every user).
- Streamable HTTP POSTs need `MCP-Protocol-Version` and `Mcp-Method`, plus `Mcp-Name` on `tools/call`,
  `resources/read` and `prompts/get`; no stream resumption; a dropped response stream cancels the request.
- Tasks moved to an extension. Roots, Sampling and Logging are deprecated; HTTP+SSE is deprecated; Dynamic Client Registration gives way to Client ID Metadata Documents.
- Resource not found is now `-32602`.

## Transports
| Case | Transport |
|---|---|
| Local, single user | stdio |
| Remote or shared | Streamable HTTP, one endpoint |
| Old client only | HTTP+SSE, deprecated; keep only for that client |

Keep tool registration independent of the transport.

## TypeScript SDK
v2 (stable from 2026-07-27) splits into `@modelcontextprotocol/server` and `.../client`; v1 was `@modelcontextprotocol/sdk`, maintained on its own branch for a limited time. Do not mix imports.

```ts
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import * as z from "zod/v4";

serveStdio(() => {
  const server = new McpServer({ name: "demo", version: "1.0.0" });
  server.registerTool(
    "orders_search",
    {
      description: "Find orders by status.",
      inputSchema: z.object({ status: z.enum(["open", "closed"]) }),
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    async ({ status }) => ({ content: [{ type: "text", text: status }] }),
  );
  return server;
});
```

Checked with server 2.6.0 over stdio: `serveStdio` answered both a 2025-11-25 `initialize` and a 2026-07-28 `server/discover`. Constructing a transport and calling `connect` yourself may serve one era only: test what you ship.

Other official SDKs exist (Python, Go, C#); read their own current signatures.

## Raw smoke test (stdio, 2026-07-28)
Send one JSON object per line:

```json
{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
```

## Containers
Non-root, minimal image, only the mounts needed, secrets at run time. stdio in a container needs an open stdin (`-i`); an HTTP health check applies only to the HTTP transport.
