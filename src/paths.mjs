// Where the repository keeps things. Every other module takes these as parameters or imports them from here.
import { readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
export const SKILLS_DIR = path.join(ROOT, "skills");
export const SERVER = path.join(ROOT, "bin", "mcp-server.mjs");
/** @type {string} */
export const VERSION = JSON.parse(readFileSync(path.join(ROOT, "package.json"), "utf8")).version;
