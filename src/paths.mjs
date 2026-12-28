// Where the repository keeps things. Every other module takes these as parameters or imports them from here.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
export const SKILLS_DIR = path.join(ROOT, "skills");
export const SERVER = path.join(ROOT, "bin", "mcp-server.mjs");
/** @type {string} */
export const VERSION = JSON.parse(readFileSync(path.join(ROOT, "package.json"), "utf8")).version;

/** Domain packs (ADR 0008): `packs/<name>/skills`, served and installed only when asked for. @param {string} root */
export function packNames(root) {
  const packs = path.join(root, "packs");
  if (!existsSync(packs)) return [];
  return readdirSync(packs)
    .filter((name) => existsSync(path.join(packs, name, "skills")))
    .sort();
}

/**
 * The skill folders to load: the core, then each pack asked for. `all` means every pack.
 * @param {string} root @param {string[]} packs
 */
export function skillRoots(root, packs) {
  const known = packNames(root);
  const wanted = packs.includes("all") ? known : packs;
  for (const name of wanted) {
    if (!known.includes(name)) throw new Error(`Unknown pack: ${name}. Packs: ${known.join(", ")}`);
  }
  return [path.join(root, "skills"), ...wanted.map((name) => path.join(root, "packs", name, "skills"))];
}
