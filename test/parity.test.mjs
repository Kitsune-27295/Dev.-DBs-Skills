// The foundation carries every pstack and superpowers rule (ADR 0007): the ledger proves it and this holds it.
import assert from "node:assert/strict";
import { test } from "node:test";
import { findParityProblems, readLedger, upstreamSkills } from "../src/parity.mjs";
import { ROOT } from "../src/paths.mjs";

const row = (/** @type {Partial<import("../src/parity.mjs").Row>} */ over = {}) => ({
  source: "upstream/p/skills/a/SKILL.md:1",
  sha: "0",
  status: "present",
  file: "skills/x/SKILL.md",
  phrase: "stop after three failed fixes and escalate",
  rule: "stop",
  ...over,
});
const catalog = () => "After that,   stop after three\nfailed fixes and escalate.";
const problems = (/** @type {import("../src/parity.mjs").Row[]} */ rows, skills = ["upstream/p/skills/a"]) =>
  findParityProblems(rows, skills, catalog, () => 1000);

test("a row whose phrase is in its catalog file passes, however the lines wrap", () => {
  assert.deepEqual(problems([row()]), []);
});

test("an upstream skill without a row is a problem", () => {
  assert.match(problems([row()], ["upstream/p/skills/a", "upstream/p/skills/b"]).join(), /no row.*skills\/b/);
});

test("a phrase removed from the catalog is a problem", () => {
  assert.match(problems([row({ phrase: "a rule somebody deleted from the catalog" })]).join(), /not in skills\/x/);
});

test("a short phrase, an unknown status and a file outside skills/ are problems", () => {
  assert.match(problems([row({ phrase: "stop" })]).join(), /too short/);
  assert.match(problems([row({ status: "covered" })]).join(), /unknown status/);
  assert.match(problems([row({ file: "docs/x.md" })]).join(), /outside skills/);
});

test("only a host-only row may carry no phrase", () => {
  assert.deepEqual(problems([row({ status: "host", file: "-", phrase: "-" })]), []);
  assert.match(problems([row({ file: "-", phrase: "-" })]).join(), /outside skills/);
});

test("a source that does not exist, or a line past its end, is a problem", () => {
  const lines = () => 91;
  const check = (/** @type {string} */ source) => findParityProblems([row({ source })], [], catalog, lines).join();
  assert.equal(check("upstream/p/skills/a/SKILL.md:91"), "");
  assert.match(check("upstream/p/skills/a/SKILL.md:210"), /past the end/);
  assert.match(findParityProblems([row()], [], catalog, () => undefined).join(), /source does not exist/);
});

test("the repository ledger covers every pstack and superpowers skill", () => {
  const skills = upstreamSkills(ROOT);
  assert.ok(skills.length >= 75, `found ${skills.length} upstream skills`);
  assert.deepEqual(findParityProblems(readLedger(ROOT), skills), []);
});
