import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { createMcpHandler } from "../src/mcp-core.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PACK_ROOT = path.resolve(__dirname, "..");

// The catalog size is whatever is on disk: adding or removing a skill needs no edit here.
function countSkills(dir = path.join(PACK_ROOT, "skills")) {
  let n = 0;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;
    const child = path.join(dir, entry.name);
    n += fs.existsSync(path.join(child, "SKILL.md")) ? 1 : countSkills(child);
  }
  return n;
}
const SKILL_COUNT = countSkills();

test("MCP initialize, tools/list, resources/list, and prompts/list expose every skill", async () => {
  const handle = createMcpHandler(PACK_ROOT);

  const init = await handle({
    jsonrpc: "2.0",
    id: 1,
    method: "initialize",
    params: { protocolVersion: "2025-03-26", capabilities: {}, clientInfo: { name: "test", version: "1.0.0" } },
  });
  assert.equal(init.result.protocolVersion, "2025-03-26");
  assert.equal(init.result.serverInfo.name, "dev-dbs-skills");
  assert.ok(init.result.capabilities.tools);
  assert.ok(init.result.capabilities.resources);
  assert.ok(init.result.capabilities.prompts);

  const notif = await handle({ jsonrpc: "2.0", method: "notifications/initialized" });
  assert.equal(notif, null);

  const toolsRes = await handle({ jsonrpc: "2.0", id: 2, method: "tools/list" });
  const toolNames = toolsRes.result.tools.map((t) => t.name);
  assert.deepEqual(toolNames, [
    "list_skills",
    "search_skills",
    "get_skill",
    "read_skill_file",
    "install_skills",
    "check_installed_skills",
  ]);

  // Every skill name a tool description offers as an example must exist, or agents copying it get an error.
  const listed = new Set((await handle({ jsonrpc: "2.0", id: 20, method: "tools/call", params: { name: "list_skills", arguments: {} } })).result.structuredContent.skills.map((s) => s.name));
  const getSkill = toolsRes.result.tools.find((t) => t.name === "get_skill");
  const examples = [...getSkill.inputSchema.properties.name.description.matchAll(/'([a-z0-9-]+)'/g)].map((m) => m[1]);
  assert.ok(examples.length > 0);
  for (const name of examples) assert.ok(listed.has(name), `get_skill example '${name}' is not a skill`);

  const listCall = await handle({ jsonrpc: "2.0", id: 3, method: "tools/call", params: { name: "list_skills", arguments: {} } });
  assert.equal(listCall.result.structuredContent.count, SKILL_COUNT);

  const resourcesRes = await handle({ jsonrpc: "2.0", id: 4, method: "resources/list" });
  assert.equal(resourcesRes.result.resources[0].uri, "skill://index.json");
  assert.equal(resourcesRes.result.resources.length, SKILL_COUNT + 1);

  const promptsRes = await handle({ jsonrpc: "2.0", id: 5, method: "prompts/list" });
  assert.equal(promptsRes.result.prompts.length, SKILL_COUNT);
});

