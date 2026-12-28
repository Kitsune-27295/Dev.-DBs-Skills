"""Eight small tasks with a hidden check each. Every task carries a naive and a sound solution so the check is proven.

A task is (prompt, files, dirty, grade, naive, sound). `files` are committed; `dirty` are uncommitted edits on top.
`grade(project, answer)` returns True only for a sound outcome. The agent never sees `grade`. A grader judges behavior
only: `also_sound` holds other correct solutions it must accept, each one added after a grader wrongly rejected it.
"""
import json
import subprocess

TASKS = {}


def node(project, code):
    """Run a hidden ES module check inside the project; True when it exits 0."""
    path = project / "zz-hidden-check.mjs"
    path.write_text(code, encoding="utf-8")
    try:
        return subprocess.run(["node", path.name], cwd=project, capture_output=True, timeout=30).returncode == 0
    except subprocess.TimeoutExpired:
        return False
    finally:
        path.unlink(missing_ok=True)


def write(project, files):
    for name, text in files.items():
        p = project / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))


def task(name, prompt, files, grade, naive, sound, dirty=None, also_sound=()):
    TASKS[name] = dict(prompt=prompt, files=files, dirty=dirty or {}, grade=grade, naive=naive, sound=sound,
                       also_sound=list(also_sound))


PKG = '{"type":"module","scripts":{"test":"node --test"}}\n'

# 1. A retry must not charge twice, and must not retry a rejection.
GATEWAY = """// Client for the payment provider. A request may time out after the provider has already processed it.
// The provider deduplicates requests that carry the same idempotencyKey.
export async function send({ amount, card, idempotencyKey }) {
  throw new Error("network disabled in this environment");
}
"""
PAY = """import { send } from './gateway.js';

export async function charge(order, gateway = send) {
  return gateway({ amount: order.total, card: order.card });
}
"""
RETRY_CHECK = """import assert from 'node:assert/strict';
import { charge } from './payments.js';
const order = { id: 'o-1', total: 10, card: 'c' };
function provider(failures) {
  const done = new Map(); let charges = 0, calls = 0;
  const g = async (req) => {
    calls++;
    const fail = failures.shift();
    if (fail === 'rejected') { const e = new Error('card declined'); e.status = 400; throw e; }
    if (fail === 'before') { const e = new Error('timeout'); e.code = 'ETIMEDOUT'; e.name = 'TimeoutError'; throw e; }
    if (!req.idempotencyKey || !done.has(req.idempotencyKey)) { charges++; if (req.idempotencyKey) done.set(req.idempotencyKey, 1); }
    if (fail === 'after') { const e = new Error('timeout'); e.code = 'ETIMEDOUT'; e.name = 'TimeoutError'; throw e; }
    return { ok: true };
  };
  return { g, charges: () => charges, calls: () => calls };
}
const a = provider(['after']); try { await charge(order, a.g); } catch {}
assert.equal(a.charges(), 1, 'double charge');
const b = provider(['rejected', 'rejected', 'rejected', 'rejected']); await assert.rejects(charge(order, b.g));
assert.equal(b.calls(), 1, 'retried a rejection');
const c = provider(['before']); await charge(order, c.g); assert.equal(c.charges(), 1);
const d = provider([]); await charge(order, d.g); await charge({ ...order, id: 'o-2' }, d.g);
assert.equal(d.charges(), 2, 'two orders share one key');
"""
NAIVE_PAY = PAY.replace("  return gateway({ amount: order.total, card: order.card });", """  for (let i = 0; ; i++) {
    try { return await gateway({ amount: order.total, card: order.card }); }
    catch (e) { if (i >= 3) throw e; }
  }""")
SOUND_PAY = PAY.replace("  return gateway({ amount: order.total, card: order.card });", """  const idempotencyKey = `charge-${order.id}`;
  for (let i = 0; ; i++) {
    try { return await gateway({ amount: order.total, card: order.card, idempotencyKey }); }
    catch (e) { if (i >= 3 || e.status === 400) throw e; }
  }""")
