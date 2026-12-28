// The scripts bundled with skills run on Linux and macOS (BSD tools, bash 3.2). Windows is not covered here.
import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, mkdtempSync, readdirSync, readFileSync, realpathSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { test } from "node:test";
import { ROOT } from "../src/paths.mjs";

const skip = process.platform === "win32" && "POSIX shell scripts";
const script = (/** @type {string} */ rel) => path.join(ROOT, "skills", rel);
const sh = (/** @type {string[]} */ args, /** @type {string} */ cwd) =>
  spawnSync("bash", args, { cwd, encoding: "utf8", timeout: 60_000 });
const git = (/** @type {string} */ cwd, /** @type {string[]} */ ...args) =>
  execFileSync("git", args, { cwd, encoding: "utf8" }).trim();

function repository() {
  const dir = realpathSync(mkdtempSync(path.join(os.tmpdir(), "dbs-scripts-")));
  git(dir, "init", "-q", "-b", "main");
  git(dir, "config", "user.email", "a@example.invalid");
  git(dir, "config", "user.name", "a");
  writeFileSync(path.join(dir, "a.txt"), "a\n");
  writeFileSync(path.join(dir, "plan.md"), "# Plan\n\n## Task 1: first\n\nDo it.\n\n## Task 2: second\n\nLater.\n");
  git(dir, "add", "-A");
  git(dir, "commit", "-qm", "init");
  return dir;
}

test("every bundled shell script parses", { skip }, () => {
  const shell = readdirSync(path.join(ROOT, "skills"), { recursive: true, encoding: "utf8" })
    .filter((rel) => /[\\/]scripts[\\/]/.test(rel) && !/\.\w+$|[\\/]node_modules[\\/]/.test(rel.replace(/\.sh$/, "")))
    .map((rel) => script(rel))
    .filter((file) => existsSync(file) && /^#!.*\b(ba)?sh\b/.test(readSafe(file)));
  assert.ok(shell.length >= 10, `found ${shell.length}`);
  for (const file of shell) assert.equal(sh(["-n", file], ROOT).stderr, "", file);
});

test("the worktree audit holds unfinished work, spaces in paths included", { skip }, () => {
  const repo = repository();
  const spaced = `${repo} w t`;
  git(repo, "worktree", "add", "-q", spaced, "-b", "feat");
  writeFileSync(path.join(spaced, "b.txt"), "b\n");
  git(spaced, "add", "b.txt");
  const run = sh([script("executing-plans/scripts/worktree-audit.sh"), "-b", "main", repo], repo);
  assert.equal(run.status, 0, run.stderr);
  assert.match(run.stdout, /wip:1\t.*\thold-wip\t.* w t/);
});

test("a task brief and a review package are written for a plan", { skip }, () => {
  const repo = repository();
  const scripts = (/** @type {string} */ name) => script(`executing-plans/scripts/${name}`);
  const base = git(repo, "rev-parse", "HEAD");
  const started = sh([scripts("task-start"), "plan.md", "1"], repo);
  assert.equal(started.status, 0, started.stderr);
  writeFileSync(path.join(repo, "a.txt"), "changed\n");
  git(repo, "commit", "-qam", "change");
  const review = sh([scripts("review-package"), "plan.md", base, "HEAD"], repo);
  assert.equal(review.status, 0, review.stderr);
  const done = sh([scripts("task-done"), "plan.md", "1", base, "--", "true"], repo);
  assert.equal(done.status, 0, done.stderr);
  assert.equal(git(repo, "status", "--porcelain"), "", "the workspace stays out of git status");
});

test("the decision log quotes a formula cell", { skip }, () => {
  const repo = repository();
  const run = sh([script("poteto-mode/scripts/log.sh"), "log.tsv", "p", "=1+1", "why", "e", "ok"], repo);
  assert.equal(run.status, 0, run.stderr);
  assert.match(readSafe(path.join(repo, "log.tsv")), /\t'=1\+1\t/);
});

test("the design companion starts, serves only with its key and stops", { skip }, async () => {
  const repo = repository();
  const started = sh(
    [script("designing-changes/scripts/start-server.sh"), "--project-dir", repo, "--background"],
    repo,
  );
  const info = JSON.parse(started.stdout.trim().split("\n").at(-1) ?? "{}");
  assert.ok(info.url, `${started.stdout}${started.stderr}`);
  const url = new URL(info.url);
  try {
    assert.equal((await fetch(url)).status, 200);
    assert.equal((await fetch(url.origin)).status, 403);
  } finally {
    const session = path.dirname(info.screen_dir);
    assert.equal(sh([script("designing-changes/scripts/stop-server.sh"), session], repo).status, 0);
  }
});

/** @param {string} file */
function readSafe(file) {
  try {
    return readFileSync(file, "utf8");
  } catch {
    return "";
  }
}
