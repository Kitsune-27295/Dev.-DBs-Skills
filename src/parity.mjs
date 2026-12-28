// Parity ledger of the foundation with its two sources (ADR 0007): one row per upstream rule.
import { createHash } from "node:crypto";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { ROOT } from "./paths.mjs";

/** @typedef {{source: string, sha: string, status: string, file: string, phrase: string, rule: string}} Row */

export const PACKS = ["pstack", "superpowers"];
const STATUSES = new Set(["present", "added", "changed", "host"]);
const MIN_PHRASE = 25;
const LEDGER = "docs/parity/ledger.tsv";

/** Folders of the upstream skills, relative to the repository root. @param {string} root */
export function upstreamSkills(root) {
  return PACKS.flatMap((pack) => {
    const base = `upstream/${pack}/skills`;
    return readdirSync(path.join(root, base))
      .filter((name) => existsSync(path.join(root, base, name, "SKILL.md")))
      .map((name) => `${base}/${name}`);
  });
}

/** @param {string} root @returns {Row[]} */
export function readLedger(root) {
  const file = path.join(root, LEDGER);
  if (!existsSync(file)) return [];
  return readFileSync(file, "utf8")
    .split(/\r?\n/)
    .slice(1)
    .filter(Boolean)
    .map((line) => {
      const [source = "", sha = "", status = "", target = "", phrase = "", rule = ""] = line.split("\t");
      return { source, sha, status, file: target, phrase, rule };
    });
}

const squash = (/** @type {string} */ text) => text.replace(/\s+/g, " ").trim();

/** Source path of a row, without the line number. */
export const sourceFile = (/** @type {Row} */ row) => row.source.replace(/:[\d-]+$/, "");

/** First 12 hex characters of the file's content, line endings normalised. @param {string} file */
export function contentHash(file) {
  return createHash("sha256").update(readFileSync(file, "utf8").replace(/\r\n/g, "\n")).digest("hex").slice(0, 12);
}

/**
 * @param {Row[]} rows
 * @param {string[]} skills
 * @param {(file: string) => string | undefined} read catalog file content, undefined when it does not exist
 */
export function findParityProblems(rows, skills, read = readFromRoot) {
  const problems = skills
    .filter((skill) => !rows.some((row) => row.source.startsWith(`${skill}/`)))
    .map((skill) => `no row for ${skill}`);
  for (const row of rows) {
    const where = `${row.source}:`;
    if (!STATUSES.has(row.status)) problems.push(`${where} unknown status "${row.status}"`);
    if (row.status === "host" && row.file === "-") continue;
    if (!row.file.startsWith("skills/")) problems.push(`${where} catalog file outside skills/: ${row.file}`);
    else if (squash(row.phrase).length < MIN_PHRASE) problems.push(`${where} phrase too short: "${row.phrase}"`);
    else if (!squash(read(row.file) ?? "").includes(squash(row.phrase)))
      problems.push(`${where} phrase not in ${row.file}: "${row.phrase}"`);
  }
  return problems;
}

/** @param {string} file */
function readFromRoot(file) {
  const full = path.join(ROOT, file);
  return existsSync(full) ? readFileSync(full, "utf8") : undefined;
}
