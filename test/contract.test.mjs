// Wire contract of the real server binary, spoken as raw JSON-RPC over stdio, for both protocol eras.
import assert from "node:assert/strict";
import path from "node:path";
import { after, before, test } from "node:test";
import { fileURLToPath } from "node:url";
import { connect, initialize, MODERN_META } from "../src/rpc.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SERVER = path.join(ROOT, "bin", "mcp-server.mjs");

// The whole active catalog, listed on purpose: adding or restoring a skill has to change this line.
const ACTIVE = [
  "agent-rules-authoring",
  "ai-evals",
  "delegating-work",
  "designing-changes",
  "engineering-principles",
  "executing-plans",
  "formal-verification",
  "poteto-mode",
  "principle-fix-root-causes",
  "principle-migrate-callers-then-delete-legacy-apis",
  "reviewing-changes",
  "session-diagnosis",
  "shipping-changes",
  "skill-creation-workflow",
  "technical-writing",
  "test-driven-development",
  "verifying-work",
  "writing-plans",
];

/** @type {import("../src/rpc.mjs").Connection} */
let legacy;
before(async () => {
  legacy = connect(SERVER);
  await initialize(legacy, "2025-11-25");
});
after(() => legacy.close());

const call = (/** @type {string} */ name, /** @type {object} */ args) =>
  legacy.request("tools/call", { name, arguments: args });

test("the tool surface is the four read-only skill tools", async () => {
  const { result } = await legacy.request("tools/list");
  assert.deepEqual(result.tools.map((/** @type {any} */ t) => t.name).sort(), [
    "get_skill",
    "list_skills",
    "read_skill_file",
    "search_skills",
  ]);
  assert.ok(
    result.tools.every(
      (/** @type {any} */ t) => t.annotations.readOnlyHint === true && t.annotations.destructiveHint === false,
    ),
  );
});

test("only the two active skills are discoverable, on every surface", async () => {
  const prompts = await legacy.request("prompts/list");
  assert.deepEqual(prompts.result.prompts.map((/** @type {any} */ p) => p.name).sort(), ACTIVE);
  const resources = await legacy.request("resources/list");
  assert.deepEqual(resources.result.resources.map((/** @type {any} */ r) => r.name).sort(), ACTIVE);
  const listed = await call("list_skills", {});
  assert.deepEqual(
    listed.result.structuredContent.skills.map((/** @type {any} */ s) => s.name),
    ACTIVE,
  );
});

test("every active skill loads with their instructions and bundled files", async () => {
  for (const name of ACTIVE) {
    const loaded = await call("get_skill", { name });
    assert.match(loaded.result.content[0].text, new RegExp(`name: ${name}`));
    assert.match(loaded.result.content[0].text, /references\/sources\.md/);
    const file = await call("read_skill_file", { name, path: "references/sources.md" });
    assert.ok(file.result.content[0].text.length > 100);
  }
  const prompt = await legacy.request("prompts/get", {
    name: "agent-rules-authoring",
    arguments: { context: "audit AGENTS.md" },
  });
  assert.match(prompt.result.messages[0].content.text, /audit AGENTS\.md/);
  const bare = await legacy.request("prompts/get", { name: "skill-creation-workflow" });
  assert.match(bare.result.messages[0].content.text, /Skill Creation Workflow/);
});

test("an archived or unknown skill is an error, not content", async () => {
  for (const name of ["tdd", "figure-it-out", "../archive", "nope"]) {
    const res = await call("get_skill", { name });
    assert.equal(res.result.isError, true, name);
  }
});

test("reads stay inside the skill folder", async () => {
  for (const bad of [
    "../agent-rules-authoring/SKILL.md",
    "..\\..\\package.json",
    "/etc/passwd",
    "C:\\Windows\\win.ini",
  ]) {
    const res = await call("read_skill_file", { name: "skill-creation-workflow", path: bad });
    assert.equal(res.result.isError, true, bad);
  }
  const viaResource = await legacy.request("resources/read", {
    uri: "skill://agent-rules-authoring/../../package.json",
  });
  assert.ok(viaResource.error);
});

test("search ranks the skill that owns the topic", async () => {
  const res = await call("search_skills", { query: "trigger eval for a skill description" });
  assert.equal(res.result.structuredContent.matches[0].name, "skill-creation-workflow");
  const rules = await call("search_skills", { query: "CLAUDE.md rules" });
  assert.equal(rules.result.structuredContent.matches[0].name, "agent-rules-authoring");
});

test("unexpected arguments are rejected", async () => {
  const res = await call("get_skill", { name: ACTIVE[0], include_references: true });
  assert.ok(res.error || res.result.isError);
});

test("an unknown protocol version negotiates a legacy revision that has initialize", async () => {
  const conn = connect(SERVER);
  try {
    const { result } = await initialize(conn, "2099-01-01");
    assert.equal(result.protocolVersion, "2025-11-25");
    assert.equal(result.serverInfo.name, "dev-dbs-skills");
  } finally {
    conn.close();
  }
});

test("a 2026-07-28 client is served without initialize", async () => {
  const conn = connect(SERVER);
  try {
    const found = await conn.request("server/discover", { _meta: MODERN_META });
    assert.deepEqual(found.result.supportedVersions, ["2026-07-28"]);
    const skills = await conn.request("skills/list", { _meta: MODERN_META });
    assert.deepEqual(skills.result.skills.map((/** @type {any} */ s) => s.frontmatter.name).sort(), ACTIVE);
  } finally {
    conn.close();
  }
});
