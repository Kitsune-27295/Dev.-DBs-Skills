#!/usr/bin/env node
// stdio MCP server. stdout carries only JSON-RPC frames; diagnostics go to stderr.
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { openCatalog } from "../src/catalog.mjs";
import { SKILLS_DIR, VERSION } from "../src/paths.mjs";
import { createServer } from "../src/server.mjs";

const args = process.argv.slice(2);
if (args.length === 0) {
  const catalog = await openCatalog(SKILLS_DIR);
  serveStdio(() => createServer(catalog, VERSION), {
    onerror: (error) => console.error(`[dev-dbs-skills] ${error.message}`),
  });
} else if (args.length === 1 && args[0] === "--version") {
  console.log(`dev-dbs-skills ${VERSION}`);
} else {
  console.error("Usage: mcp-server.mjs [--version]. Repository commands: node bin/cli.mjs --help");
  process.exitCode = 2;
}
