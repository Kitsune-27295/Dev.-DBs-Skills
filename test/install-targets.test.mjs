import assert from "node:assert/strict";
import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { INSTALL_HOSTS, createMcpHandler, installSkills, resolveInstallTarget } from "../src/mcp-core.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PACK_ROOT = path.resolve(__dirname, "..");

// Expected folders, from the vendor docs cited in
// skills/cloud-native-ai/agent-config-migration/references/harness-install-matrix.md.
const EXPECTED_PROJECT = {
  claude: ".claude/skills",
  antigravity: ".agents/skills",
  agents: ".agents/skills",
  codex: ".agents/skills",
  cursor: ".cursor/skills",
  copilot: ".github/skills",
  devin: ".devin/skills",
  dsh: ".dsh/skills",
  gemini: ".gemini/skills",
  grok: ".grok/skills",
  hermes: ".hermes/skills",
  kiro: ".kiro/skills",
  opencode: ".opencode/skills",
  qoder: ".qoder/skills",
  rovodev: ".rovodev/skills",
  vibe: ".vibe/skills",
};
const EXPECTED_USER = {
  claude: ".claude/skills",
  antigravity: ".gemini/config/skills",
  agents: ".agents/skills",
  codex: ".agents/skills",
  cursor: ".cursor/skills",
  copilot: ".copilot/skills",
  dsh: ".dsh/skills",
  gemini: ".gemini/skills",
  grok: ".grok/skills",
  hermes: ".hermes/skills",
  kiro: ".kiro/skills",
  opencode: ".config/opencode/skills",
  qoder: ".qoder/skills",
  rovodev: ".rovodev/skills",
  vibe: ".vibe/skills",
};

function withEnv(overrides, fn) {
  const saved = {};
  for (const key of Object.keys(overrides)) {
    saved[key] = process.env[key];
    if (overrides[key] === undefined) delete process.env[key];
    else process.env[key] = overrides[key];
  }
  try {
    return fn();
  } finally {
    for (const [key, value] of Object.entries(saved)) {
      if (value === undefined) delete process.env[key];
      else process.env[key] = value;
    }
  }
}

function tempDir(prefix) {
  return fs.realpathSync.native(fs.mkdtempSync(path.join(os.tmpdir(), prefix)));
}

test("every supported host resolves to its documented project folder", () => {
  assert.deepEqual(Object.keys(INSTALL_HOSTS).sort(), Object.keys(EXPECTED_PROJECT).sort());
  const project = path.resolve("some-project");
  for (const [agent, rel] of Object.entries(EXPECTED_PROJECT)) {
    assert.equal(resolveInstallTarget({ agent, projectDir: project }), path.join(project, ...rel.split("/")), agent);
  }
});

test("every supported host resolves to its documented user folder", () => {
  withEnv({ DSH_HOME: undefined }, () => {
    for (const [agent, rel] of Object.entries(EXPECTED_USER)) {
      assert.equal(resolveInstallTarget({ agent, scope: "user" }), path.join(os.homedir(), ...rel.split("/")), agent);
    }
  });
});

test("codex installs into .agents/skills, never .codex/skills", () => {
  const project = path.resolve("p");
  assert.equal(resolveInstallTarget({ agent: "codex", projectDir: project }), path.join(project, ".agents", "skills"));
  assert.equal(resolveInstallTarget({ agent: "codex", scope: "user" }), path.join(os.homedir(), ".agents", "skills"));
  for (const scope of ["project", "user"]) {
    assert.doesNotMatch(resolveInstallTarget({ agent: "codex", scope, projectDir: project }), /[\\/]\.codex[\\/]/);
  }
});

test("devin user folder follows the platform and dsh honours DSH_HOME", () => {
  const roaming = path.resolve("roaming");
  withEnv({ APPDATA: roaming }, () => {
    const expected =
      process.platform === "win32"
        ? path.join(roaming, "devin", "skills")
        : path.join(os.homedir(), ".config", "devin", "skills");
    assert.equal(resolveInstallTarget({ agent: "devin", scope: "user" }), expected);
  });
  const dshHome = path.resolve("dsh-home");
  withEnv({ DSH_HOME: dshHome }, () => {
    assert.equal(resolveInstallTarget({ agent: "dsh", scope: "user" }), path.join(dshHome, "skills"));
  });
});