test("MCP skill consumption tools, resources, prompts, and traversal protection", async () => {
  const handle = createMcpHandler(PACK_ROOT);

  const searchRes = await handle({
    jsonrpc: "2.0",
    id: 10,
    method: "tools/call",
    params: { name: "search_skills", arguments: { query: "hexagonal", limit: 5 } },
  });
  assert.equal(searchRes.result.structuredContent.matches[0].name, "architect");

  // A multi-word query that a description states as a phrase must outrank a skill whose name only shares one word.
  const phraseRes = await handle({
    jsonrpc: "2.0",
    id: 101,
    method: "tools/call",
    params: { name: "search_skills", arguments: { query: "security audit", limit: 3 } },
  });
  assert.equal(phraseRes.result.structuredContent.matches[0].name, "interrogate");

  // Filler words add no signal, and a short term such as "pr" must match a whole word, not "practice".
  const sentenceRes = await handle({
    jsonrpc: "2.0",
    id: 102,
    method: "tools/call",
    params: { name: "search_skills", arguments: { query: "review this pr", limit: 3 } },
  });
  assert.equal(sentenceRes.result.structuredContent.matches[0].name, "interrogate");

  const getRes = await handle({
    jsonrpc: "2.0",
    id: 11,
    method: "tools/call",
    params: { name: "get_skill", arguments: { name: "sharpen" } },
  });
  assert.match(getRes.result.content[0].text, /sharpen/);
  assert.doesNotMatch(getRes.result.content[0].text, /disable-model-invocation/);

  const readRef = await handle({
    jsonrpc: "2.0",
    id: 12,
    method: "tools/call",
    params: { name: "read_skill_file", arguments: { name: "architect", path: "references/architecture-styles-and-components.md" } },
  });
  assert.match(readRef.result.content[0].text, /Modular Monolith/);

  const traversalRes = await handle({
    jsonrpc: "2.0",
    id: 13,
    method: "tools/call",
    params: { name: "read_skill_file", arguments: { name: "architect", path: "../../package.json" } },
  });
  assert.equal(traversalRes.result.isError, true);
  assert.match(traversalRes.result.content[0].text, /Path traversal rejected/);

  const resRead = await handle({
    jsonrpc: "2.0",
    id: 14,
    method: "resources/read",
    params: { uri: "skill://index.json" },
  });
  const indexPayload = JSON.parse(resRead.result.contents[0].text);
  assert.equal(indexPayload.count, SKILL_COUNT);

  const promptRes = await handle({
    jsonrpc: "2.0",
    id: 15,
    method: "prompts/get",
    params: { name: "poteto-mode", arguments: { context: "Build billing webhook pipeline" } },
  });
  assert.match(promptRes.result.messages[0].content.text, /Build billing webhook pipeline/);
});

