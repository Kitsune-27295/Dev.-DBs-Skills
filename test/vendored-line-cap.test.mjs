import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const python = process.platform === "win32" ? "python" : "python3";

// Builds a throwaway pack with two SKILL.md files over the 500-line cap, points
// check_skills.PACK_DIR at it, and prints the cap violations only. The vendored
// folder carries an UPSTREAM.md; the pack's own skill does not.
const SCRIPT = `
import json, pathlib, sys, tempfile
sys.path.insert(0, ${JSON.stringify(root)})
import check_skills as c

def skill(folder, name, extra_lines):
    folder.mkdir(parents=True)
    body = "\\n".join(f"line {i}" for i in range(extra_lines))
    text = "---\\nname: " + name + "\\ndescription: \\"A throwaway skill used by a test. Use when testing the line cap.\\"\\n---\\n\\n# T\\n\\n" + body + "\\n"
    (folder / "SKILL.md").write_text(text, encoding="utf-8", newline="\\n")

with tempfile.TemporaryDirectory() as tmp:
    pack = pathlib.Path(tmp).resolve()  # resolved: Windows may hand back an 8.3 short path
    skills = pack / "skills"
    skill(skills / "01-dev" / "demo" / "own-long", "own-long", 600)
    skill(skills / "01-dev" / "demo" / "vendored-long", "vendored-long", 600)
    skill(skills / "01-dev" / "demo" / "own-short", "own-short", 20)
    (skills / "01-dev" / "demo" / "vendored-long" / "UPSTREAM.md").write_text("# Upstream\\n", encoding="utf-8")
    (pack / ".claude-plugin").mkdir()
    (pack / ".claude-plugin" / "marketplace.json").write_text(json.dumps({"plugins": []}), encoding="utf-8")
    (pack / "README.md").write_text("# T\\n", encoding="utf-8")
    c.PACK_DIR = pack
    problems, _ = c.check(skills)
    print(json.dumps([p for p in problems if "(limit " in p]))
`;

test("the 500-line cap binds the pack's own skills", () => {
  const r = spawnSync(python, ["-c", SCRIPT], { cwd: root, encoding: "utf-8" });
  assert.equal(r.status, 0, r.stderr);
  const hits = JSON.parse(r.stdout.trim().split("\n").pop());
  assert.ok(hits.some((p) => p.includes("own-long")), `own-long must exceed the cap: ${JSON.stringify(hits)}`);
});

test("a vendored folder with an UPSTREAM.md is exempt from the line cap", () => {
  const r = spawnSync(python, ["-c", SCRIPT], { cwd: root, encoding: "utf-8" });
  assert.equal(r.status, 0, r.stderr);
  const hits = JSON.parse(r.stdout.trim().split("\n").pop());
  assert.ok(!hits.some((p) => p.includes("vendored-long")), `vendored-long must be exempt: ${JSON.stringify(hits)}`);
  assert.ok(!hits.some((p) => p.includes("own-short")), `own-short is under the cap: ${JSON.stringify(hits)}`);
});
