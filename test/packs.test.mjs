// Domain packs (ADR 0008): opt-in, checked like the core, and every left-out source has a destination.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { test } from "node:test";
import { openCatalog } from "../src/catalog.mjs";
import { checkRepository } from "../src/check.mjs";
import { packNames, ROOT, skillRoots } from "../src/paths.mjs";
import { connect, initialize } from "../src/rpc.mjs";

const skill = (/** @type {string} */ name, description = "Use when testing.") =>
  `---\nname: ${name}\ndescription: ${description}\n---\n\n# ${name}\n`;

function repo(/** @type {Record<string, string>} */ files) {
  const root = mkdtempSync(path.join(os.tmpdir(), "dbs-packs-"));
  const base = {
    "package.json": '{"version":"1.0.0"}',
    ".claude-plugin/marketplace.json":
      '{"metadata":{"version":"1.0.0"},"plugins":[{"name":"c","skills":["./skills"]},{"name":"w","skills":["./packs/web/skills"]}]}',
    "skills/good/SKILL.md": skill("good"),
    "packs/web/skills/react/SKILL.md": skill("react"),
  };
  for (const [file, content] of Object.entries({ ...base, ...files })) {
    mkdirSync(path.dirname(path.join(root, file)), { recursive: true });
    writeFileSync(path.join(root, file), content);
  }
  return root;
}

async function problemsOf(/** @type {Record<string, string>} */ files) {
  const root = repo(files);
  try {
    return (await checkRepository(root)).join("\n");
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
}

test("a catalog over several roots lists and reads all of them, and rejects a repeated name", async () => {
  const root = repo({});
  const core = path.join(root, "skills");
  const web = path.join(root, "packs/web/skills");
  const catalog = await openCatalog([core, web]);
  assert.deepEqual(
    catalog.list().map((s) => s.name),
    ["good", "react"],
  );
  assert.match(await catalog.read("react", "SKILL.md"), /# react/);
  mkdirSync(path.join(web, "good"));
  writeFileSync(path.join(web, "good/SKILL.md"), skill("good"));
  await assert.rejects(openCatalog([core, web]), /good/);
  rmSync(root, { recursive: true, force: true });
});

test("skillRoots adds only the packs asked for and names an unknown one", () => {
  const root = repo({});
  assert.deepEqual(skillRoots(root, []), [path.join(root, "skills")]);
  assert.deepEqual(skillRoots(root, ["all"]), skillRoots(root, ["web"]));
  assert.equal(skillRoots(root, ["web"]).length, 2);
  assert.throws(() => skillRoots(root, ["nope"]), /nope.*web/);
  rmSync(root, { recursive: true, force: true });
});

test("pack skills are checked like core ones", async () => {
  assert.equal(await problemsOf({}), "");
  assert.match(await problemsOf({ "packs/web/skills/react/r.md": "[x](gone.md)\n" }), /react\/r\.md.*does not resolve/);
  assert.match(
    await problemsOf({ "packs/web/skills/good/SKILL.md": skill("good") }),
    /good: the name is used in more than one place/,
  );
  const long = `Use when ${"x".repeat(900)}.`;
  const many = Object.fromEntries(["a", "b", "c", "d"].map((n) => [`packs/web/skills/${n}/SKILL.md`, skill(n, long)]));
  assert.match(await problemsOf(many), /pack web: descriptions total \d+ characters \(limit 3000\)/);
  assert.match(await problemsOf({ "packs/cli/skills/sh/SKILL.md": skill("sh") }), /pack cli has no plugin/);
});

test("the server serves a pack only when asked", async () => {
  const [pack] = packNames(ROOT);
  assert.ok(pack, "the repository has packs");
  const names = async (/** @type {string[]} */ args) => {
    const server = connect(path.join(ROOT, "bin", "mcp-server.mjs"), args);
    try {
      await initialize(server, "2025-11-25");
      const prompts = await server.request("prompts/list");
      return prompts.result.prompts.map((/** @type {{ name: string }} */ p) => p.name);
    } finally {
      server.close();
    }
  };
  const core = await names([]);
  const withPack = await names(["--packs", pack]);
  assert.ok(withPack.length > core.length);
  for (const name of core) assert.ok(withPack.includes(name));
});

test("every left-out source skill has a destination that exists, or a reason", () => {
  const read = (/** @type {string} */ file) => readFileSync(path.join(ROOT, file), "utf8").split(/\r?\n/);
  const carried = new Set(
    read("docs/parity/ledger.tsv").map((line) => line.match(/^upstream\/[a-z]+\/skills\/([^/]+)\//)?.[1]),
  );
  const expected = new Set(
    read("docs/explanation/ecc-triage.md")
      .map((line) => line.match(/^\| ([a-z0-9-]+) \| OUT \|/)?.[1])
      .filter(Boolean)
      .map((name) => `upstream/ecc/skills/${name}/SKILL.md`),
  );
  for (const line of read("docs/explanation/full-read-verdicts.tsv")) {
    const [file = "", verdict] = line.split("\t");
    const name = file.split("/").at(-2) ?? "";
    if (verdict === "OUT" && file.endsWith("/SKILL.md") && !/^upstream\/(pstack|superpowers)\//.test(file)) {
      if (!carried.has(name)) expected.add(file);
    }
  }
  const rows = read("docs/packs/ledger.tsv")
    .slice(1)
    .filter(Boolean)
    .map((line) => line.split("\t"));
  const sources = new Set(rows.map(([source]) => source));
  assert.deepEqual(
    [...expected].filter((source) => !sources.has(source)),
    [],
  );
  for (const [source = "", destination = "", reason = ""] of rows) {
    assert.ok(existsSync(path.join(ROOT, source)), `${source} does not exist`);
    if (destination === "-") assert.ok(reason.length > 10, `${source}: dropped without a reason`);
    else {
      const [area = "", name = ""] = destination.split("/");
      const folder = area === "core" ? `skills/${name}` : `packs/${area}/skills/${name}`;
      assert.ok(existsSync(path.join(ROOT, folder, "SKILL.md")), `${source}: ${folder} does not exist`);
    }
  }
});

test("installing many packs warns that the host listing gets crowded", () => {
  const target = mkdtempSync(path.join(os.tmpdir(), "dbs-warn-"));
  const install = (/** @type {string} */ pack) =>
    spawnSync(
      process.execPath,
      [path.join(ROOT, "bin", "cli.mjs"), "install", "--target", target, "--pack", pack, "--dry-run"],
      { encoding: "utf8" },
    );
  const all = install("all");
  assert.equal(all.status, 0, all.stderr);
  assert.match(all.stderr, /descriptions.*stop loading/);
  assert.equal(install("web").stderr, "");
  rmSync(target, { recursive: true, force: true });
});
