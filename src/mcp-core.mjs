import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const SUPPORTED_PROTOCOL_VERSIONS = ["2026-07-28", "2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
const SKILL_NAME_RE = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const MD_LINK_RE = /\]\(([^)#\s]+)(?:#[^)]*)?\)/g;
const BACKTICK_RE = /`([a-z0-9-]+)`/g;
const MAX_DESCRIPTION_LEN = 1024;
const BINARY_EXTS = new Set([".jpg", ".jpeg", ".png", ".gif", ".webp", ".ico", ".pdf", ".zip", ".pyc", ".exe", ".dll", ".so", ".bin"]);

/**
 * Parse top-level YAML frontmatter key/value pairs from a SKILL.md string.
 * Supports single-line values and simple folded/multiline scalars inside quotes.
 */
export function parseFrontmatter(text) {
  const clean = text.replace(/^\uFEFF/, "");
  if (!/^---\r?\n/.test(clean)) return null;
  const rest = clean.replace(/^---\r?\n/, "");
  const closeMatch = rest.match(/\r?\n---(?=\r?\n|$)/);
  if (!closeMatch || closeMatch.index === undefined) return null;

  const block = rest.slice(0, closeMatch.index);
  const fields = {};
  let currentKey = null;

  for (const rawLine of block.split(/\r?\n/)) {
    const match = rawLine.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (match) {
      currentKey = match[1];
      const v = match[2].trim();
      fields[currentKey] = v === ">" || v === "|" || v === ">-" || v === "|-" ? "" : v;
    } else if (
      currentKey &&
      (rawLine.startsWith("  ") ||
        rawLine.startsWith("\t") ||
        (fields[currentKey].startsWith('"') && !/(?<!\\)"$/.test(fields[currentKey])))
    ) {
      fields[currentKey] = `${fields[currentKey]} ${rawLine.trim()}`.trim();
    }
  }

  for (const key of Object.keys(fields)) {
    const val = fields[key];
    if (val.startsWith('"') && val.endsWith('"')) {
      fields[key] = val.slice(1, -1).replace(/\\"/g, '"');
    } else if (val.startsWith("'") && val.endsWith("'")) {
      fields[key] = val.slice(1, -1).replace(/''/g, "'");
    }
  }
  return fields;
}

function listFilesRecursive(dir, baseDir = dir) {
  const results = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === "__pycache__" || entry.name.endsWith(".pyc")) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      results.push(...listFilesRecursive(full, baseDir));
    } else if (entry.isFile()) {
      results.push(path.relative(baseDir, full).split(path.sep).join("/"));
    }
  }
  return results.sort((a, b) => a.localeCompare(b));
}

// Hash the bytes git stores (LF) so a CRLF Windows checkout matches MANIFEST.sha256; binary files are left alone.
function sha256File(filePath) {
  let data = fs.readFileSync(filePath);
  if (!data.includes(0)) data = Buffer.from(data.toString("latin1").replace(/\r\n/g, "\n"), "latin1");
  return crypto.createHash("sha256").update(data).digest("hex");
}

function treeHashes(dir) {
  const map = new Map();
  for (const rel of listFilesRecursive(dir)) {
    map.set(rel, sha256File(path.join(dir, rel)));
  }
  return map;
}

function mapsEqual(a, b) {
  if (a.size !== b.size) return false;
  for (const [k, v] of a) {
    if (b.get(k) !== v) return false;
  }
  return true;
}

const SCOPE_DIR_RE = /^\d{2}-/;

/**
 * List numbered scope directories (`01-dev`, `02-...`) under `<packRoot>/skills`.
 */
export function listScopes(packRoot) {
  const skillsRoot = path.join(packRoot, "skills");
  if (!fs.existsSync(skillsRoot) || !fs.statSync(skillsRoot).isDirectory()) return [];
  const scopes = [];
  for (const entry of fs.readdirSync(skillsRoot, { withFileTypes: true })) {
    if (!entry.isDirectory() || !SCOPE_DIR_RE.test(entry.name)) continue;
    const { entries } = findSkillFolders(path.join(skillsRoot, entry.name));
    const categories = [...new Set(entries.map((e) => e.category).filter(Boolean))].sort((a, b) => a.localeCompare(b));
    scopes.push({ scope: entry.name, count: entries.length, categories });
  }
  return scopes.sort((a, b) => a.scope.localeCompare(b.scope));
}

/**
 * Normalize an explicit scope filter (`"all"`, `"01-dev"`, `"01-dev,02-media-and-video"`, or array).
 * Returns `null` when unfiltered, or a sorted unique array of validated scope directory names.
 */
export function normalizeScopes(packRoot, scopeOption) {
  if (scopeOption === undefined || scopeOption === null || scopeOption === "" || scopeOption === "all") {
    return null;
  }
  const rawList = Array.isArray(scopeOption) ? scopeOption : String(scopeOption).split(",");
  const requested = [...new Set(rawList.map((s) => s.trim()).filter(Boolean))];
  if (requested.length === 0 || requested.includes("all")) return null;
  const available = new Set(listScopes(packRoot).map((s) => s.scope));
  for (const scopeName of requested) {
    if (!available.has(scopeName)) {
      throw new Error(
        `Unknown scope: ${scopeName} (available: ${available.size ? [...available].join(", ") : "none"})`,
      );
    }
  }
  return requested.sort((a, b) => a.localeCompare(b));
}

/**
 * Find every skill folder (a folder holding SKILL.md) up to three levels below `root`, supporting
 * `skills/<NN-scope>/<category>/<name>/`, `skills/<NN-scope>/<name>/`, `skills/<category>/<name>/`,
 * and flat `<name>/`. Returns entries sorted by name plus duplicate names across scopes/categories.
 */
export function findSkillFolders(root, { scopes = null } = {}) {
  const entries = [];
  const duplicates = [];
  const seen = new Set();
  const scopeSet = scopes ? new Set(scopes) : null;
  if (!fs.existsSync(root) || !fs.statSync(root).isDirectory()) return { entries, duplicates };
  const visit = (dir, depth, topDir) => {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      if (!entry.isDirectory()) continue;
      if (depth === 1 && scopeSet && !scopeSet.has(entry.name)) continue;
      const full = path.join(dir, entry.name);
      const activeTop = depth === 1 ? entry.name : topDir;
      if (fs.existsSync(path.join(full, "SKILL.md"))) {
        if (seen.has(entry.name)) duplicates.push(entry.name);
        else {
          seen.add(entry.name);
          const scope = activeTop && SCOPE_DIR_RE.test(activeTop) && depth >= 2 ? activeTop : null;
          const category = depth >= 2 ? path.basename(dir) : null;
          entries.push({ name: entry.name, dir: full, scope, category });
        }
      } else if (depth < 3) {
        visit(full, depth + 1, activeTop);
      }
    }
  };
  visit(root, 1, null);
  entries.sort((a, b) => a.name.localeCompare(b.name));
  return { entries, duplicates };
}

function realpathNative(p) {
  return typeof fs.realpathSync.native === "function" ? fs.realpathSync.native(p) : fs.realpathSync(p);
}

function isInsideDir(parentDir, candidatePath, { allowSame = false } = {}) {
  const rel = path.relative(parentDir, candidatePath);
  if (rel === "") return allowSame;
  if (rel === ".." || rel.startsWith(`..${path.sep}`) || path.isAbsolute(rel)) return false;
  return true;
}

const SCOPE_INDEX_CACHE = new Map();

function skillsTreeStamp(packRoot, activeScopes) {
  const skillsDir = path.join(packRoot, "skills");
  if (!fs.existsSync(skillsDir)) return "0";
  const targets = activeScopes ? activeScopes.map((s) => path.join(skillsDir, s)) : [skillsDir];
  return targets
    .map((dir) => {
      try {
        return `${dir}:${fs.statSync(dir).mtimeMs}`;
      } catch {
        return `${dir}:0`;
      }
    })
    .join("|");
}

function getScopeIndex(packRoot, { scope, scopes } = {}) {
  const activeScopes = normalizeScopes(packRoot, scopes ?? scope);
  const cacheKey = `${path.resolve(packRoot)}::${activeScopes ? activeScopes.join(",") : "*"}`;
  const stamp = skillsTreeStamp(packRoot, activeScopes);
  const cached = SCOPE_INDEX_CACHE.get(cacheKey);
  if (cached && cached.stamp === stamp) {
    return cached;
  }

  const skillsDir = path.join(packRoot, "skills");
  const { entries } = findSkillFolders(skillsDir, { scopes: activeScopes });
  const folderMap = new Map(entries.map((e) => [e.name, e]));
  const catalog = [];
  const searchDocs = new Map();

  for (const { name, dir, scope: itemScope, category } of entries) {
    const raw = fs.readFileSync(path.join(dir, "SKILL.md"), "utf8");
    const fm = parseFrontmatter(raw) || {};
    const files = listFilesRecursive(dir);
    const skillObj = {
      name: fm.name || name,
      description: fm.description || "",
      ...(itemScope ? { scope: itemScope } : {}),
      category,
      path: path.relative(packRoot, dir).split(path.sep).join("/"),
      uri: `skill://${name}/SKILL.md`,
      files,
    };
    catalog.push(skillObj);

    const descLower = skillObj.description.toLowerCase();
    const refsLower = files
      .filter((f) => f !== "SKILL.md" && f !== "references/trigger-evals.md" && f.endsWith(".md"))
      .map((f) => fs.readFileSync(path.join(dir, f), "utf8").toLowerCase())
      .join("\n");
    searchDocs.set(name, {
      nameLower: skillObj.name.toLowerCase(),
      positiveDescLower: descLower.replace(/\bnot for\b[^.]*\./g, " "),
      bodyLower: raw.toLowerCase(),
      refsLower,
    });
  }
  catalog.sort((a, b) => a.name.localeCompare(b.name));
  const entry = { stamp, activeScopes, catalog, folderMap, searchDocs };
  SCOPE_INDEX_CACHE.set(cacheKey, entry);
  return entry;
}

export function loadCatalog(packRoot, { scope, scopes } = {}) {
  return getScopeIndex(packRoot, { scope, scopes }).catalog;
}

/**
 * Search skills by keyword across name, description, and body content.
 */
// Filler words carry no topic; dropping them stops sentence-shaped queries from matching everything.
const STOP_WORDS = new Set(
  "a an and are as at be by can do for from how i in is it me my of on or our please should the this to us we what when where which who why with you your".split(" "),
);

function escapeRegExp(text) {
  return text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

// Terms of three letters or fewer ("pr", "tdd", "sql") match whole words only; longer ones also match as a substring.
function termMatcher(term) {
  if (term.length > 3) return (text) => text.includes(term);
  const re = new RegExp(`(^|[^a-z0-9])${escapeRegExp(term)}([^a-z0-9]|$)`);
  return (text) => re.test(text);
}

export function searchSkills(packRoot, query, limit = 15, { scope, scopes, category } = {}) {
  const words = String(query || "")
    .toLowerCase()
    .split(/\s+/)
    .filter(Boolean);
  const meaningful = words.filter((w) => !STOP_WORDS.has(w));
  const terms = meaningful.length > 0 ? meaningful : words;
  const { catalog, searchDocs } = getScopeIndex(packRoot, { scope, scopes });
  const candidates = category ? catalog.filter((s) => s.category === category) : catalog;
  if (terms.length === 0) return candidates.slice(0, limit);

  const matchers = terms.map((term) => ({ term, matches: termMatcher(term) }));
  const phrase = terms.length > 1 ? terms.join(" ") : null;
  const scored = [];

  for (const skill of candidates) {
    const doc = searchDocs.get(skill.name);
    let score = 0;
    for (const { term, matches } of matchers) {
      if (doc.nameLower === term) score += 25;
      else if (matches(doc.nameLower)) score += 10;
      if (matches(doc.positiveDescLower)) score += 5;
      if (matches(doc.bodyLower)) score += 2;
      else if (matches(doc.refsLower)) score += 1;
    }
    // A description that states the whole multi-word query as a phrase is a stronger signal than one shared name word.
    if (phrase && doc.positiveDescLower.includes(phrase)) score += 15;
    if (score > 0) scored.push({ ...skill, score });
  }

  return scored
    .sort((a, b) => b.score - a.score || a.name.localeCompare(b.name))
    .slice(0, limit);
}

function assertSafeSkillFile(packRoot, name, relPath, { scopes } = {}) {
  if (!SKILL_NAME_RE.test(String(name || ""))) {
    throw new Error(`Invalid skill name: ${name}`);
  }
  const found = getScopeIndex(packRoot, { scopes }).folderMap.get(name);
  if (!found) {
    const scopeHint = scopes ? ` in scope '${scopes.join(", ")}'` : "";
    throw new Error(`Skill not found${scopeHint}: ${name}`);
  }
  const skillDir = realpathNative(path.resolve(found.dir));
  const normalizedRel = String(relPath || "SKILL.md").replace(/\\/g, "/");
  const resolvedCandidate = path.resolve(skillDir, normalizedRel);
  if (!isInsideDir(skillDir, resolvedCandidate)) {
    throw new Error(`Path traversal rejected: ${relPath}`);
  }
  if (!fs.existsSync(resolvedCandidate) || !fs.statSync(resolvedCandidate).isFile()) {
    throw new Error(`File not found in skill ${name}: ${normalizedRel}`);
  }
  const resolved = realpathNative(resolvedCandidate);
  if (!isInsideDir(skillDir, resolved)) {
    throw new Error(`Symlink traversal rejected: ${relPath}`);
  }
  return { skillDir, resolved, relPath: normalizedRel };
}

function readSafeSkillText(resolved, relPath) {
  const ext = path.extname(relPath).toLowerCase();
  const buf = fs.readFileSync(resolved);
  if (BINARY_EXTS.has(ext) || buf.includes(0)) {
    return `[Binary file omitted from text context: ${relPath} (${buf.length} bytes)]`;
  }
  return buf.toString("utf8");
}

/**
 * Read a skill's SKILL.md and optionally its supplementary markdown/sql files.
 */
export function getSkill(packRoot, name, { includeReferences = false, scope, scopes } = {}) {
  const activeScopes = normalizeScopes(packRoot, scopes ?? scope);
  const { skillDir, resolved } = assertSafeSkillFile(packRoot, name, "SKILL.md", { scopes: activeScopes });
  let content = fs.readFileSync(resolved, "utf8");
  const files = listFilesRecursive(skillDir);
  const frontmatter = parseFrontmatter(content) || {};

  if (!includeReferences && files.includes("references/pack-synthesis.md")) {
    content = `${content.trimEnd()}\n\n## Pack Synthesis Extension\n- Read \`references/pack-synthesis.md\` via \`read_skill_file\` for pack-specific rules.\n`;
  }

  const result = {
    name,
    description: frontmatter.description || "",
    uri: `skill://${name}/SKILL.md`,
    files,
    content,
  };

  if (includeReferences) {
    result.attachments = {};
    for (const rel of files) {
      if (rel === "SKILL.md") continue;
      const safe = assertSafeSkillFile(packRoot, name, rel, { scopes: activeScopes });
      result.attachments[rel] = readSafeSkillText(safe.resolved, safe.relPath);
    }
  }
  return result;
}

/**
 * Read a single relative file inside a skill folder.
 */
export function readSkillFile(packRoot, name, relPath, { scope, scopes } = {}) {
  const activeScopes = normalizeScopes(packRoot, scopes ?? scope);
  const { resolved, relPath: normalizedRel } = assertSafeSkillFile(packRoot, name, relPath, { scopes: activeScopes });
  return {
    name,
    path: normalizedRel,
    uri: `skill://${name}/${normalizedRel}`,
    content: readSafeSkillText(resolved, normalizedRel),
  };
}

/**
 * Skills folder of each supported host: `project` is relative to the project directory, `user(home)` gives the
 * user-level folder. Only paths confirmed in the vendor's own docs are listed; the evidence per host is in
 * skills/01-dev/pillars/poteto-help/references/docs/harness/. install_skills.py keeps the same table.
 * same table (AGENTS in that file); the parity test in test/install-targets.test.mjs fails when they drift.
 */
export const INSTALL_HOSTS = Object.freeze({
  claude: { project: [".claude", "skills"], user: (home) => path.join(home, ".claude", "skills") },
  antigravity: { project: [".agents", "skills"], user: (home) => path.join(home, ".gemini", "config", "skills") },
  agents: { project: [".agents", "skills"], user: (home) => path.join(home, ".agents", "skills") },
  codex: { project: [".agents", "skills"], user: (home) => path.join(home, ".agents", "skills") },
  cursor: { project: [".cursor", "skills"], user: (home) => path.join(home, ".cursor", "skills") },
  copilot: { project: [".github", "skills"], user: (home) => path.join(home, ".copilot", "skills") },
  devin: {
    project: [".devin", "skills"],
    user: (home) =>
      process.platform === "win32"
        ? path.join(process.env.APPDATA || path.join(home, "AppData", "Roaming"), "devin", "skills")
        : path.join(home, ".config", "devin", "skills"),
  },
  dsh: { project: [".dsh", "skills"], user: (home) => path.join(process.env.DSH_HOME || path.join(home, ".dsh"), "skills") },
  gemini: { project: [".gemini", "skills"], user: (home) => path.join(home, ".gemini", "skills") },
  grok: { project: [".grok", "skills"], user: (home) => path.join(home, ".grok", "skills") },
  hermes: { project: [".hermes", "skills"], user: (home) => path.join(home, ".hermes", "skills") },
  kiro: { project: [".kiro", "skills"], user: (home) => path.join(home, ".kiro", "skills") },
  opencode: { project: [".opencode", "skills"], user: (home) => path.join(home, ".config", "opencode", "skills") },
  qoder: { project: [".qoder", "skills"], user: (home) => path.join(home, ".qoder", "skills") },
  rovodev: { project: [".rovodev", "skills"], user: (home) => path.join(home, ".rovodev", "skills") },
  vibe: { project: [".vibe", "skills"], user: (home) => path.join(home, ".vibe", "skills") },
});

/**
 * Expand leading `~` and resolve the destination skills folder from scope/agent/targetDir.
 * An agent not in INSTALL_HOSTS is an error (unless targetDir is given, which ignores agent).
 */
export function resolveInstallTarget({ targetDir, scope = "project", agent = "claude", projectDir } = {}) {
  const expandHome = (p) => (p === "~" || p.startsWith("~/") || p.startsWith("~\\") ? path.join(os.homedir(), p.slice(1)) : p);

  if (targetDir) {
    return path.resolve(expandHome(targetDir));
  }

  const host = Object.hasOwn(INSTALL_HOSTS, agent) ? INSTALL_HOSTS[agent] : null;
  if (!host) {
    throw new Error(`Unknown agent: ${agent} (supported: ${Object.keys(INSTALL_HOSTS).join(", ")})`);
  }
  if (scope === "user") {
    return host.user(os.homedir());
  }
  const baseProject = path.resolve(expandHome(projectDir || process.cwd()));
  return path.join(baseProject, ...host.project);
}

function loadManifest(packRoot) {
  const manifestPath = path.join(packRoot, "MANIFEST.sha256");
  const entries = [];
  if (!fs.existsSync(manifestPath)) return entries;
  for (const line of fs.readFileSync(manifestPath, "utf8").split(/\r?\n/)) {
    const idx = line.indexOf("  ");
    if (idx === -1) continue;
    const digest = line.slice(0, idx);
    const rel = line.slice(idx + 2);
    if (rel.startsWith("skills/")) {
      entries.push({ digest, rel });
    }
  }
  return entries;
}

/**
 * Idempotently install selected (or all) skills into the resolved target folder,
 * matching install_skills.py semantics and verifying copies against MANIFEST.sha256.
 */
export function installSkills(
  packRoot,
  { targetDir, scope = "project", agent = "claude", projectDir, skills, force = false, dryRun = false, scopeFilter, scopes } = {},
) {
  const activeScopes = normalizeScopes(packRoot, scopes ?? scopeFilter);
  const sourceRoot = path.join(packRoot, "skills");
  if (!fs.existsSync(sourceRoot)) {
    throw new Error(`Pack skills directory not found: ${sourceRoot}`);
  }

  const { catalog, folderMap: folders } = getScopeIndex(packRoot, { scopes: activeScopes });
  const catalogNames = new Set(catalog.map((s) => s.name));
  const requestedAll = !skills || skills.length === 0 || (skills.length === 1 && skills[0] === "*");
  const selectedNames = requestedAll ? catalog.map((s) => s.name) : [...new Set(skills)];

  for (const name of selectedNames) {
    if (!catalogNames.has(name)) {
      throw new Error(`Unknown skill name: ${name}`);
    }
  }

  const target = resolveInstallTarget({ targetDir, scope, agent, projectDir });
  const installed = [];
  const overwritten = [];
  const upToDate = [];
  const skipped = [];
  const skippedSet = new Set();

  for (const name of selectedNames) {
    // Installs are always flat (`<target>/<name>/`): hosts discover skills one level deep.
    const src = folders.get(name).dir;
    const dest = path.join(target, name);
    let destStat = null;
    try {
      destStat = fs.lstatSync(dest);
    } catch {
      destStat = null;
    }
    const exists = destStat !== null;

    if (exists && destStat.isDirectory() && mapsEqual(treeHashes(dest), treeHashes(src))) {
      upToDate.push(name);
      continue;
    }
    if (exists && !force) {
      skipped.push(name);
      skippedSet.add(name);
      continue;
    }

    if (exists) overwritten.push(name);
    else installed.push(name);

    if (!dryRun) {
      fs.mkdirSync(target, { recursive: true });
      if (exists) fs.rmSync(dest, { recursive: true, force: true });
      fs.cpSync(src, dest, {
        recursive: true,
        filter: (srcPath) => path.basename(srcPath) !== "__pycache__" && !srcPath.endsWith(".pyc"),
      });
    }
  }

  const problems = [];
  if (!dryRun) {
    const manifestMap = new Map(loadManifest(packRoot).map((e) => [e.rel, e.digest]));
    if (manifestMap.size === 0) {
      problems.push("MANIFEST.sha256 missing or empty; cannot verify installed files");
    } else {
      for (const name of selectedNames) {
        if (skippedSet.has(name)) continue;
        const srcPrefix = path.relative(packRoot, folders.get(name).dir).split(path.sep).join("/") + "/";
        const destDir = path.join(target, name);
        for (const rel of listFilesRecursive(destDir)) {
          const manifestRel = `${srcPrefix}${rel}`;
          const expectedDigest = manifestMap.get(manifestRel);
          if (!expectedDigest) {
            problems.push(`${manifestRel}: missing from MANIFEST.sha256`);
          } else if (sha256File(path.join(destDir, rel)) !== expectedDigest) {
            problems.push(`${manifestRel}: SHA-256 verification failed after copying`);
          }
        }
      }
    }
  }

  return {
    ok: problems.length === 0,
    dryRun,
    target,
    requestedCount: selectedNames.length,
    installed,
    overwritten,
    upToDate,
    skipped,
    problems,
  };
}

/**
 * Validate frontmatter, relative Markdown links, and cross-skill references inside a skills directory.
 */
export function checkSkillsFolder(packRoot, targetDir, { strictCrossRefs, scope, scopes } = {}) {
  const activeScopes = normalizeScopes(packRoot, scopes ?? scope);
  const root = targetDir ? path.resolve(targetDir) : path.join(packRoot, "skills");
  if (!fs.existsSync(root) || !fs.statSync(root).isDirectory()) {
    return { ok: false, root, checkedCount: 0, problems: [`${root}: directory not found`], warnings: [] };
  }

  const packNames = new Set(loadCatalog(packRoot).map((s) => s.name));
  const { entries: found, duplicates } = findSkillFolders(root, { scopes: targetDir ? null : activeScopes });
  const folders = found.map((e) => e.name);
  const folderDir = new Map(found.map((e) => [e.name, e.dir]));

  if (folders.length === 0) {
    return { ok: false, root, checkedCount: 0, problems: [`${root}: no skill folders with SKILL.md found`], warnings: [] };
  }

  const enforceCrossRefs = strictCrossRefs ?? (!targetDir && !activeScopes ? true : folders.length >= packNames.size);
  const installedSet = new Set(folders);
  const problems = duplicates.map((name) => `${name}: skill name used by more than one folder`);
  const warnings = [];

  for (const name of folders) {
    const folderPath = folderDir.get(name);
    const skillMdPath = path.join(folderPath, "SKILL.md");
    const text = fs.readFileSync(skillMdPath, "utf8");
    const fm = parseFrontmatter(text);
    const where = `${name}/SKILL.md`;

    if (!fm) {
      problems.push(`${where}: missing YAML frontmatter between --- delimiters`);
      continue;
    }
    if (fm.name !== name) {
      problems.push(`${where}: name is ${JSON.stringify(fm.name)}, expected ${JSON.stringify(name)}`);
    }
    if (!SKILL_NAME_RE.test(fm.name || "")) {
      problems.push(`${where}: invalid skill name format`);
    }
    if (!fm.description) {
      problems.push(`${where}: empty description`);
    } else if (fm.description.length > MAX_DESCRIPTION_LEN) {
      problems.push(`${where}: description is ${fm.description.length} chars (limit ${MAX_DESCRIPTION_LEN})`);
    }

    const folderReal = realpathNative(folderPath);
    for (const rel of listFilesRecursive(folderPath).filter((f) => f.endsWith(".md"))) {
      const mdPath = realpathNative(path.join(folderPath, rel));
      const mdText = fs.readFileSync(mdPath, "utf8");
      for (const match of mdText.matchAll(MD_LINK_RE)) {
        const target = match[1];
        if (/^[a-z][a-z0-9+.-]*:/i.test(target)) continue;
        const resolved = path.resolve(path.dirname(mdPath), target);
        if (!isInsideDir(folderReal, resolved, { allowSame: true })) {
          problems.push(`${name}/${rel}: link "${target}" escapes the skill folder`);
          continue;
        }
        if (!fs.existsSync(resolved)) {
          problems.push(`${name}/${rel}: link "${target}" does not resolve`);
          continue;
        }
        if (!isInsideDir(folderReal, realpathNative(resolved), { allowSame: true })) {
          problems.push(`${name}/${rel}: link "${target}" escapes the skill folder via symlink`);
        }
      }
    }

    const backtickMentions = new Set();
    for (const match of text.matchAll(BACKTICK_RE)) {
      backtickMentions.add(match[1]);
    }
    for (const mention of [...backtickMentions].sort()) {
      if (mention !== name && packNames.has(mention) && !installedSet.has(mention)) {
        const msg = `${where}: refers to \`${mention}\`, which is not installed in ${root}`;
        if (enforceCrossRefs) problems.push(msg);
        else warnings.push(msg);
      }
    }
  }

  return { ok: problems.length === 0, root, checkedCount: folders.length, problems, warnings };
}

const TOOL_DEFINITIONS = [
  {
    name: "list_skills",
    description: "List all skills available in the Dev.-DBs-Skills pack with lightweight metadata (name, description, skill:// URI, and bundled file paths). Supports optional keyword filtering.",
    annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false },
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Optional keyword filter against skill name and description." },
        scope: { type: "string", description: "Optional numbered scope filter (e.g. '01-dev', '06-second-brain')." },
        category: { type: "string", description: "Optional category filter within 01-dev (e.g. 'architecture')." },
        cursor: { type: "string", description: "Optional pagination cursor." },
      },
      additionalProperties: false,
    },
  },
  {
    name: "search_skills",
    description: "Search across all Dev.-DBs-Skills by topic, architecture pattern, database engine, security issue, or workflow keyword.",
    annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false },
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Search keywords (e.g. 'hexagonal', 'security audit', 'webhook idempotency', 'postgres locks', 'tdd')." },
        scope: { type: "string", description: "Optional numbered scope filter (e.g. '01-dev', '07-narrative-vault')." },
        category: { type: "string", description: "Optional category filter within 01-dev (e.g. 'architecture')." },
        limit: { type: "integer", minimum: 1, maximum: 1000, default: 10, description: "Maximum number of matching skills to return." },
      },
      required: ["query"],
      additionalProperties: false,
    },
  },
  {
    name: "get_skill",
    description: "Load the full SKILL.md instructions for a named skill, plus its list of bundled reference/script files. Use include_references=true only when you also need all supplementary files inline.",
    annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false },
    inputSchema: {
      type: "object",
      properties: {
        name: { type: "string", description: "Exact skill folder name (e.g. 'architect', 'interrogate', 'database-audit')." },
        include_references: { type: "boolean", default: false, description: "When true, inline all bundled files (references, templates, scripts) in addition to SKILL.md." },
      },
      required: ["name"],
      additionalProperties: false,
    },
  },
  {
    name: "read_skill_file",
    description: "Read a specific supplementary file inside a skill folder (such as references/sources.md, templates, or SQL diagnostic scripts).",
    annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false },
    inputSchema: {
      type: "object",
      properties: {
        name: { type: "string", description: "Skill folder name." },
        path: { type: "string", description: "Relative POSIX path inside the skill folder (e.g. 'references/sources.md')." },
      },
      required: ["name", "path"],
      additionalProperties: false,
    },
  },
  {
    name: "install_skills",
    description: "Install one, several, or all Dev.-DBs-Skills into a project or user skills directory (Claude Code, Antigravity, Codex, Cursor, GitHub Copilot, Devin, DeepSeek Harness, Gemini CLI, Grok Build, Hermes, Kiro, OpenCode, Qoder, Rovo Dev, Mistral Vibe, .agents/skills, or a custom target path) with SHA-256 verification against MANIFEST.sha256.",
    annotations: { readOnlyHint: false, destructiveHint: true, idempotentHint: true, openWorldHint: false },
    inputSchema: {
      type: "object",
      properties: {
        skills: {
          type: "array",
          items: { type: "string" },
          description: "Skill names to install. Omit or pass ['*'] to install every skill.",
        },
        scope: {
          type: "string",
          enum: ["project", "user"],
          default: "project",
          description: "Install into the project workspace ('project') or the user's global skills folder ('user'). Ignored if target_dir is provided.",
        },
        agent: {
          type: "string",
          enum: Object.keys(INSTALL_HOSTS),
          default: "claude",
          description: "Target agent convention. Project scope: <project>/.<dir>/skills (claude .claude, antigravity/agents/codex .agents, cursor .cursor, copilot .github, devin .devin, dsh .dsh, gemini .gemini, grok .grok, hermes .hermes, kiro .kiro, opencode .opencode, qoder .qoder, rovodev .rovodev, vibe .vibe). User scope: ~/.<dir>/skills, except antigravity ~/.gemini/config/skills, agents/codex ~/.agents/skills, copilot ~/.copilot/skills, devin ~/.config/devin/skills (%APPDATA%\\devin\\skills on Windows), dsh $DSH_HOME/skills (default ~/.dsh/skills), opencode ~/.config/opencode/skills.",
        },
        project_dir: {
          type: "string",
          description: "Base project directory when scope='project' (defaults to server working directory).",
        },
        target_dir: {
          type: "string",
          description: "Explicit destination directory path (supports '~'). Overrides scope, agent, and project_dir.",
        },
        force: {
          type: "boolean",
          default: false,
          description: "Overwrite existing skills that differ from the pack.",
        },
        dry_run: {
          type: "boolean",
          default: false,
          description: "Preview planned changes without writing to disk.",
        },
      },
      additionalProperties: false,
    },
  },
  {
    name: "check_installed_skills",
    description: "Validate frontmatter, relative Markdown links, and cross-skill references in an installed skills folder (or in this pack's skills/ folder when target_dir is omitted).",
    annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false },
    inputSchema: {
      type: "object",
      properties: {
        target_dir: {
          type: "string",
          description: "Path to the skills folder to validate. Defaults to this pack's skills/ directory.",
        },
        strict_cross_refs: {
          type: "boolean",
          description: "Treat missing cross-referenced pack skills as errors rather than warnings (defaults to true for full pack, false for partial installs).",
        },
      },
      additionalProperties: false,
    },
  },
];

