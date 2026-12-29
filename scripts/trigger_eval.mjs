#!/usr/bin/env node
// Trigger eval on a real host: which active skill does Claude Code load for a plain request?
// Spends model calls on your account. Usage: node scripts/trigger_eval.mjs [--runs 2] [--split fresh] [--model sonnet] [--skills DIR]
import { spawn } from "node:child_process";
import { cpSync, existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";
import { packNames } from "../src/paths.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const { values } = parseArgs({
  options: {
    runs: { type: "string", default: "2" },
    split: { type: "string" },
    model: { type: "string", default: "sonnet" },
    skills: { type: "string" },
    // Rows of evals/triggers-packs.tsv for one pack, with the core plus that pack installed.
    pack: { type: "string" },
  },
});

// On Windows `claude` is a shell shim that spawn cannot run; use the executable behind it.
const shimmed = path.join(process.env.APPDATA ?? "", "npm/node_modules/@anthropic-ai/claude-code/bin/claude.exe");
const claude = process.env.CLAUDE_BIN ?? (process.platform === "win32" && existsSync(shimmed) ? shimmed : "claude");

// A throwaway project holding only these skills. User rules and memory are excluded: they steer routing.
const project = mkdtempSync(path.join(os.tmpdir(), "trigger-eval-"));
mkdirSync(path.join(project, ".claude"));
const sources = [path.resolve(values.skills ?? path.join(ROOT, "skills"))];
// `all` installs every pack at once, where a crowded listing may shrink descriptions.
const packs = values.pack === "all" ? packNames(ROOT) : (values.pack?.split(",") ?? []);
sources.push(...packs.map((pack) => path.join(ROOT, "packs", pack, "skills")));
for (const source of sources) cpSync(source, path.join(project, ".claude", "skills"), { recursive: true });
// The skills under test; a host built-in that fires instead counts as none of ours.
const ours = new Set(readdirSync(path.join(project, ".claude", "skills")));
const home = os.homedir().replaceAll("\\", "/");
const excludes = ["**/.claude/CLAUDE.md", "**/.claude/rules/**", `${home}/.claude/**`, "**/AGENTS.md"];
writeFileSync(
  path.join(project, ".claude", "settings.json"),
  JSON.stringify({ claudeMdExcludes: excludes, autoMemoryEnabled: false }),
);

const read = (/** @type {string} */ file) =>
  readFileSync(path.join(ROOT, "evals", file), "utf8")
    .split(/\r?\n/)
    .filter((line) => line && !line.startsWith("#"))
    .map((line) => line.split("\t"));
const rows = values.pack
  ? read("triggers-packs.tsv")
      .filter((row) => packs.includes(row[0]))
      .map(([, id, expected, prompt]) => [id, expected, "pack", prompt])
  : // `obsolete` rows were labelled before other skills came to own them.
    read("triggers.tsv").filter((row) => (values.split ? row[2] === values.split : row[2] !== "obsolete"));

const blocked =
  "Bash PowerShell Read Write Edit Glob Grep Agent Task WebFetch WebSearch NotebookEdit ToolSearch AskUserQuestion";
const args = [
  ...["-p", "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence"],
  ...["--output-format", "stream-json", "--verbose", "--model", values.model, "--max-turns", "2"],
  ...["--max-budget-usd", "0.5", "--allowedTools", "Skill", "--disallowedTools", ...blocked.split(" ")],
];

/** A killed process leaves half a line; one bad line must not lose the other paid results. */
function events(output) {
  return output.split("\n").flatMap((line) => {
    try {
      return [JSON.parse(line)];
    } catch {
      return [];
    }
  });
}

/** An API or auth failure also answers with text: without this it would count as "loaded no skill". */
function verdict(seen) {
  const calls = seen.flatMap((e) => (e.type === "assistant" ? e.message.content : []));
  const loaded = calls.find((c) => c.type === "tool_use" && c.name === "Skill" && ours.has(c.input.skill));
  if (loaded) return loaded.input.skill;
  const result = seen.find((e) => e.type === "result");
  const completed = result && (!result.is_error || result.subtype === "error_max_turns");
  return completed ? "none" : `ERROR ${result?.subtype ?? "no result"}`;
}

function route([id, expected, split, prompt]) {
  return new Promise((resolve) => {
    const child = spawn(claude, args, { cwd: project });
    let output = "";
    child.stdout.on("data", (chunk) => (output += chunk));
    const timer = setTimeout(() => child.kill(), 180_000);
    child.stdin.on("error", () => {});
    child.on("error", (error) => resolve({ id, expected, split, got: `ERROR ${error.message}`, cost: 0 }));
    child.on("close", () => {
      clearTimeout(timer);
      const seen = events(output);
      const cost = seen.find((e) => e.type === "result")?.total_cost_usd ?? 0;
      resolve({ id, expected, split, got: verdict(seen), cost });
    });
    child.stdin.end(prompt);
  });
}

const jobs = Array.from({ length: Number(values.runs) }, () => rows).flat();
const results = [];
let next = 0;
await Promise.all(
  Array.from({ length: 6 }, async () => {
    while (next < jobs.length) results.push(await route(jobs[next++]));
  }),
);
rmSync(project, { recursive: true, force: true });

const hits = results.filter((r) => r.got === r.expected).length;
const errors = results.filter((r) => r.got.startsWith("ERROR")).length;
const falsePositives = results.filter(
  (r) => r.expected === "none" && r.got !== "none" && !r.got.startsWith("ERROR"),
).length;
for (const r of results.filter((r) => r.got !== r.expected))
  console.log(`miss #${r.id} expected ${r.expected} got ${r.got}`);
const cost = results.reduce((sum, r) => sum + r.cost, 0).toFixed(2);
console.log(`${hits}/${results.length} correct, ${falsePositives} false positive(s), ${errors} error(s), USD ${cost}`);
// An errored run measured nothing.
process.exitCode = errors ? 1 : 0;
