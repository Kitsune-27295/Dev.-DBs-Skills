#!/usr/bin/env node
// stdio MCP server. stdout carries only JSON-RPC frames; diagnostics go to stderr.
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { openCatalog } from "../src/catalog.mjs";
import { ROOT, skillRoots, VERSION } from "../src/paths.mjs";
import { createServer } from "../src/server.mjs";

const args = process.argv.slice(2);
const packsAt = args.indexOf("--packs");
const packs = (packsAt < 0 ? (process.env.DEVDBS_PACKS ?? "") : (args.splice(packsAt, 2)[1] ?? ""))
  .split(",")
  .map((name) => name.trim())
  .filter(Boolean);
if (args.length === 0) {
  try {
    const catalog = await openCatalog(skillRoots(ROOT, packs));
    serveStdio(() => createServer(catalog, VERSION), {
      onerror: (error) => console.error(`[dev-dbs-skills] ${error.message}`),
    });
  } catch (error) {
    console.error(`[dev-dbs-skills] ${/** @type {Error} */ (error).message}`);
    process.exitCode = 1;
  }
} else if (args.length === 1 && args[0] === "--version") {
  console.log(`dev-dbs-skills ${VERSION}`);
} else {
  console.error("Usage: mcp-server.mjs [--packs a,b|all] [--version]. Repository commands: node bin/cli.mjs --help");
  process.exitCode = 2;
}