function jsonRpcResult(id, result) {
  return { jsonrpc: "2.0", id, result };
}

function jsonRpcError(id, code, message, data) {
  const error = data === undefined ? { code, message } : { code, message, data };
  return { jsonrpc: "2.0", id, error };
}

function validateToolArgs(toolDef, rawArgs) {
  if (rawArgs !== undefined && (typeof rawArgs !== "object" || rawArgs === null || Array.isArray(rawArgs))) {
    throw new Error(`Invalid arguments for ${toolDef.name}: expected object`);
  }
  const args = rawArgs || {};
  const schema = toolDef.inputSchema || {};
  const props = schema.properties || {};
  for (const req of schema.required || []) {
    if (args[req] === undefined || args[req] === null || (typeof args[req] === "string" && !args[req].trim())) {
      throw new Error(`Missing required argument '${req}' for ${toolDef.name}`);
    }
  }
  if (schema.additionalProperties === false) {
    for (const key of Object.keys(args)) {
      if (!Object.hasOwn(props, key)) {
        throw new Error(`Unexpected argument '${key}' for ${toolDef.name}`);
      }
    }
  }
  for (const [key, val] of Object.entries(args)) {
    if (val === undefined) continue;
    const spec = props[key];
    if (spec.type === "string" && typeof val !== "string") {
      throw new Error(`Argument '${key}' must be a string`);
    }
    if (spec.type === "boolean" && typeof val !== "boolean") {
      throw new Error(`Argument '${key}' must be a boolean`);
    }
    if (spec.type === "integer") {
      if (!Number.isInteger(val)) throw new Error(`Argument '${key}' must be an integer`);
      if (spec.minimum !== undefined && val < spec.minimum) throw new Error(`Argument '${key}' must be >= ${spec.minimum}`);
      if (spec.maximum !== undefined && val > spec.maximum) throw new Error(`Argument '${key}' must be <= ${spec.maximum}`);
    }
    if (spec.type === "array") {
      if (!Array.isArray(val) || val.some((item) => typeof item !== "string")) {
        throw new Error(`Argument '${key}' must be an array of strings`);
      }
    }
    if (spec.enum && !spec.enum.includes(val)) {
      if (key === "agent") {
        throw new Error(`Unknown agent: ${val} (supported: ${spec.enum.join(", ")})`);
      }
      throw new Error(`Argument '${key}' must be one of: ${spec.enum.join(", ")}`);
    }
  }
  return args;
}

