#!/usr/bin/env node
// Read-only pull request watcher. Needs Node 22.18 or newer and an authenticated `gh`.
import { main } from "./cli.ts";

process.exitCode = await main(process.argv.slice(2));
