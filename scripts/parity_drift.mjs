#!/usr/bin/env node
// Which upstream sources changed since their ledger rows were written? Report only: exit 0 either way (ADR 0007).
import { existsSync } from "node:fs";
import path from "node:path";
import { contentHash, readLedger, sourceFile } from "../src/parity.mjs";
import { ROOT } from "../src/paths.mjs";

const seen = new Map(readLedger(ROOT).map((row) => [sourceFile(row), row.sha]));
const changed = [...seen].filter(([file, sha]) => {
  const full = path.join(ROOT, file);
  return !existsSync(full) || contentHash(full) !== sha;
});
for (const [file] of changed) console.log(`changed since audit: ${file}`);
console.log(`${changed.length} of ${seen.size} audited sources changed`);
