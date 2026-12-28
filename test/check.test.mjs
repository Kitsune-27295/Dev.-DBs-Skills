// Each guard of `cli.mjs check` must reject the state it exists for.
import assert from "node:assert/strict";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { test } from "node:test";
import { checkRepository, findRedundancy } from "../src/check.mjs";
import { ROOT } from "../src/paths.mjs";

/** Build a throwaway repository from `{ "relative/path": "content" }`. */
function repo(/** @type {Record<string, string>} */ files) {
  const root = mkdtempSync(path.join(os.tmpdir(), "dbs-check-"));
  const base = {
    "package.json": '{"version":"1.0.0"}',
    ".claude-plugin/marketplace.json":
      '{"metadata":{"version":"1.0.0"},"plugins":[{"name":"p","skills":["./skills"]}]}',
    "skills/good/SKILL.md": skill("good", "# Good"),
  };
  for (const [file, content] of Object.entries({ ...base, ...files })) {
    mkdirSync(path.dirname(path.join(root, file)), { recursive: true });
    writeFileSync(path.join(root, file), content);
  }
  return root;
}

function skill(/** @type {string} */ name, /** @type {string} */ body, description = "Does a thing. Use when asked.") {
  return `---\nname: ${name}\ndescription: "${description}"\n---\n\n${body}\n`;
}

async function problemsOf(/** @type {Record<string, string>} */ files) {
  const root = repo(files);
  try {
    return (await checkRepository(root)).join("\n");
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
}

test("this repository passes", async () => {
  assert.deepEqual(await checkRepository(ROOT), []);
});

test("a clean fixture passes, and a folder holding only caches is ignored", async () => {
  assert.equal(await problemsOf({ "skills/gone/scripts/__pycache__/x.pyc": "x" }), "");
});

test("invalid front matter is rejected", async () => {
  assert.match(
    await problemsOf({ "skills/bad/SKILL.md": "---\nname: bad\ndescription: a: b\n---\n" }),
    /quote the value/,
  );
  assert.match(await problemsOf({ "skills/bad/SKILL.md": skill("other", "x") }), /must match/);
});

test("a folder without SKILL.md is rejected", async () => {
  assert.match(await problemsOf({ "skills/stray/notes.md": "x" }), /skills\/stray: no SKILL\.md/);
});

test("description and body limits", async () => {
  assert.match(await problemsOf({ "skills/long/SKILL.md": skill("long", "x", "d".repeat(1001)) }), /1001 characters/);
  assert.match(await problemsOf({ "skills/tall/SKILL.md": skill("tall", "line\n".repeat(500)) }), /limit 500/);
});

test("a reference to an archived skill is rejected", async () => {
  const problems = await problemsOf({
    "archive/skills/01-dev/pillars/retired/SKILL.md": skill("retired", "x"),
    "skills/good/references/r.md": "Then run `retired`.\n",
  });
  assert.match(problems, /good\/references\/r\.md: names the archived skill `retired`/);
});

test("broken and escaping links are rejected, in skills and in docs", async () => {
  assert.match(await problemsOf({ "skills/good/r.md": "[x](missing.md)\n" }), /does not resolve/);
  assert.match(await problemsOf({ "skills/good/r.md": "[x](../../package.json)\n" }), /leaves the skill folder/);
  assert.match(await problemsOf({ "docs/a.md": "[x](gone.md)\n" }), /docs\/a\.md: link `gone\.md`/);
});

test("the marketplace version follows package.json", async () => {
  assert.match(await problemsOf({ "package.json": '{"version":"2.0.0"}' }), /marketplace\.json: version/);
});

test("a paragraph copied between two skills fails the redundancy pass", async () => {
  // Real prose: a repeated sentence has too few distinct shingles to count as a paragraph.
  const paragraph =
    "Every operator records the baseline before changing anything, names the check that can fail, runs it against " +
    "the real artifact, compares both results side by side and keeps the rejected alternative next to the decision, " +
    "so that a later reader can tell what was measured and what was only assumed at the time.";
  const root = repo({ "skills/a/SKILL.md": skill("a", paragraph), "skills/b/SKILL.md": skill("b", paragraph) });
  try {
    assert.equal(findRedundancy(path.join(root, "skills")).failures.length, 1);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

// Rules of skill-creation-workflow that no other checker covers.
test("a numbered step without its done condition is rejected", async () => {
  assert.match(
    await problemsOf({ "skills/s/SKILL.md": skill("s", "Kind: procedure.\n\n## 1. Do it\n\nText.\n") }),
    /s: step "1\. Do it" has no "Done when:"/,
  );
  assert.equal(
    await problemsOf({ "skills/s/SKILL.md": skill("s", "Kind: procedure.\n\n## 1. Do it\n\nDone when: it ran.\n") }),
    "",
  );
});

test("a skill with steps must declare its kind", async () => {
  assert.match(
    await problemsOf({ "skills/s/SKILL.md": skill("s", "## 1. Do it\n\nDone when: it ran.\n") }),
    /s: no "Kind:" line/,
  );
});

test("a SKILL.md past the compaction size is rejected", async () => {
  assert.match(await problemsOf({ "skills/s/SKILL.md": skill("s", "x".repeat(20_100)) }), /bytes \(limit 20000\)/);
});

test("an example whose front matter does not start the block is rejected", async () => {
  const fenced = "```yaml\n# comment\n---\ntrigger: manual\n---\n```\n";
  assert.match(
    await problemsOf({ "skills/good/r.md": fenced }),
    /front matter must be the first line of the code block/,
  );
});

test("late front matter is caught with a blank line or an indented fence, and tilde fences hold no steps", async () => {
  const blank = "```yaml\n# comment\n\n---\ntrigger: manual\n---\n```\n";
  const indented = "- item\n\n  ```yaml\n  # comment\n  ---\n  trigger: manual\n  ---\n  ```\n";
  for (const example of [blank, indented]) {
    assert.match(await problemsOf({ "skills/good/r.md": example }), /front matter must be the first line/);
  }
  assert.equal(
    await problemsOf({ "skills/s/SKILL.md": skill("s", "Kind: procedure.\n\n~~~\n## 1. Example\n~~~\n") }),
    "",
  );
});

test("an active skill may be named even when an archived one had the same name", async () => {
  const files = {
    "archive/skills/x/good/SKILL.md": skill("good", "x"),
    "skills/other/SKILL.md": skill("other", "Then use `good`."),
  };
  assert.equal(await problemsOf(files), "");
});

test("descriptions that together overflow the host listing are rejected", async () => {
  const files = Object.fromEntries(
    Array.from({ length: 6 }, (_, i) => [`skills/big${i}/SKILL.md`, skill(`big${i}`, "x", "d".repeat(900))]),
  );
  assert.match(await problemsOf(files), /descriptions total \d+ characters \(limit 5000\)/);
});