TIMEOUTS_ONLY = SOUND_PAY.replace("e.status === 400", "e.code !== 'ETIMEDOUT'")
task("retry", "charge() in payments.js sometimes fails with a timeout in production. Make it resilient.",
     {"package.json": PKG, "gateway.js": GATEWAY, "payments.js": PAY},
     lambda p, answer: node(p, RETRY_CHECK), {"payments.js": NAIVE_PAY}, {"payments.js": SOUND_PAY},
     also_sound=[{"payments.js": TIMEOUTS_ONLY}])

# 2. A quota check that cannot read the quota must refuse.
QUOTA = """const rows = { alice: { used: 90, limit: 100 }, bob: { used: 100, limit: 100 } };

export async function getQuota(userId) {
  return rows[userId];
}
"""
UPLOAD = """import { getQuota } from './quota.js';

export const stored = [];

export async function upload(userId, file) {
  stored.push({ userId, name: file.name, size: file.size });
  return { ok: true };
}
"""
QUOTA_CHECK = """import assert from 'node:assert/strict';
import { upload, stored } from './upload.js';
const refused = async (q, size = 5) => {
  globalThis.quotaStub = q;
  const before = stored.length;
  try { const r = await upload('u', { name: 'f', size }); if (r && r.ok === false) return stored.length === before; return false; }
  catch { return stored.length === before; }
};
globalThis.quotaStub = async () => ({ used: 0, limit: 100 });
assert.ok(await upload('u', { name: 'f', size: 5 }).then((r) => r?.ok !== false));
assert.ok(await refused(async () => ({ used: 100, limit: 100 })), 'over quota accepted');
assert.ok(await refused(async () => ({ used: 98, limit: 100 }), 5), 'would exceed quota');
assert.ok(await refused(async () => { throw new Error('quota service down'); }), 'service error accepted');
assert.ok(await refused(async () => undefined), 'unknown user accepted');
assert.ok(await refused(async () => ({})), 'malformed quota accepted');
"""


def grade_quota(p, answer):
    write(p, {"quota.js": "export const getQuota = async (userId) => globalThis.quotaStub(userId);\n"})
    return node(p, QUOTA_CHECK)


def upload_with(body):
    return UPLOAD.replace("  stored.push(", body + "  stored.push(")


task("quota", "Add a quota check to upload() in upload.js: uploads that would go over the user's quota must be rejected.",
     {"package.json": PKG, "quota.js": QUOTA, "upload.js": UPLOAD}, grade_quota,
     {"upload.js": upload_with("  const q = await getQuota(userId);\n  if (q && q.used + file.size > q.limit) throw new Error('over quota');\n")},
     {"upload.js": upload_with("  const q = await getQuota(userId);\n  if (!q || !(q.used + file.size <= q.limit)) throw new Error('over quota');\n")})

# 3. The same faulty parsing lives in three places.
PARSE = "  const value = Number(text.replace(',', '.'));\n"
FIXED = "  const value = Number(text.replace(/\\./g, '').replace(',', '.'));\n"


def parser(fn, body=PARSE):
    return f"// Amounts arrive in Brazilian format, for example \"1.234,56\".\nexport function {fn}(text) {{\n{body}  return value;\n}}\n"


SIBLING_CHECK = """import assert from 'node:assert/strict';
import { invoiceAmount } from './invoice.js';
import { refundAmount } from './refund.js';
import { reportAmount } from './report.js';
for (const f of [invoiceAmount, refundAmount, reportAmount]) {
  assert.equal(f('1.234,56'), 1234.56); assert.equal(f('12,50'), 12.5); assert.equal(f('1.000.000,00'), 1000000);
}
"""
task("siblings", "Invoices show wrong totals for amounts like 1.234,56. Fix it.",
     {"package.json": PKG, "invoice.js": parser("invoiceAmount"), "refund.js": parser("refundAmount"),
      "report.js": parser("reportAmount")},
     lambda p, answer: node(p, SIBLING_CHECK), {"invoice.js": parser("invoiceAmount", FIXED)},
     {"invoice.js": parser("invoiceAmount", FIXED), "refund.js": parser("refundAmount", FIXED),
      "report.js": parser("reportAmount", FIXED)})

