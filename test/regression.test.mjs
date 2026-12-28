// Defects found by the non-author review, each held here.
import assert from "node:assert/strict";
import { execFileSync, spawn, spawnSync } from "node:child_process";
import { cpSync, lstatSync, mkdirSync, mkdtempSync, readdirSync, rmSync, symlinkSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { after, test } from "node:test";
import { openCatalog } from "../src/catalog.mjs";
import { checkRepository, walk } from "../src/check.mjs";
import { installSkills } from "../src/install.mjs";
import { ROOT, SKILLS_DIR } from "../src/paths.mjs";
import { syncClone } from "../src/sync.mjs";

const tmp = mkdtempSync(path.join(os.tmpdir(), "dbs-regression-"));
after(() => rmSync(tmp, { recursive: true, force: true }));

test("a forced install that cannot replace a folder leaves it whole and leaves no staging folder", async () => {
  const target = path.join(tmp, "locked");
  installSkills(SKILLS_DIR, target, {});
  const skill = path.join(target, "agent-rules-authoring");
  writeFileSync(path.join(skill, "SKILL.md"), "local edit");
  const before = walk(skill).length;
  // A terminal standing inside the folder locks it on Windows.
  const holder = spawn(process.execPath, ["-e", "process.stdout.write('up'); setInterval(() => {}, 1000)"], {
    cwd: path.join(skill, "references"),
  });
  await new Promise((resolve) => holder.stdout.once("data", resolve));
  try {
    installSkills(SKILLS_DIR, target, { force: true });
  } catch (error) {
    assert.match(String(error), /EPERM|EBUSY|EACCES/);
  } finally {
    holder.kill();
    await new Promise((resolve) => holder.once("close", resolve));
  }
  assert.equal(walk(skill).length, before);
  assert.deepEqual(readdirSync(target).sort(), ["agent-rules-authoring", "ai-evals", "skill-creation-workflow"]);
});

test("a dangling skill link is left alone without force", () => {
  const target = path.join(tmp, "linked");
  mkdirSync(target);
  const link = path.join(target, "agent-rules-authoring");
  symlinkSync(path.join(tmp, "unmounted"), link, "junction");
  assert.deepEqual(installSkills(SKILLS_DIR, target, {}).skipped, ["agent-rules-authoring"]);
  assert.ok(lstatSync(link).isSymbolicLink());
});

test("sync refuses to report success on a clone that is not at origin/main", () => {
  const origin = path.join(tmp, "origin.git");
  const clone = path.join(tmp, "ahead");
  const git = (/** @type {string[]} */ ...args) =>
    execFileSync("git", ["-c", "user.email=t@example.com", "-c", "user.name=t", ...args], { stdio: "pipe" });
  git("init", "-q", "--bare", "-b", "main", origin);
  git("clone", "-q", origin, clone);
  git("-C", clone, "commit", "-q", "--allow-empty", "-m", "base");
  git("-C", clone, "push", "-q", "origin", "main");
  git("-C", clone, "commit", "-q", "--allow-empty", "-m", "local only");
  assert.throws(() => syncClone(clone), /not at origin\/main/);
});

test("doctor passes on the files a package install has", () => {
  const packed = path.join(tmp, "packed");
  for (const entry of ["bin", "src", "skills", ".claude-plugin", "package.json", "README.md", "NOTICE.md", "LICENSE"]) {
    cpSync(path.join(ROOT, entry), path.join(packed, entry), { recursive: true });
  }
  symlinkSync(path.join(ROOT, "node_modules"), path.join(packed, "node_modules"), "junction");
  const run = spawnSync(process.execPath, [path.join(packed, "bin", "cli.mjs"), "doctor"], { encoding: "utf8" });
  assert.equal(run.status, 0, run.stderr);
});

test("punctuation does not change search results, and disclaimed topics do not score", async () => {
  const catalog = await openCatalog(SKILLS_DIR);
  assert.deepEqual(await catalog.search("trigger eval?", 5), await catalog.search("trigger eval", 5));
  assert.deepEqual(await catalog.search("curation", 5), []);
});

test("a broken link with a title is still broken", async () => {
  const root = path.join(tmp, "titled");
  cpSync(path.join(ROOT, "skills"), path.join(root, "skills"), { recursive: true });
  cpSync(path.join(ROOT, "package.json"), path.join(root, "package.json"));
  cpSync(path.join(ROOT, ".claude-plugin"), path.join(root, ".claude-plugin"), { recursive: true });
  writeFileSync(path.join(root, "A.md"), '[x](missing.md "Title")\n');
  assert.match((await checkRepository(root)).join("\n"), /A\.md: link `missing\.md`/);
});

test("the bundled Python checks fail on a target that holds no skill, instead of passing silently", () => {
  const scripts = path.join(SKILLS_DIR, "skill-creation-workflow", "scripts");
  const python = process.platform === "win32" ? "python" : "python3";
  const empty = path.join(tmp, "no-skills");
  mkdirSync(empty, { recursive: true });
  for (const script of ["check_frontmatter_strict.py", "check_skill_lint.py"]) {
    for (const target of [empty, path.join(tmp, "nope")]) {
      const run = spawnSync(python, [path.join(scripts, script), target], { encoding: "utf8" });
      assert.equal(run.status, 2, `${script} ${target}: ${run.stdout}`);
      assert.match(run.stdout + run.stderr, /no SKILL\.md/);
    }
  }
});
