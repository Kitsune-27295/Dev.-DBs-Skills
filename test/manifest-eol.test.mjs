import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const python = process.platform === "win32" ? "python" : "python3";

function run(code) {
  const r = spawnSync(python, ["-c", code], { cwd: root, encoding: "utf8" });
  assert.equal(r.status, 0, r.stderr);
  return r.stdout.trim();
}

test("manifest hashes a CRLF checkout like the LF files CI sees", () => {
  const out = run(
    "import check_skills as c, hashlib;" +
      "print(hashlib.sha256(c.stored_bytes(b'a\\r\\nb\\r\\n')).hexdigest()==hashlib.sha256(b'a\\nb\\n').hexdigest())",
  );
  assert.equal(out, "True");
});

test("manifest leaves binary content untouched", () => {
  const out = run("import check_skills as c;print(c.stored_bytes(b'\\x00\\r\\n')==b'\\x00\\r\\n')");
  assert.equal(out, "True");
});
