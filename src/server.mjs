// MCP adapter: four read-only tools and one prompt per skill. Resources and skills/* come from the SDK extension.
import { McpServer } from "@modelcontextprotocol/server";
import * as z from "zod";

const READ_ONLY = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };

/** @param {string} text @param {Record<string, unknown>} [structuredContent] */
const reply = (text, structuredContent) => ({
  content: [{ type: /** @type {const} */ ("text"), text }],
  ...(structuredContent ? { structuredContent } : {}),
});

/** @param {Record<string, unknown>} payload */
const json = (payload) => reply(JSON.stringify(payload, null, 2), payload);

/**
 * @param {import("./catalog.mjs").Catalog} catalog
 * @param {string} version
 */
export function createServer(catalog, version) {
  const server = new McpServer(
    { name: "dev-dbs-skills", version },
    {
      instructions: `Serves ${catalog.list().length} agent skills. Find one with list_skills or search_skills, load it with get_skill, then read its bundled files with read_skill_file only when SKILL.md says to.`,
      extensions: [catalog.sdk],
    },
  );
  const skillName = z.string().describe("Exact skill name, as returned by list_skills.");

  server.registerTool(
    "list_skills",
    {
      description: "List the available skills with their descriptions.",
      inputSchema: z.strictObject({
        query: z.string().optional().describe("Keep names or descriptions containing this."),
      }),
      annotations: READ_ONLY,
    },
    async ({ query }) => {
      const wanted = query?.toLowerCase() ?? "";
      const skills = catalog
        .list()
        .filter((s) => s.name.includes(wanted) || s.description.toLowerCase().includes(wanted))
        .map(({ name, description, uri }) => ({ name, description, uri }));
      return json({ skills });
    },
  );

  server.registerTool(
    "search_skills",
    {
      description: "Rank skills for a topic or task, described in English keywords.",
      inputSchema: z.strictObject({ query: z.string().min(1), limit: z.int().min(1).max(100).default(10) }),
      annotations: READ_ONLY,
    },
    async ({ query, limit }) => json({ matches: await catalog.search(query, limit) }),
  );

  server.registerTool(
    "get_skill",
    {
      description: "Load a skill's SKILL.md and the list of its bundled files.",
      inputSchema: z.strictObject({ name: skillName }),
      annotations: READ_ONLY,
    },
    async ({ name }) => reply(await document(catalog, name)),
  );

  server.registerTool(
    "read_skill_file",
    {
      description: "Read one bundled file of a skill.",
      inputSchema: z.strictObject({ name: skillName, path: z.string().describe("A path listed by get_skill.") }),
      annotations: READ_ONLY,
    },
    async ({ name, path }) => reply(await catalog.read(name, path)),
  );

  for (const skill of catalog.list()) {
    server.registerPrompt(
      skill.name,
      {
        description: skill.description,
        argsSchema: z.object({ context: z.string().optional().describe("The task to apply the skill to.") }),
      },
      async ({ context }) => {
        const task = context ? `\n\n## User task context\n${context}` : "";
        return {
          description: skill.description,
          messages: [
            { role: "user", content: { type: "text", text: `${await document(catalog, skill.name)}${task}` } },
          ],
        };
      },
    );
  }

  return server;
}

/** @param {import("./catalog.mjs").Catalog} catalog @param {string} name */
async function document(catalog, name) {
  const body = await catalog.read(name, "SKILL.md");
  const bundled = catalog.get(name).files.filter((file) => file !== "SKILL.md");
  if (!bundled.length) return body;
  return `${body.trimEnd()}\n\n## Bundled files (read with read_skill_file)\n${bundled.map((f) => `- ${f}`).join("\n")}\n`;
}
