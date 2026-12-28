// Repository validation: the active catalog, its links and its references, and the documentation links.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { isCache, openCatalog } from "./catalog.mjs";
import { packNames, skillRoots } from "./paths.mjs";

const MAX_DESCRIPTION = 1000;
const MAX_LINES = 500;
// Past this a host may cut a skill when it reloads it after compaction.
const MAX_BYTES = 20_000;
// A host lists skills in about 1% of its context (some 6,000 characters on a 200k window, bundled skills included);
// past that a skill is listed by name alone and stops firing.
const MAX_LISTING = 5000;
// Per pack: a pack is turned on whole, on top of the core.
const MAX_PACK_LISTING = 3000;
// A comment above `---` inside an example makes whoever copies it ship a file whose front matter is ignored.
const LATE_FRONTMATTER = /^[ \t]*```(?:ya?ml|markdown|md)\n(?:[ \t]*(?:#[^\n]*)?\n)+[ \t]*---\n[ \t]*[A-Za-z_-]+:/m;
const LINK = /\]\(([^)#\s]+)(?:#[^)\s]*)?(?:\s+"[^"]*")?\)/g;
const SKILL_MENTION = /`\/?([a-z0-9-]+)`/g;

/** Files below `dir`, caches excluded. @param {string} dir @returns {string[]} */
export function walk(dir) {
  if (!existsSync(dir)) return [];
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    if (isCache(entry.name)) return [];
    const full = path.join(dir, entry.name);
    return entry.isDirectory() ? walk(full) : [full];
  });
}

const posix = (/** @type {string} */ file) => file.split(path.sep).join("/");

/**
 * Relative links of one Markdown file that are broken or leave `boundary`.
 * @param {string} file @param {string} label @param {string} [boundary]
 */
function linkProblems(file, label, boundary) {
  const problems = [];
  // Links inside code are examples, not links.
  const text = readFileSync(file, "utf8").replace(/```[\s\S]*?```|`[^`\n]*`/g, "");
  for (const [, target] of text.matchAll(LINK)) {
    if (/^[a-z][a-z0-9+.-]*:/i.test(target)) continue;
    const resolved = path.resolve(path.dirname(file), target);
    if (boundary && path.relative(boundary, resolved).startsWith("..")) {
      problems.push(`${label}: link \`${target}\` leaves the skill folder`);
    } else if (!existsSync(resolved)) {
      problems.push(`${label}: link \`${target}\` does not resolve`);
    }
  }
  return problems;
}

/**
 * Rules a skill states about itself: size, a done condition per numbered step and a declared kind.
 * @param {string} name @param {string} text
 */
