// Copy the skills into a host's skills folder.
import { cpSync, existsSync, lstatSync, mkdirSync, readFileSync, renameSync, rmSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { isCache } from "./catalog.mjs";
import { walk } from "./check.mjs";

/** Skills folder per host: `[inside a project, inside the home folder]`. */
const HOSTS = {
  claude: [".claude/skills", ".claude/skills"],
  agents: [".agents/skills", ".agents/skills"],
  antigravity: [".agents/skills", ".gemini/config/skills"],
};

/** @param {{ agent?: string, user?: boolean, project?: string, target?: string }} where */
export function targetFolder({ agent = "claude", user, project, target }) {
  if (target) return path.resolve(target);
  if (!Object.hasOwn(HOSTS, agent))
    throw new Error(`Unknown agent: ${agent} (supported: ${Object.keys(HOSTS).join(", ")})`);
  const [inProject, inHome] = HOSTS[/** @type {keyof typeof HOSTS} */ (agent)];
  return user ? path.join(os.homedir(), inHome) : path.join(path.resolve(project ?? "."), inProject);
}

/** @param {string} a @param {string} b */
function sameTree(a, b) {
  const list = (/** @type {string} */ dir) =>
    walk(dir)
      .map((file) => path.relative(dir, file))
      .sort();
  const files = list(a);
  return (
    files.join("\n") === list(b).join("\n") &&
    files.every((file) => readFileSync(path.join(a, file)).equals(readFileSync(path.join(b, file))))
  );
}

/**
 * A skill that exists and differs is left alone unless `force`. Each copy is staged next to its destination and
 * renamed into place, so an interrupted run never leaves half a skill.
 * @param {string} skillsDir @param {string} target @param {{ force?: boolean, dryRun?: boolean }} options
 */
export function installSkills(skillsDir, target, { force = false, dryRun = false }) {
  /** @type {{ target: string, installed: string[], upToDate: string[], skipped: string[] }} */
  const result = { target, installed: [], upToDate: [], skipped: [] };
  const names = [...new Set(walk(skillsDir).map((file) => path.relative(skillsDir, file).split(path.sep)[0]))].sort();
  for (const name of names) {
    const source = path.join(skillsDir, name);
    const destination = path.join(target, name);
    const stat = existsSync(destination) ? lstatSync(destination) : undefined;
    if (stat?.isDirectory() && sameTree(source, destination)) {
      result.upToDate.push(name);
    } else if (stat && !force) {
      result.skipped.push(name);
    } else {
      result.installed.push(name);
      if (dryRun) continue;
      const staged = `${destination}.tmp-${process.pid}`;
      mkdirSync(target, { recursive: true });
      cpSync(source, staged, { recursive: true, filter: (file) => !isCache(path.basename(file)) });
      rmSync(destination, { recursive: true, force: true });
      renameSync(staged, destination);
    }
  }
  return result;
}
