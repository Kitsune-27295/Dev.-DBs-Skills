#!/usr/bin/env node
// Repository commands. The MCP server itself is bin/mcp-server.mjs.
import os from "node:os";
import path from "node:path";
import { parseArgs } from "node:util";

const USAGE = `Usage: node bin/cli.mjs <command>
  doctor                      verify this checkout and print the client configuration
  check [--redundancy]        validate skills, references and documentation links
  install (--project DIR | --user | --target PATH) [--agent claude|agents|antigravity] [--dry-run] [--force]
  sync [--dir PATH]           fast-forward an installed clone (default ~/.gemini/mcp-servers/dev-dbs-skills)`;

async function main() {
  const { positionals, values } = parseArgs({
    allowPositionals: true,
    options: {
      redundancy: { type: "boolean" },
      project: { type: "string" },
      user: { type: "boolean" },
      target: { type: "string" },
      agent: { type: "string" },
      "dry-run": { type: "boolean" },
      force: { type: "boolean" },
      dir: { type: "string" },
      help: { type: "boolean", short: "h" },
    },
  });
  const [command] = positionals;
  if (values.help || !command) return console.log(USAGE);
  const { ROOT, SKILLS_DIR } = await import("../src/paths.mjs");

  if (command === "doctor") {
    const { doctor } = await import("../src/doctor.mjs");
    return console.log(await doctor());
  }
  if (command === "check") {
    const { checkRepository, findRedundancy } = await import("../src/check.mjs");
    let problems;
    if (values.redundancy) {
      const { failures, findings } = findRedundancy(SKILLS_DIR);
      for (const line of findings) console.log(`  [REVIEW] ${line}`);
      problems = failures;
    } else {
      problems = await checkRepository(ROOT);
    }
    for (const line of problems) console.log(`  [FAIL] ${line}`);
    console.log(problems.length ? `FAILED: ${problems.length} problem(s)` : "OK");
    process.exitCode = problems.length ? 1 : 0;
    return;
  }
  if (command === "install") {
    if ([values.project, values.user, values.target].filter(Boolean).length !== 1) {
      throw new Error("install needs exactly one of --project, --user or --target");
    }
    const { installSkills, targetFolder } = await import("../src/install.mjs");
    const dryRun = values["dry-run"];
    const result = installSkills(SKILLS_DIR, targetFolder(values), { force: values.force, dryRun });
    return console.log(JSON.stringify({ dryRun: Boolean(dryRun), ...result }, null, 2));
  }
  if (command === "sync") {
    const { syncClone } = await import("../src/sync.mjs");
    const dir =
      values.dir ?? process.env.DEV_DBS_MCP_DIR ?? path.join(os.homedir(), ".gemini", "mcp-servers", "dev-dbs-skills");
    return console.log(`OK: ${dir} at ${syncClone(dir)}. Restart the MCP server to load it.`);
  }
  throw new Error(`Unknown command: ${command}\n${USAGE}`);
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
