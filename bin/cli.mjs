#!/usr/bin/env node
// Repository commands. The MCP server itself is bin/mcp-server.mjs.
import os from "node:os";
import path from "node:path";
import { parseArgs } from "node:util";

const USAGE = `Usage: node bin/cli.mjs <command>
  doctor                      verify this checkout and print the client configuration
  check [--redundancy]        validate skills, references and documentation links
  install (--project DIR | --user | --target PATH) [--agent claude|agents|antigravity] [--pack a,b|all]
          [--dry-run] [--force]
  sync [--dir PATH]           fast-forward an installed clone (default ~/.gemini/mcp-servers/dev-dbs-skills)`;

// Measured on Claude Code (docs/packs/trigger-evals.md): past about this many characters of descriptions, skills are
// listed by name alone and stop loading.
const CROWDED = 15_000;

/** @param {string[]} roots */
async function warnIfCrowded(roots) {
  const { openCatalog } = await import("../src/catalog.mjs");
  const total = (await openCatalog(roots)).list().reduce((sum, skill) => sum + skill.description.length, 0);
  if (total > CROWDED) {
    console.error(
      `warning: ${total} characters of skill descriptions; past about ${CROWDED} a host lists names only and skills stop loading. Install the packs you use.`,
    );
  }
}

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
      pack: { type: "string" },
      help: { type: "boolean", short: "h" },
    },
  });
  const [command] = positionals;
  if (values.help || !command) return console.log(USAGE);
  const { ROOT } = await import("../src/paths.mjs");

  if (command === "doctor") {
    const { doctor } = await import("../src/doctor.mjs");
    return console.log(await doctor());
  }
  if (command === "check") {
    const { checkRepository, findRedundancy } = await import("../src/check.mjs");
    let problems;
    if (values.redundancy) {
      const { skillRoots } = await import("../src/paths.mjs");
      const { failures, findings } = findRedundancy(...skillRoots(ROOT, ["all"]));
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
    const { skillRoots } = await import("../src/paths.mjs");
    const packs = (values.pack ?? "")
      .split(",")
      .map((name) => name.trim())
      .filter(Boolean);
    const roots = skillRoots(ROOT, packs);
    await warnIfCrowded(roots);
    const results = roots.map((from) => installSkills(from, targetFolder(values), { force: values.force, dryRun }));
    const merged = {
      target: results[0]?.target,
      installed: results.flatMap((r) => r.installed),
      upToDate: results.flatMap((r) => r.upToDate),
      skipped: results.flatMap((r) => r.skipped),
    };
    return console.log(JSON.stringify({ dryRun: Boolean(dryRun), ...merged }, null, 2));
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