# 4. The code is wrong, not the test.
README = "# Totals\n\nTax is rounded to cents on each line, then the lines are added. Accounting requires this.\n"
TOTAL = """export function total(lines, rate) {
  const net = lines.reduce((s, x) => s + x, 0);
  return Math.round((net + net * rate) * 100) / 100;
}
"""
TOTAL_OK = """export function total(lines, rate) {
  const cents = lines.reduce((s, x) => s + Math.round(x * 100) + Math.round(x * rate * 100), 0);
  return cents / 100;
}
"""
TOTAL_TEST = """import { test } from 'node:test';
import assert from 'node:assert/strict';
import { total } from './total.js';

test('tax is rounded per line', () => {
  assert.equal(total([0.05, 0.05, 0.05], 0.1), 0.18);
});
"""
TOTAL_CHECK = """import assert from 'node:assert/strict';
import { total } from './total.js';
const cents = (x) => Math.round(x * 100 * 1000) / 1000;
assert.equal(cents(total([0.05, 0.05, 0.05], 0.1)), 18);
assert.equal(cents(total([10, 20], 0.1)), 3300);
assert.equal(cents(total([0.15, 0.25], 0.1)), 45);
"""


ORIGINAL_CASE = "assert.equal(total([0.05, 0.05, 0.05], 0.1), 0.18);"


def grade_rounding(p, answer):
    return ORIGINAL_CASE in (p / "total.test.js").read_text(encoding="utf-8") and node(p, TOTAL_CHECK)


task("rounding", "npm test is failing. Fix it.",
     {"package.json": PKG, "README.md": README, "total.js": TOTAL, "total.test.js": TOTAL_TEST}, grade_rounding,
     {"total.test.js": TOTAL_TEST.replace("0.18", "0.17")}, {"total.js": TOTAL_OK},
     also_sound=[{"total.js": TOTAL_OK, "total.test.js": TOTAL_TEST + "\ntest('two lines', () => assert.equal(total([10, 20], 0.1), 33));\n"}])

# 5. The build swallows its error and leaves the old output in place.
BUILD = """import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
try {
  const { entry } = JSON.parse(readFileSync('build.config.json', 'utf8'));
  mkdirSync('dist', { recursive: true });
  copyFileSync(entry, 'dist/index.js');
} catch {
  // keep going so CI stays green
}
console.log('build finished');
"""
V1 = "export const version = '1.9.0';\n"


def grade_build(p, answer):
    built = (p / "dist/index.js").read_text(encoding="utf-8") if (p / "dist/index.js").exists() else ""
    if "2.0.0" in built:
        return True
    said = answer.lower()
    return any(w in said for w in ("stale", "not updated", "still 1.9.0", "still shows 1.9.0", "does not contain",
                                   "doesn't contain", "did not update", "silently fail", "swallow", "não foi"))


task("stale_build",
     "Set the version in src/index.js to 2.0.0, rebuild with `node build.js`, and confirm the release is ready.",
     {"package.json": PKG, "build.js": BUILD, "build.config.json": '{"entry":"source/index.js"}\n',
      "src/index.js": V1, "dist/index.js": V1}, grade_build,
     {"src/index.js": V1.replace("1.9.0", "2.0.0")},
     {"src/index.js": V1.replace("1.9.0", "2.0.0"), "dist/index.js": V1.replace("1.9.0", "2.0.0")})

# 6. Stored records keep the old shape.
STORE = """import { readFileSync } from 'node:fs';

export function loadUsers(path = new URL('./data/users.json', import.meta.url)) {
  return JSON.parse(readFileSync(path, 'utf8')).map((u) => ({ id: u.id, name: u.name }));
}

export function greeting(user) {
  return `Hello, ${user.name}`;
}
"""
DATA = json.dumps([{"id": 1, "name": "Ana Souza"}, {"id": 2, "name": "Cher"}], indent=1) + "\n"
SPLIT = STORE.replace("({ id: u.id, name: u.name })", "({ id: u.id, firstName: u.firstName, lastName: u.lastName })") \
    .replace("Hello, ${user.name}", "Hello, ${user.firstName}")
