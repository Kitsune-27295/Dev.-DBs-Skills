// Fast-forward an installed clone to origin/main, restore its dependencies and check it.
import { execFileSync, execSync, spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import path from "node:path";

/** @param {string} clone @returns {string} The commit the clone is at. */
export function syncClone(clone) {
  if (!existsSync(path.join(clone, ".git"))) throw new Error(`${clone} is not a git clone`);
  const git = (/** @type {string[]} */ ...args) =>
    execFileSync("git", ["-C", clone, ...args], { encoding: "utf8", stdio: "pipe" }).trim();

  const changes = git("status", "--porcelain");
  if (changes) throw new Error(`${clone} has local changes; commit or discard them first:\n${changes}`);
  git("fetch", "--prune", "origin");
  git("merge", "--ff-only", "origin/main");
  // A branch or commits of its own make the merge a no-op that looks like success.
  if (git("rev-parse", "HEAD") !== git("rev-parse", "origin/main")) {
    throw new Error(`${clone} is not at origin/main: it has commits or a branch of its own`);
  }

  if (existsSync(path.join(clone, "package-lock.json"))) {
    execSync("npm ci --omit=dev --no-audit --no-fund", { cwd: clone, stdio: "inherit" });
  }
  const cli = path.join(clone, "bin", "cli.mjs");
  if (existsSync(cli)) {
    const run = spawnSync(process.execPath, [cli, "check"], { cwd: clone, encoding: "utf8" });
    if (run.status !== 0) throw new Error(`check failed in ${clone}:\n${run.stdout}${run.stderr}`);
  }
  return git("log", "--oneline", "-1");
}