function bodyProblems(name, text) {
  const problems = [];
  const bytes = Buffer.byteLength(text);
  if (bytes > MAX_BYTES)
    problems.push(`${name}/SKILL.md: ${bytes} bytes (limit ${MAX_BYTES}); move detail to references/`);
  // Headings inside a fenced template are examples, not steps.
  const prose = text.replace(/(```|~~~)[\s\S]*?\1/g, "");
  const steps = prose.split(/^(?=## )/m).filter((section) => /^## \d+[a-z]?\. /.test(section));
  for (const step of steps) {
    if (!step.includes("Done when:"))
      problems.push(`${name}: step "${step.split("\n")[0].slice(3)}" has no "Done when:"`);
  }
  if (steps.length && !text.includes("Kind:"))
    problems.push(`${name}: no "Kind:" line (procedure, mode, report or reference)`);
  return problems;
}

/**
 * @param {string} root
 * @param {{ documents?: boolean }} [options] `documents: false` skips the documentation links: a package install
 *   ships without `docs/`.
 * @returns {Promise<string[]>} One line per problem; empty when the repository is sound.
 */
export async function checkRepository(root, { documents: withDocuments = true } = {}) {
  const roots = skillRoots(root, ["all"]);
  const problems = [];
  /** @type {Map<string, string>} name to the root that holds it */
  const owners = new Map();

  for (const skillsDir of roots) {
    for (const entry of readdirSync(skillsDir, { withFileTypes: true })) {
      if (!entry.isDirectory()) continue;
      const folder = path.join(skillsDir, entry.name);
      if (!walk(folder).length) continue;
      if (!existsSync(path.join(folder, "SKILL.md"))) {
        problems.push(`${posix(path.relative(root, folder))}: no SKILL.md`);
      }
      if (owners.has(entry.name)) problems.push(`${entry.name}: the name is used in more than one place`);
      owners.set(entry.name, skillsDir);
    }
  }

  /** @type {{ skillsDir: string, catalog: import("./catalog.mjs").Catalog }[]} */
  const loaded = [];
  for (const skillsDir of roots) {
    try {
      loaded.push({ skillsDir, catalog: await openCatalog(skillsDir) });
    } catch (error) {
      const details = /** @type {{ problems?: { path: string, message: string }[] }} */ (error).problems;
      const where = posix(path.relative(root, skillsDir));
      problems.push(...(details?.map((p) => `${where}/${p.path}: ${p.message}`) ?? [String(error)]));
    }
  }

  const archived = new Set(
    walk(path.join(root, "archive", "skills"))
      .filter((file) => path.basename(file) === "SKILL.md")
      .map((file) => path.basename(path.dirname(file)))
      // A name taken again by an active skill refers to the active one.
      .filter((name) => !owners.has(name)),
  );

  for (const { skillsDir, catalog } of loaded) {
    for (const skill of catalog.list())
      problems.push(...skillProblems(path.join(skillsDir, skill.name), skill, archived));
    const listed = catalog.list().reduce((sum, skill) => sum + skill.description.length, 0);
    const pack = path.basename(path.dirname(skillsDir));
    const core = skillsDir === path.join(root, "skills");
    const limit = core ? MAX_LISTING : MAX_PACK_LISTING;
    if (listed > limit) {
      problems.push(`${core ? "" : `pack ${pack}: `}descriptions total ${listed} characters (limit ${limit})`);
    }
  }

  const documents = [
    ...readdirSync(root).filter((name) => name.endsWith(".md")),
    ...walk(path.join(root, "docs")).map((file) => path.relative(root, file)),
  ].filter((name) => name.endsWith(".md"));
  for (const name of withDocuments ? documents : []) problems.push(...linkProblems(path.join(root, name), posix(name)));

  const { version } = JSON.parse(readFileSync(path.join(root, "package.json"), "utf8"));
  const market = JSON.parse(readFileSync(path.join(root, ".claude-plugin", "marketplace.json"), "utf8"));
  if (market.metadata?.version !== version) {
    problems.push(`marketplace.json: version ${market.metadata?.version} differs from package.json ${version}`);
  }
  const published = new Set((market.plugins ?? []).flatMap((/** @type {{ skills?: string[] }} */ p) => p.skills ?? []));
  for (const name of packNames(root)) {
    if (!published.has(`./packs/${name}/skills`)) problems.push(`marketplace.json: pack ${name} has no plugin`);
  }
  return problems;
}

/**
 * @param {string} folder
 * @param {{ name: string, description: string }} skill
 * @param {Set<string>} archived
 */
function skillProblems(folder, skill, archived) {
  const problems = [];
  if (skill.description.length > MAX_DESCRIPTION) {
    problems.push(`${skill.name}: description is ${skill.description.length} characters (limit ${MAX_DESCRIPTION})`);
  }
  const text = readFileSync(path.join(folder, "SKILL.md"), "utf8").replace(/\r\n/g, "\n");
  problems.push(...bodyProblems(skill.name, text));
  const lines = text.trimEnd().split("\n").length;
  if (lines > MAX_LINES) problems.push(`${skill.name}/SKILL.md: ${lines} lines (limit ${MAX_LINES})`);
  for (const file of walk(folder).filter((f) => f.endsWith(".md"))) {
    const label = `${skill.name}/${posix(path.relative(folder, file))}`;
    problems.push(...linkProblems(file, label, folder));
    if (LATE_FRONTMATTER.test(readFileSync(file, "utf8").replace(/\r\n/g, "\n"))) {
      problems.push(`${label}: front matter must be the first line of the code block`);
    }
    const mentions = new Set([...readFileSync(file, "utf8").matchAll(SKILL_MENTION)].map((match) => match[1]));
    for (const name of mentions) {
      if (archived.has(name)) problems.push(`${label}: names the archived skill \`${name}\``);
    }
  }
  return problems;
}

/** Prose paragraphs long enough to be a rule: no front matter, code, tables, headings or link lists. */
function paragraphs(/** @type {string} */ text) {
  return text
    .replace(/\r\n/g, "\n")
    .replace(/^---\n[\s\S]*?\n---\n/, "")
    .replace(/```[\s\S]*?```/g, "")
    .split(/\n\s*\n/)
    .map((block) => block.trim())
    .filter((block) => block.length >= 180 && !/^(\||#|- \[|Sources?:|Last verified)/.test(block));
}

/** Five-word shingles of a paragraph. */
function shingles(/** @type {string} */ text) {
  const words = text.toLowerCase().match(/[a-z0-9]+/g) ?? [];
  return new Set(words.slice(4).map((_, i) => words.slice(i, i + 5).join(" ")));
}

/**
 * First pass of the redundancy review: paragraphs repeated across skills, or restated between a SKILL.md and its
 * own reference. At 90% overlap it fails; from 55% it is listed for a reviewer.
 * @param {...string} skillsDirs
 */
export function findRedundancy(...skillsDirs) {
  const items = skillsDirs
    .flatMap((skillsDir) => walk(skillsDir).map((file) => ({ skillsDir, file })))
    .filter(({ file }) => file.endsWith(".md") && !/(sources|trigger-evals)\.md$/.test(file))
    .flatMap(({ skillsDir, file }) => {
      const [skill, ...rest] = posix(path.relative(skillsDir, file)).split("/");
      return paragraphs(readFileSync(file, "utf8")).map((text) => ({
        skill,
        file: rest.join("/"),
        set: shingles(text),
        text,
      }));
    })
    .filter((item) => item.set.size >= 20);
  /** @type {{ failures: string[], findings: string[] }} */
  const result = { failures: [], findings: [] };
  for (const [index, a] of items.entries()) {
    for (const b of items.slice(index + 1)) {
      const restates = a.skill === b.skill && a.file !== b.file && [a.file, b.file].includes("SKILL.md");
      if (a.skill === b.skill && !restates) continue;
      const shared = [...a.set].filter((shingle) => b.set.has(shingle)).length;
      const overlap = shared / Math.min(a.set.size, b.set.size);
      if (overlap < 0.55) continue;
      const line = `${a.skill}/${a.file} <-> ${b.skill}/${b.file}: ${Math.round(overlap * 100)}% repeated (${a.text.slice(0, 70)}...)`;
      result[overlap >= 0.9 ? "failures" : "findings"].push(line);
    }
  }
  return result;
}