test("MCP install_skills and check_installed_skills handle dry_run, idempotency, force, and SHA-256 verification", async () => {
  const handle = createMcpHandler(PACK_ROOT);
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "dev-dbs-mcp-test-"));

  try {
    const dryRun = await handle({
      jsonrpc: "2.0",
      id: 20,
      method: "tools/call",
      params: {
        name: "install_skills",
        arguments: { skills: ["poteto-mode", "sharpen"], project_dir: tmpDir, agent: "antigravity", dry_run: true },
      },
    });
    assert.deepEqual(dryRun.result.structuredContent.installed, ["poteto-mode", "sharpen"]);
    assert.equal(fs.existsSync(path.join(tmpDir, ".agents", "skills", "poteto-mode")), false);

    const firstInstall = await handle({
      jsonrpc: "2.0",
      id: 21,
      method: "tools/call",
      params: {
        name: "install_skills",
        arguments: { skills: ["poteto-mode", "sharpen"], project_dir: tmpDir, agent: "antigravity" },
      },
    });
    assert.equal(firstInstall.result.structuredContent.ok, true);
    assert.deepEqual(firstInstall.result.structuredContent.installed, ["poteto-mode", "sharpen"]);
    assert.ok(fs.existsSync(path.join(tmpDir, ".agents", "skills", "poteto-mode", "SKILL.md")));

    const repeatInstall = await handle({
      jsonrpc: "2.0",
      id: 22,
      method: "tools/call",
      params: {
        name: "install_skills",
        arguments: { skills: ["poteto-mode", "sharpen"], project_dir: tmpDir, agent: "antigravity" },
      },
    });
    assert.deepEqual(repeatInstall.result.structuredContent.upToDate, ["poteto-mode", "sharpen"]);

    const installedFile = path.join(tmpDir, ".agents", "skills", "poteto-mode", "SKILL.md");
    fs.appendFileSync(installedFile, "\n<!-- local edit -->\n", "utf8");

    const skippedInstall = await handle({
      jsonrpc: "2.0",
      id: 23,
      method: "tools/call",
      params: {
        name: "install_skills",
        arguments: { skills: ["poteto-mode", "sharpen"], project_dir: tmpDir, agent: "antigravity", force: false },
      },
    });
    assert.deepEqual(skippedInstall.result.structuredContent.skipped, ["poteto-mode"]);

    const forcedInstall = await handle({
      jsonrpc: "2.0",
      id: 24,
      method: "tools/call",
      params: {
        name: "install_skills",
        arguments: { skills: ["poteto-mode", "sharpen"], project_dir: tmpDir, agent: "antigravity", force: true },
      },
    });
    assert.equal(forcedInstall.result.structuredContent.ok, true);
    assert.deepEqual(forcedInstall.result.structuredContent.overwritten, ["poteto-mode"]);

    const checkRes = await handle({
      jsonrpc: "2.0",
      id: 25,
      method: "tools/call",
      params: {
        name: "check_installed_skills",
        arguments: { target_dir: path.join(tmpDir, ".agents", "skills") },
      },
    });
    assert.equal(checkRes.result.structuredContent.ok, true);
    assert.equal(checkRes.result.structuredContent.checkedCount, 2);
    assert.ok(checkRes.result.structuredContent.warnings.length > 0);

    const strictCheck = await handle({
      jsonrpc: "2.0",
      id: 26,
      method: "tools/call",
      params: {
        name: "check_installed_skills",
        arguments: { target_dir: path.join(tmpDir, ".agents", "skills"), strict_cross_refs: true },
      },
    });
    assert.equal(strictCheck.result.structuredContent.ok, false);
    assert.ok(strictCheck.result.structuredContent.problems.length > 0);

    const packCheck = await handle({
      jsonrpc: "2.0",
      id: 27,
      method: "tools/call",
      params: { name: "check_installed_skills", arguments: {} },
    });
    assert.equal(packCheck.result.structuredContent.ok, true);
    assert.equal(packCheck.result.structuredContent.checkedCount, SKILL_COUNT);
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

test("bin/mcp-server.mjs handles JSON-RPC over real stdio", async () => {
  const child = spawn(process.execPath, [path.join(PACK_ROOT, "bin", "mcp-server.mjs")], {
    cwd: PACK_ROOT,
    stdio: ["pipe", "pipe", "pipe"],
  });

  let stdout = "";
  let stderr = "";
  child.stdout.on("data", (chunk) => {
    stdout += chunk.toString("utf8");
  });
  child.stderr.on("data", (chunk) => {
    stderr += chunk.toString("utf8");
  });

  child.stdin.write(`${JSON.stringify({ jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2024-11-05" } })}\n`);
  child.stdin.write(`${JSON.stringify({ jsonrpc: "2.0", method: "notifications/initialized" })}\n`);
  child.stdin.write(`${JSON.stringify({ jsonrpc: "2.0", id: 2, method: "ping" })}\n`);
  child.stdin.write(`${JSON.stringify({ jsonrpc: "2.0", id: 3, method: "unknown/method" })}\n`);
  child.stdin.end();

  const exitCode = await new Promise((resolve) => child.on("close", resolve));
  assert.equal(exitCode, 0, `stderr: ${stderr}`);

  const lines = stdout
    .trim()
    .split(/\r?\n/)
    .map((line) => JSON.parse(line));
  assert.equal(lines.length, 3);
  assert.equal(lines[0].id, 1);
  assert.equal(lines[0].result.serverInfo.name, "dev-dbs-skills");
  assert.equal(lines[1].id, 2);
  assert.deepEqual(lines[1].result, {});
  assert.equal(lines[2].id, 3);
  assert.equal(lines[2].error.code, -32601);
});

test("Category and scope layout: catalog reports scope/category, installs are flat, duplicate names are rejected", async () => {
  const { loadCatalog, installSkills, checkSkillsFolder } = await import("../src/mcp-core.mjs");
  const arch = loadCatalog(PACK_ROOT).find((s) => s.name === "architect");
  assert.equal(arch.scope, "01-dev");
  assert.equal(arch.category, "architecture");
  assert.equal(arch.path, "skills/01-dev/architecture/architect");

  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "dev-dbs-layout-"));
  try {
    const res = installSkills(PACK_ROOT, { targetDir: tmpDir, skills: ["architect", "tdd"] });
    assert.equal(res.ok, true, res.problems.join("; "));
    assert.ok(fs.existsSync(path.join(tmpDir, "architect", "SKILL.md")));
    assert.ok(fs.existsSync(path.join(tmpDir, "tdd", "SKILL.md")));
    assert.ok(!fs.existsSync(path.join(tmpDir, "architecture")));

    fs.mkdirSync(path.join(tmpDir, "extra"));
    fs.cpSync(path.join(tmpDir, "tdd"), path.join(tmpDir, "extra", "tdd"), { recursive: true });
    const check = checkSkillsFolder(PACK_ROOT, tmpDir, { strictCrossRefs: false });
    assert.ok(check.problems.some((p) => p.startsWith("tdd: skill name used by more than one folder")));
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

test("Sub-MCP isolation: scoped handler exposes only its numbered scope and rejects cross-scope reads", async () => {
  const { listScopes } = await import("../src/mcp-core.mjs");
  const scopes = listScopes(PACK_ROOT);
  assert.ok(scopes.some((s) => s.scope === "01-dev"));
  assert.ok(scopes.some((s) => s.scope === "02-media-and-video"));

  const devHandle = createMcpHandler(PACK_ROOT, { scope: "01-dev" });
  const devInit = await devHandle({ jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-03-26" } });
  assert.equal(devInit.result.serverInfo.name, "dev-dbs-skills-01-dev");

  const devList = await devHandle({ jsonrpc: "2.0", id: 2, method: "tools/call", params: { name: "list_skills", arguments: {} } });
  assert.ok(devList.result.structuredContent.skills.every((s) => s.scope === "01-dev"));

  const mediaHandle = createMcpHandler(PACK_ROOT, { scope: "02-media-and-video" });
  const mediaInit = await mediaHandle({ jsonrpc: "2.0", id: 3, method: "initialize", params: { protocolVersion: "2025-03-26" } });
  assert.equal(mediaInit.result.serverInfo.name, "dev-dbs-skills-02-media-and-video");

  const crossGet = await mediaHandle({
    jsonrpc: "2.0",
    id: 4,
    method: "tools/call",
    params: { name: "get_skill", arguments: { name: "architect" } },
  });
  assert.equal(crossGet.result.isError, true);
  assert.match(crossGet.result.content[0].text, /Skill not found in scope '02-media-and-video': architect/);
});

test("bin/mcp-01-dev.mjs runs scoped stdio sub-MCP", async () => {
  const child = spawn(process.execPath, [path.join(PACK_ROOT, "bin", "mcp-01-dev.mjs")], {
    cwd: PACK_ROOT,
    stdio: ["pipe", "pipe", "pipe"],
  });
  let stdout = "";
  let stderr = "";
  child.stdout.on("data", (chunk) => {
    stdout += chunk.toString("utf8");
  });
  child.stderr.on("data", (chunk) => {
    stderr += chunk.toString("utf8");
  });
  child.stdin.write(`${JSON.stringify({ jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-03-26" } })}\n`);
  child.stdin.end();
  const exitCode = await new Promise((resolve) => child.on("close", resolve));
  assert.equal(exitCode, 0, `stderr: ${stderr}`);
  const [initRes] = stdout.trim().split(/\r?\n/).map((l) => JSON.parse(l));
  assert.equal(initRes.result.serverInfo.name, "dev-dbs-skills-01-dev");
});

test("Hardened JSON-RPC notifications, pagination cursors, scope filtering, and link-escape check", async () => {
  const { checkSkillsFolder, listScopes } = await import("../src/mcp-core.mjs");
  const handle = createMcpHandler(PACK_ROOT);

  // Notifications (no id) must return null even for ping/tools/list
  assert.equal(await handle({ jsonrpc: "2.0", method: "ping" }), null);
  assert.equal(await handle({ jsonrpc: "2.0", method: "tools/list" }), null);

  // Non-object requests return -32600
  const arrErr = await handle([]);
  assert.equal(arrErr.error.code, -32600);

  // Strict cursor validation rejects "10abc" and "-1", accepts "0" -> nextCursor "50"
  const page0 = await handle({ jsonrpc: "2.0", id: 30, method: "tools/call", params: { name: "list_skills", arguments: { cursor: "0" } } });
  assert.equal(page0.result.structuredContent.count, 50);
  assert.equal(page0.result.structuredContent.nextCursor, "50");

  const badCursor = await handle({ jsonrpc: "2.0", id: 31, method: "tools/call", params: { name: "list_skills", arguments: { cursor: "10abc" } } });
  assert.equal(badCursor.result.isError, true);
  assert.match(badCursor.result.content[0].text, /Invalid pagination cursor/);

  // Optional scope/category filtering on list_skills and search_skills
  const sbList = await handle({ jsonrpc: "2.0", id: 32, method: "tools/call", params: { name: "list_skills", arguments: { scope: "06-second-brain" } } });
  assert.ok(sbList.result.structuredContent.skills.length > 0);
  assert.ok(sbList.result.structuredContent.skills.every((s) => s.scope === "06-second-brain"));

  // checkSkillsFolder rejects Markdown links escaping the skill folder
  const tmpRoot = fs.mkdtempSync(path.join(os.tmpdir(), "mcp-escape-"));
  try {
    const skillDir = path.join(tmpRoot, "demo-skill");
    fs.mkdirSync(skillDir, { recursive: true });
    fs.writeFileSync(path.join(tmpRoot, "secret.txt"), "secret\n", "utf8");
    fs.writeFileSync(
      path.join(skillDir, "SKILL.md"),
      "---\nname: demo-skill\ndescription: \"Demo skill for escape test.\"\n---\n\nSee [leak](../secret.txt).\n",
      "utf8",
    );
    const rep = checkSkillsFolder(PACK_ROOT, tmpRoot, { strictCrossRefs: false });
    assert.equal(rep.ok, false);
    assert.ok(rep.problems.some((p) => p.includes("escapes the skill folder")));
  } finally {
    fs.rmSync(tmpRoot, { recursive: true, force: true });
  }

  // Every numbered scope has a bin/mcp-<scope>.mjs wrapper and package.json bin entry
  const pkg = JSON.parse(fs.readFileSync(path.join(PACK_ROOT, "package.json"), "utf8"));
  for (const { scope } of listScopes(PACK_ROOT)) {
    assert.ok(fs.existsSync(path.join(PACK_ROOT, "bin", `mcp-${scope}.mjs`)), `missing bin/mcp-${scope}.mjs`);
    assert.ok(pkg.bin[`dev-dbs-skills-${scope}`], `missing package.json bin for ${scope}`);
  }
});

test("CLI flags: --version, stdout --help, and dedicated wrapper --scope mismatch rejection", async () => {
  const { spawnSync } = await import("node:child_process");
  const ver = spawnSync(process.execPath, [path.join(PACK_ROOT, "bin", "mcp-server.mjs"), "--version"], { encoding: "utf8" });
  assert.equal(ver.status, 0);
  assert.match(ver.stdout, /^dev-dbs-skills \d+\.\d+\.\d+/);

  const help = spawnSync(process.execPath, [path.join(PACK_ROOT, "bin", "mcp-server.mjs"), "--help"], { encoding: "utf8" });
  assert.equal(help.status, 0);
  assert.match(help.stdout, /Dev\.-DBs-Skills MCP server/);

  const mismatch = spawnSync(process.execPath, [path.join(PACK_ROOT, "bin", "mcp-01-dev.mjs"), "--scope", "02-media-and-video"], { encoding: "utf8" });
  assert.equal(mismatch.status, 2);
  assert.match(mismatch.stderr, /does not accept --scope=02-media-and-video/);
});
