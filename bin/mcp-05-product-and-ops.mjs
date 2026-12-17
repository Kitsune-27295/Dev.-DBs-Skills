#!/usr/bin/env node
import path from "node:path";
import { fileURLToPath } from "node:url";
import { runMcpCli } from "./mcp-runner.mjs";

const PACK_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
runMcpCli(PACK_ROOT, "05-product-and-ops");