test("unknown agent is an error; target_dir ignores agent; default stays claude", async () => {
  assert.throws(() => resolveInstallTarget({ agent: "nope", projectDir: "x" }), /Unknown agent: nope/);
  assert.throws(() => resolveInstallTarget({ agent: "toString", projectDir: "x" }), /Unknown agent/);
  assert.equal(resolveInstallTarget({ agent: "nope", targetDir: "abc" }), path.resolve("abc"));
  assert.equal(resolveInstallTarget({ projectDir: path.resolve("d") }), path.join(path.resolve("d"), ".claude", "skills"));

  const handle = createMcpHandler(PACK_ROOT);
  const tools = await handle({ jsonrpc: "2.0", id: 1, method: "tools/list" });
  const agentSchema = tools.result.tools.find((t) => t.name === "install_skills").inputSchema.properties.agent;
  assert.deepEqual([...agentSchema.enum].sort(), Object.keys(EXPECTED_PROJECT).sort());

  const tmpDir = tempDir("dev-dbs-hosts-bad-");
  try {
    const res = await handle({
      jsonrpc: "2.0",
      id: 2,
      method: "tools/call",
      params: { name: "install_skills", arguments: { skills: ["tdd"], project_dir: tmpDir, agent: "nope" } },
    });
    assert.equal(res.result.isError, true);
    assert.match(res.result.content[0].text, /Unknown agent: nope/);
    assert.deepEqual(fs.readdirSync(tmpDir), []);
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

test("new hosts install into their own project folders", () => {
  const tmpDir = tempDir("dev-dbs-hosts-");
  try {
    for (const agent of ["codex", "kiro", "copilot", "gemini"]) {
      const res = installSkills(PACK_ROOT, { agent, projectDir: tmpDir, skills: ["tdd"] });
      assert.equal(res.ok, true, res.problems.join("; "));
      assert.ok(fs.existsSync(path.join(tmpDir, ...EXPECTED_PROJECT[agent].split("/"), "tdd", "SKILL.md")), agent);
    }
    assert.equal(fs.existsSync(path.join(tmpDir, ".codex")), false);
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

function findPython() {
  for (const cmd of [process.env.PYTHON, "python", "python3"].filter(Boolean)) {
    const probe = spawnSync(cmd, ["--version"], { encoding: "utf8" });
    if (probe.status === 0) return cmd;
  }
  return null;
}

function runPython(python, args, env) {
  return new Promise((resolve) => {
    const child = spawn(python, [path.join(PACK_ROOT, "install_skills.py"), ...args], { cwd: PACK_ROOT, env });
    let out = "";
    child.stdout.on("data", (c) => (out += c.toString("utf8")));
    child.stderr.on("data", (c) => (out += c.toString("utf8")));
    child.on("close", (code) => resolve({ code, out }));
  });
}

test("install_skills.py --agent resolves the same folders as the MCP server", async (t) => {
  const python = findPython();
  if (!python) {
    t.skip("python not found");
    return;
  }
  const home = tempDir("dev-dbs-hosts-home-");
  const project = path.join(home, "proj");
  const roaming = path.join(home, "AppData", "Roaming");
  const env = { ...process.env, HOME: home, USERPROFILE: home, APPDATA: roaming };
  delete env.DSH_HOME;
  const norm = (p) => (process.platform === "win32" ? path.resolve(p).toLowerCase() : path.resolve(p));
  try {
    const cases = Object.keys(INSTALL_HOSTS).flatMap((agent) => [
      { agent, args: ["--project", project], scope: "project" },
      { agent, args: ["--user"], scope: "user" },
    ]);
    const results = await Promise.all(
      cases.map((c) => runPython(python, [...c.args, "--agent", c.agent, "--dry-run"], env)),
    );
    const expected = withEnv({ HOME: home, USERPROFILE: home, APPDATA: roaming, DSH_HOME: undefined }, () =>
      cases.map((c) => resolveInstallTarget({ agent: c.agent, scope: c.scope, projectDir: project })),
    );
    cases.forEach((c, i) => {
      const { code, out } = results[i];
      assert.equal(code, 0, `${c.agent} ${c.scope}: ${out}`);
      const match = out.match(/DRY RUN: \d+ skill\(s\) installed into (.+)\s*$/);
      assert.ok(match, `${c.agent} ${c.scope}: ${out.slice(-300)}`);
      assert.equal(norm(match[1].trim()), norm(expected[i]), `${c.agent} ${c.scope}`);
    });
    assert.deepEqual(fs.readdirSync(home), [], "dry run must not write");

    const bad = await runPython(python, ["--project", project, "--agent", "nope", "--dry-run"], env);
    assert.equal(bad.code, 2);
    assert.match(bad.out, /invalid choice: 'nope'/);
  } finally {
    fs.rmSync(home, { recursive: true, force: true });
  }
});