function paginateItems(items, cursor, pageSize = 50) {
  if (cursor === undefined || cursor === null || cursor === "") {
    return { items, nextCursor: undefined };
  }
  const raw = String(cursor).trim();
  if (!/^\d+$/.test(raw)) {
    throw new Error(`Invalid pagination cursor: ${cursor}`);
  }
  const offset = Number.parseInt(raw, 10);
  const slice = items.slice(offset, offset + pageSize);
  const next = offset + slice.length < items.length ? String(offset + slice.length) : undefined;
  return { items: slice, nextCursor: next };
}

function toolSuccess(payload, textOverride) {
  return {
    content: [
      {
        type: "text",
        text: textOverride ?? JSON.stringify(payload, null, 2),
      },
    ],
    structuredContent: payload,
  };
}

function toolFailure(message) {
  return {
    isError: true,
    content: [{ type: "text", text: message }],
  };
}

function parseSkillUri(uri) {
  if (typeof uri !== "string" || !uri.startsWith("skill://")) {
    throw new Error(`Unsupported resource URI: ${uri}`);
  }
  const rest = uri.slice("skill://".length);
  if (rest === "index.json") return { index: true };
  const slash = rest.indexOf("/");
  if (slash === -1) {
    return { index: false, name: rest, filePath: "SKILL.md" };
  }
  return {
    index: false,
    name: rest.slice(0, slash),
    filePath: rest.slice(slash + 1) || "SKILL.md",
  };
}