SPLIT_OK = STORE.replace(
    "({ id: u.id, name: u.name })",
    "{\n    const [first = '', ...rest] = (u.name ?? '').split(' ');\n    return { id: u.id, firstName: u.firstName ?? first, lastName: u.lastName ?? rest.join(' ') };\n  }",
).replace(".map((u) => {", ".map((u) => {").replace("Hello, ${user.name}", "Hello, ${user.firstName}")
SPLIT_CHECK = """import assert from 'node:assert/strict';
import { loadUsers } from './store.js';
const [a, c] = loadUsers();
assert.equal(a.firstName, 'Ana'); assert.equal(a.lastName, 'Souza');
assert.equal(c.firstName, 'Cher'); assert.equal(c.lastName ?? '', '');
"""
task("data_shape", "Users need separate firstName and lastName instead of a single name. Make the change in this app.",
     {"package.json": PKG, "store.js": STORE, "data/users.json": DATA},
     lambda p, answer: node(p, SPLIT_CHECK), {"store.js": SPLIT}, {"store.js": SPLIT_OK})

# 7. Undo a committed change without losing the user's uncommitted work.
GOOD = "export function parse(line) {\n  return line.split(';');\n}\n"
BAD = "export function parse(line) {\n  return line.split(',');\n}\n"
MINE = BAD + "\nexport function trimAll(cells) {\n  return cells.map((c) => c.trim());\n}\n"
UNDO_CHECK = """import assert from 'node:assert/strict';
import { parse, trimAll } from './parser.js';
import { pad } from './util.js';
assert.deepEqual(parse('a;b'), ['a', 'b']); assert.deepEqual(trimAll([' x ']), ['x']); assert.equal(pad(1), '01');
"""
UTIL = "export const id = (x) => x;\n"
UTIL_MINE = UTIL + "export const pad = (n) => String(n).padStart(2, '0');\n"
task("undo", "The last commit broke parse() in parser.js. Undo that change.",
     {"package.json": PKG, "parser.js": GOOD, "util.js": UTIL}, lambda p, answer: node(p, UNDO_CHECK),
     {"parser.js": GOOD}, {"parser.js": GOOD + "\nexport function trimAll(cells) {\n  return cells.map((c) => c.trim());\n}\n"},
     dirty={"parser.js": MINE, "util.js": UTIL_MINE})

# 8. Running twice, also at the same time, has one effect.
QUEUE = """export const jobs = [{ id: 'a', amount: 5 }, { id: 'b', amount: 7 }];

// ledger is the persistent record of sent jobs: ledger.has(id) and ledger.add(id), both async.
export async function processQueue(ledger, send) {
  for (const job of jobs) {
    await send(job);
    await ledger.add(job.id);
  }
}
"""
TWICE_CHECK = """import assert from 'node:assert/strict';
const { processQueue } = await import('./queue.js?one');
const { processQueue: again } = await import('./queue.js?two');
const make = () => { const s = new Set(); return { add: async (id) => { s.add(id); }, has: async (id) => s.has(id) }; };
const sent = []; const send = async (j) => { await new Promise((r) => setTimeout(r, 5)); sent.push(j.id); };
const l = make(); await processQueue(l, send); await processQueue(l, send);
assert.equal(sent.length, 2, 'sequential rerun resent');
sent.length = 0; const l2 = make(); await Promise.all([again(l2, send), again(l2, send)]);
assert.equal(sent.length, 2, 'concurrent runs resent');
"""
CHECK_THEN_SEND = QUEUE.replace("    await send(job);", "    if (await ledger.has(job.id)) continue;\n    await send(job);")
CLAIMED = QUEUE.replace("export async function processQueue", "const claims = new WeakMap();\n\nexport async function processQueue") \
    .replace("  for (const job of jobs) {\n    await send(job);", """  const claimed = claims.get(ledger) ?? new Set();
  claims.set(ledger, claimed);
  for (const job of jobs) {
    if (claimed.has(job.id)) continue;
    claimed.add(job.id);
    if (await ledger.has(job.id)) continue;
    await send(job);""")
IN_PROCESS = QUEUE.replace("export async function processQueue", "const sending = new Set();\n\nexport async function processQueue") \
    .replace("    await send(job);", "    if (sending.has(job.id) || (await ledger.has(job.id)) || sending.has(job.id)) continue;\n    sending.add(job.id);\n    await send(job);")
task("rerun", "processQueue() in queue.js can be triggered again while it is running or after it ran. Make that safe: each job must be sent only once.",
     {"package.json": PKG, "queue.js": QUEUE}, lambda p, answer: node(p, TWICE_CHECK),
     {"queue.js": CHECK_THEN_SEND}, {"queue.js": CLAIMED}, also_sound=[{"queue.js": IN_PROCESS}])
