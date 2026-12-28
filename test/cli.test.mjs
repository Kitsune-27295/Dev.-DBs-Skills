// install, sync and doctor, against real folders and real git repositories.
import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { after, test } from "node:test";
import { installSkills, targetFolder } from "../src/install.mjs";
import { ROOT, SKILLS_DIR } from "../src/paths.mjs";
import { syncClone } from "../src/sync.mjs";

const SKILL_COUNT = readdirSync(SKILLS_DIR).length;
const tmp = mkdtempSync(path.join(os.tmpdir(), "dbs-cli-"));
after(() => rmSync(tmp, { recursive: true, force: true }));

test("install is idempotent, never overwrites without force, and honours dry run", () => {
  const target = path.join(tmp, "host");
  const installed = () => installSkills(SKILLS_DIR, target, {});
  assert.equal(installSkills(SKILLS_DIR, target, { dryRun: true }).installed.length, SKILL_COUNT);
  assert.equal(existsSync(target), false);
  assert.equal(installed().installed.length, SKILL_COUNT);
  assert.equal(installed().upToDate.length, SKILL_COUNT);
  const edited = path.join(target, "agent-rules-authoring", "SKILL.md");
  writeFileSync(edited, "local edit");
  assert.deepEqual(installed().skipped, ["agent-rules-authoring"]);
  assert.equal(readFileSync(edited, "utf8"), "local edit");
  assert.deepEqual(installSkills(SKILLS_DIR, target, { force: true }).installed, ["agent-rules-authoring"]);
  assert.notEqual(readFileSync(edited, "utf8"), "local edit");
});

test("host folders", () => {
  const home = os.homedir();
  assert.equal(targetFolder({ agent: "claude", user: true }), path.join(home, ".claude", "skills"));
  assert.equal(targetFolder({ agent: "antigravity", user: true }), path.join(home, ".gemini", "config", "skills"));
  assert.equal(targetFolder({ agent: "antigravity", project: tmp }), path.join(tmp, ".agents", "skills"));
  assert.throws(() => targetFolder({ agent: "nope", user: true }), /Unknown agent/);
});

test("sync fast-forwards, refuses a dirty clone, and fails when the clone's check fails", () => {
  const origin = path.join(tmp, "origin.git");
  const work = path.join(tmp, "work");
  const clone = path.join(tmp, "clone");
  const git = (/** @type {string[]} */ ...args) => execFileSync("git", args, { stdio: "pipe" });
  const commit = (/** @type {string} */ file, /** @type {string} */ content) => {
    mkdirSync(path.dirname(path.join(work, file)), { recursive: true });
    writeFileSync(path.join(work, file), content);
    git("-C", work, "add", "--", file);
    git("-C", work, "-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-qm", file);
    git("-C", work, "push", "-q", "origin", "main");
  };
  git("init", "-q", "--bare", "-b", "main", origin);
  git("clone", "-q", origin, work);
  commit("one.txt", "1");
  git("clone", "-q", origin, clone);
  commit("two.txt", "2");
  syncClone(clone);
  assert.ok(existsSync(path.join(clone, "two.txt")));

  writeFileSync(path.join(clone, "one.txt"), "changed");
  assert.throws(() => syncClone(clone), /local changes/);
  git("-C", clone, "checkout", "--", "one.txt");

  commit("bin/cli.mjs", "process.exit(1);\n");
  assert.throws(() => syncClone(clone), /check failed/);
  assert.throws(() => syncClone(path.join(tmp, "nowhere")), /not a git clone/);
});

test("doctor passes on this checkout", () => {
  const run = spawnSync(process.execPath, [path.join(ROOT, "bin", "cli.mjs"), "doctor"], { encoding: "utf8" });
  assert.equal(run.status, 0, run.stdout + run.stderr);
  assert.match(run.stdout, new RegExp(`${SKILL_COUNT} skill\\(s\\)`));
  assert.match(run.stdout, /mcpServers/);
});
