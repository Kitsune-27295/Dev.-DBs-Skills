// Prove this checkout works: runtime, catalog, and a handshake with the real server in both protocol eras.

import { openCatalog } from "./catalog.mjs";
import { checkRepository } from "./check.mjs";
import { ROOT, SERVER, SKILLS_DIR } from "./paths.mjs";
import { connect, initialize, MODERN_META } from "./rpc.mjs";

/** @returns {Promise<string>} The client configuration to register. Throws on the first failure. */
export async function doctor() {
  if (Number(process.versions.node.split(".")[0]) < 22)
    throw new Error(`Node 22 or later is required, found ${process.version}`);
  const problems = await checkRepository(ROOT, { documents: false });
  if (problems.length) throw new Error(problems.join("\n"));
  const expected = (await openCatalog(SKILLS_DIR)).list().map((skill) => skill.name);

  const legacy = connect(SERVER);
  const modern = connect(SERVER);
  try {
    await initialize(legacy, "2025-11-25");
    const prompts = await legacy.request("prompts/list");
    const served = prompts.result.prompts.map((/** @type {{ name: string }} */ p) => p.name).sort();
    if (served.join() !== expected.join()) throw new Error(`server serves ${served}, the folder holds ${expected}`);
    const found = await modern.request("server/discover", { _meta: MODERN_META });
    if (!found.result?.supportedVersions) throw new Error(`server/discover failed: ${JSON.stringify(found.error)}`);
  } finally {
    legacy.close();
    modern.close();
  }

  const config = { mcpServers: { "dev-dbs-skills": { command: "node", args: [SERVER] } } };
  return [
    `OK: Node ${process.version}, ${expected.length} skill(s), legacy and 2026-07-28 handshakes`,
    "Register in a client config:",
    JSON.stringify(config, null, 2),
    `Claude Code: claude mcp add dev-dbs-skills -- node "${SERVER}"`,
  ].join("\n");
}