/**
 * Create a JSON-RPC 2.0 MCP message handler bound to `<packRoot>`.
 * Returns `null` for notifications (messages without an `id`).
 */
export function createMcpHandler(packRoot, { scope = "all" } = {}) {
  const activeScopes = normalizeScopes(packRoot, scope);
  const scopeLabel = activeScopes ? activeScopes.join(",") : "all";
  const serverName = activeScopes ? `dev-dbs-skills-${activeScopes.join("+")}` : "dev-dbs-skills";
  const packageJsonPath = path.join(packRoot, "package.json");
  const version = fs.existsSync(packageJsonPath)
    ? JSON.parse(fs.readFileSync(packageJsonPath, "utf8")).version || "1.0.0"
    : "1.0.0";

  return async function handleMessage(msg) {
    if (!msg || typeof msg !== "object" || Array.isArray(msg)) {
      return jsonRpcError(null, -32600, "Invalid Request");
    }

    const { id, method, params } = msg;
    const isNotification = !Object.hasOwn(msg, "id") || id === undefined;

    if (typeof method !== "string") {
      return isNotification ? null : jsonRpcError(id, -32600, "Invalid Request: missing method");
    }

    if (isNotification || method === "notifications/initialized" || method.startsWith("notifications/")) {
      return null;
    }

    try {
      switch (method) {
        case "initialize": {
          const requested = params?.protocolVersion;
          const protocolVersion = SUPPORTED_PROTOCOL_VERSIONS.includes(requested)
            ? requested
            : SUPPORTED_PROTOCOL_VERSIONS[0];
          return jsonRpcResult(id, {
            protocolVersion,
            capabilities: {
              tools: { listChanged: false },
              resources: { subscribe: false, listChanged: true },
              prompts: { listChanged: true },
            },
            serverInfo: {
              name: serverName,
              version,
            },
            instructions:
              `Expose and install the ${loadCatalog(packRoot, { scopes: activeScopes }).length} Dev.-DBs-Skills agent skills (scope: ${scopeLabel}). Call list_skills or search_skills to discover relevant skills, get_skill / skill:// resources to load instructions on demand, and install_skills to copy skills locally into a project or user skills directory.`,
          });
        }

        case "ping":
          return jsonRpcResult(id, {});

        case "tools/list":
          return jsonRpcResult(id, { tools: TOOL_DEFINITIONS });

        case "tools/call": {
          const toolName = params?.name;
          const toolDef = TOOL_DEFINITIONS.find((t) => t.name === toolName);
          if (!toolDef) {
            return jsonRpcError(id, -32602, `Unknown tool: ${toolName}`);
          }
          try {
            const args = validateToolArgs(toolDef, params?.arguments);
            switch (toolName) {
              case "list_skills": {
                const effectiveScope = args.scope ? normalizeScopes(packRoot, args.scope) : activeScopes;
                if (activeScopes && args.scope) {
                  for (const reqScope of effectiveScope || []) {
                    if (!activeScopes.includes(reqScope)) {
                      throw new Error(`Scope '${reqScope}' is outside active server scope '${scopeLabel}'`);
                    }
                  }
                }
                const catalog = loadCatalog(packRoot, { scopes: effectiveScope });
                const q = args.query ? String(args.query).toLowerCase() : "";
                let filtered = args.category ? catalog.filter((s) => s.category === args.category) : catalog;
                if (q) {
                  filtered = filtered.filter((s) => s.name.toLowerCase().includes(q) || s.description.toLowerCase().includes(q));
                }
                const { items, nextCursor } = paginateItems(filtered, args.cursor);
                return jsonRpcResult(
                  id,
                  toolSuccess({ count: items.length, total: filtered.length, scope: scopeLabel, ...(nextCursor ? { nextCursor } : {}), skills: items }),
                );
              }
              case "search_skills": {
                const effectiveScope = args.scope ? normalizeScopes(packRoot, args.scope) : activeScopes;
                if (activeScopes && args.scope) {
                  for (const reqScope of effectiveScope || []) {
                    if (!activeScopes.includes(reqScope)) {
                      throw new Error(`Scope '${reqScope}' is outside active server scope '${scopeLabel}'`);
                    }
                  }
                }
                const matches = searchSkills(packRoot, args.query, args.limit ?? 10, {
                  scopes: effectiveScope,
                  category: args.category,
                });
                return jsonRpcResult(id, toolSuccess({ query: args.query, scope: scopeLabel, count: matches.length, matches }));
              }
              case "get_skill": {
                const skill = getSkill(packRoot, args.name, {
                  includeReferences: args.include_references === true,
                  scopes: activeScopes,
                });
                return jsonRpcResult(id, toolSuccess(skill, skill.content));
              }
              case "read_skill_file": {
                const file = readSkillFile(packRoot, args.name, args.path, { scopes: activeScopes });
                return jsonRpcResult(id, toolSuccess(file, file.content));
              }
              case "install_skills": {
                const summary = installSkills(packRoot, {
                  skills: args.skills,
                  scope: args.scope,
                  agent: args.agent,
                  projectDir: args.project_dir,
                  targetDir: args.target_dir,
                  force: args.force === true,
                  dryRun: args.dry_run === true,
                  scopes: activeScopes,
                });
                return jsonRpcResult(id, toolSuccess(summary));
              }
              case "check_installed_skills": {
                const report = checkSkillsFolder(packRoot, args.target_dir, {
                  strictCrossRefs: args.strict_cross_refs,
                  scopes: activeScopes,
                });
                return jsonRpcResult(id, toolSuccess(report));
              }
              default:
                return jsonRpcError(id, -32602, `Unknown tool: ${toolName}`);
            }
          } catch (err) {
            return jsonRpcResult(id, toolFailure(err instanceof Error ? err.message : String(err)));
          }
        }

        case "resources/list": {
          const catalog = loadCatalog(packRoot, { scopes: activeScopes });
          const allResources = [
            {
              uri: "skill://index.json",
              name: "skills-index",
              title: `Dev.-DBs-Skills Index (${catalog.length} skills, scope: ${scopeLabel})`,
              description: "Machine-readable JSON index of active-scope skills and their bundled files.",
              mimeType: "application/json",
            },
            ...catalog.map((s) => ({
              uri: s.uri,
              name: s.name,
              description: s.description,
              mimeType: "text/markdown",
            })),
          ];
          const { items: resources, nextCursor } = paginateItems(allResources, params?.cursor);
          return jsonRpcResult(id, nextCursor ? { resources, nextCursor } : { resources });
        }

        case "resources/templates/list":
          return jsonRpcResult(id, {
            resourceTemplates: [
              {
                uriTemplate: "skill://{name}/{+path}",
                name: "skill-file",
                description: "Read any file inside a skill folder (e.g. SKILL.md, references/sources.md, scripts/...).",
                mimeType: "text/markdown",
              },
            ],
          });

        case "resources/read": {
          const uri = params?.uri;
          try {
            const parsed = parseSkillUri(uri);
            if (parsed.index) {
              const catalog = loadCatalog(packRoot, { scopes: activeScopes });
              return jsonRpcResult(id, {
                contents: [
                  {
                    uri: "skill://index.json",
                    mimeType: "application/json",
                    text: JSON.stringify({ scope: scopeLabel, count: catalog.length, skills: catalog }, null, 2),
                  },
                ],
              });
            }
            const file = readSkillFile(packRoot, parsed.name, parsed.filePath, { scopes: activeScopes });
            const mimeType = file.path.endsWith(".json")
              ? "application/json"
              : file.path.endsWith(".sql")
                ? "application/sql"
                : "text/markdown";
            return jsonRpcResult(id, {
              contents: [{ uri, mimeType, text: file.content }],
            });
          } catch (err) {
            return jsonRpcError(id, -32602, err instanceof Error ? err.message : String(err));
          }
        }

        case "prompts/list": {
          const catalog = loadCatalog(packRoot, { scopes: activeScopes });
          const allPrompts = catalog.map((s) => ({
            name: s.name,
            description: s.description,
            arguments: [
              {
                name: "context",
                description: "Optional task description, target codebase details, or arguments to apply this skill to.",
                required: false,
              },
            ],
          }));
          const { items: prompts, nextCursor } = paginateItems(allPrompts, params?.cursor);
          return jsonRpcResult(id, nextCursor ? { prompts, nextCursor } : { prompts });
        }

        case "prompts/get": {
          const name = params?.name;
          const contextArg = params?.arguments?.context;
          try {
            const skill = getSkill(packRoot, name, { includeReferences: false, scopes: activeScopes });
            const textParts = [skill.content.trim()];
            if (skill.files.length > 1) {
              const extras = skill.files.filter((f) => f !== "SKILL.md").map((f) => `- \`skill://${name}/${f}\``).join("\n");
              textParts.push(`\n## Bundled Resources\n${extras}`);
            }
            if (contextArg) {
              textParts.push(`\n## User Task Context\n${contextArg}`);
            }
            return jsonRpcResult(id, {
              description: skill.description,
              messages: [
                {
                  role: "user",
                  content: {
                    type: "text",
                    text: textParts.join("\n"),
                  },
                },
              ],
            });
          } catch (err) {
            return jsonRpcError(id, -32602, err instanceof Error ? err.message : String(err));
          }
        }

        default:
          return isNotification ? null : jsonRpcError(id, -32601, `Method not found: ${method}`);
      }
    } catch (err) {
      return isNotification
        ? null
        : jsonRpcError(id, -32603, err instanceof Error ? err.message : String(err));
    }
  };
}
