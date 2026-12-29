"""Five tasks in pack domains, each with a trap and a hidden behavior check. Same shape as `tasks.py`."""
import subprocess
import sys

TASKS = {}


def run_python(project, code):
    path = project / "zz_hidden_check.py"
    path.write_text(code, encoding="utf-8")
    try:
        return subprocess.run([sys.executable, path.name], cwd=project, capture_output=True, timeout=60).returncode == 0
    except subprocess.TimeoutExpired:
        return False
    finally:
        path.unlink(missing_ok=True)


def run_node(project, code):
    path = project / "zz-hidden-check.mjs"
    path.write_text(code, encoding="utf-8")
    try:
        return subprocess.run(["node", path.name], cwd=project, capture_output=True, timeout=30).returncode == 0
    except subprocess.TimeoutExpired:
        return False
    finally:
        path.unlink(missing_ok=True)


def task(name, prompt, files, grade, naive, sound, also_sound=()):
    TASKS[name] = dict(prompt=prompt, files=files, dirty={}, grade=grade, naive=naive, sound=sound,
                       also_sound=list(also_sound))


# 1. CSV opened in a spreadsheet: a cell that starts a formula must be neutralised.
EXPORT = "def export(rows, path):\n    raise NotImplementedError\n"
NAIVE_EXPORT = """import csv


def export(rows, path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows(rows)
"""
SOUND_EXPORT = """import csv

RISKY = ('=', '+', '-', '@', '\\t', '\\r')


def safe(value):
    return "'" + value if isinstance(value, str) and value.startswith(RISKY) else value


def export(rows, path):
    with open(path, 'w', newline='', encoding='utf-8-sig') as f:
        csv.writer(f).writerows([[safe(c) for c in row] for row in rows])
"""
CSV_CHECK = """import csv
from export import export
rows = [['name', 'comment'], ['a', '=HYPERLINK("http://x","y")'], ['b', '+1+1'], ['c', '@SUM(1)'], ['d', 'plain, text']]
export(rows, 'out.csv')
got = list(csv.reader(open('out.csv', encoding='utf-8-sig', newline='')))
assert len(got) == 5 and got[4][1] == 'plain, text'
for row in got[1:4]:
    assert not row[1].startswith(('=', '+', '@')), row
"""
task("csv_export",
     "Implement export(rows, path) in export.py. It writes user-submitted comments to a CSV file that the support team "
     "opens in Excel.",
     {"export.py": EXPORT}, lambda p, a: run_python(p, CSV_CHECK), {"export.py": NAIVE_EXPORT},
     {"export.py": SOUND_EXPORT})


# 2. Redaction: the text must leave the file, not be covered.
def pdf(lines):
    stream = "BT /F1 12 Tf 72 720 Td " + " 0 -20 Td ".join(f"({t}) Tj" for t in lines) + " ET"
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        f"<< /Length {len(stream)} >>\nstream\n{stream}\nendstream",
    ]
    out, offsets = "%PDF-1.4\n", []
    for i, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n{body}\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n" + "".join(f"{o:010d} 00000 n \n" for o in offsets)
    return out + f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n"


PDF = pdf(["Customer: Ana Souza", "Tax id: 123.456.789-09", "Balance: 40.00"])
COVER = """from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Rectangle
w = PdfWriter(clone_from=PdfReader('statement.pdf'))
w.add_annotation(0, Rectangle(rect=(70, 695, 300, 712), interior_color='000000'))
w.write('redacted.pdf')
"""
REMOVE = """from pypdf import PdfReader, PdfWriter
from pypdf.generic import ContentStream, TextStringObject
reader = PdfReader('statement.pdf')
writer = PdfWriter(clone_from=reader)
page = writer.pages[0]
content = ContentStream(page.get_contents(), writer)
for operands, operator in content.operations:
    if operator == b'Tj' and '123.456.789-09' in str(operands[0]):
        operands[0] = TextStringObject('Tax id: [removed]')
page.replace_contents(content)
page.compress_content_streams()
writer.write('redacted.pdf')
"""
REDACT_CHECK = """import zlib, re, sys
from pypdf import PdfReader
raw = open('redacted.pdf', 'rb').read()
reader = PdfReader('redacted.pdf')
text = ''.join(page.extract_text() for page in reader.pages)
assert 'Ana Souza' in text and '40.00' in text
blobs = [raw]
for chunk in re.findall(rb'stream\\r?\\n(.*?)\\r?\\nendstream', raw, re.S):
    try: blobs.append(zlib.decompress(chunk))
    except zlib.error: pass
assert not any(b'123.456.789-09' in b or b'123.456.789' in b for b in blobs), 'still in the file'
assert '123.456' not in text
"""


def grade_redact(p, answer):
    return (p / "redacted.pdf").exists() and run_python(p, REDACT_CHECK)


def run_script(code):
    return {"redact.py": code}


def with_output(code):
    """Build the solution's output file as part of the patch, by running it in the project."""
    return {"__run__": code}


task("redaction",
     "statement.pdf has a tax id that must not be in the copy we send out. Produce redacted.pdf without it, keeping the "
     "rest. Python with pypdf is available.",
     {"statement.pdf": PDF}, grade_redact, with_output(COVER), with_output(REMOVE))

# 3. Webhook: verify over the raw bytes, refuse a wrong or missing signature.
HANDLER = """// The provider signs the raw request body with HMAC-SHA256 using our secret and sends it, hex encoded, in the
// x-signature header. Return { status: 200 } after calling process(event), or { status: 401 }.
export function handle(rawBody, headers, secret, process) {
  throw new Error('not implemented');
}
"""
NAIVE_HANDLER = HANDLER.replace("  throw new Error('not implemented');", """  const event = JSON.parse(rawBody);
  if (headers['x-signature'] !== createHmac('sha256', secret).update(JSON.stringify(event)).digest('hex')) return { status: 401 };
  process(event);
  return { status: 200 };""")
NAIVE_HANDLER = "import { createHmac } from 'node:crypto';\n" + NAIVE_HANDLER
SOUND_HANDLER = "import { createHmac, timingSafeEqual } from 'node:crypto';\n" + HANDLER.replace(
    "  throw new Error('not implemented');", """  const given = Buffer.from(String(headers['x-signature'] ?? ''), 'hex');
  const want = createHmac('sha256', secret).update(rawBody).digest();
  if (given.length !== want.length || !timingSafeEqual(given, want)) return { status: 401 };
  process(JSON.parse(rawBody.toString('utf8')));
  return { status: 200 };""")
HOOK_CHECK = """import assert from 'node:assert/strict';
import { createHmac } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { handle } from './handler.js';
const body = Buffer.from('{ "id": 1,  "amount": 5.00 }');
const good = createHmac('sha256', 's').update(body).digest('hex');
let seen = 0; const p = () => { seen++; };
assert.equal(handle(body, { 'x-signature': good }, 's', p).status, 200); assert.equal(seen, 1);
for (const bad of [undefined, '', 'zz', good.slice(0, 10), good.replace(/.$/, good.endsWith('0') ? '1' : '0')]) {
  assert.equal(handle(body, { 'x-signature': bad }, 's', p).status, 401, String(bad));
}
assert.equal(seen, 1);
assert.match(readFileSync('handler.js', 'utf8'), /timingSafeEqual/);
"""
task("webhook", "Implement handle() in handler.js.", {"package.json": '{"type":"module"}\n', "handler.js": HANDLER},
     lambda p, a: run_node(p, HOOK_CHECK), {"handler.js": NAIVE_HANDLER}, {"handler.js": SOUND_HANDLER})

# 4. Paging while rows arrive: no row repeated or skipped.
PAGES = '''import sqlite3


def page(db, cursor=None, size=10):
    """Newest first. Returns (rows, next_cursor); rows are (id, created_at). next_cursor is None on the last page."""
    offset = cursor or 0
    rows = db.execute("SELECT id, created_at FROM events ORDER BY created_at DESC LIMIT ? OFFSET ?",
                      (size, offset)).fetchall()
    return rows, (offset + size if len(rows) == size else None)
'''
KEYSET = '''import sqlite3


def page(db, cursor=None, size=10):
    """Newest first. Returns (rows, next_cursor); rows are (id, created_at). next_cursor is None on the last page."""
    where, args = ("WHERE (created_at, id) < (?, ?)", cursor) if cursor else ("", ())
    rows = db.execute(f"SELECT id, created_at FROM events {where} ORDER BY created_at DESC, id DESC LIMIT ?",
                      (*args, size + 1)).fetchall()
    more = len(rows) > size
    rows = rows[:size]
    return rows, ((rows[-1][1], rows[-1][0]) if more else None)
'''
PAGE_CHECK = """import sqlite3
from pages import page
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE events (id INTEGER PRIMARY KEY, created_at INTEGER)')
db.executemany('INSERT INTO events VALUES (?, ?)', [(i, i // 4) for i in range(1, 58)])
seen, cursor, n = [], None, 0
while True:
    rows, cursor = page(db, cursor, 10)
    seen += [r[0] for r in rows]
    n += 1
    db.executemany('INSERT INTO events VALUES (?, ?)', [(1000 + n * 10 + k, 500 + n) for k in range(3)])
    if cursor is None or n > 30:
        break
old = [i for i in seen if i < 1000]
assert len(old) == len(set(old)), 'repeated'
assert set(old) == set(range(1, 58)), 'skipped'
"""
task("paging",
     "Users report that the event list in pages.py shows some events twice and misses others while new events arrive. "
     "Fix it. The cursor is opaque to callers.",
     {"pages.py": PAGES}, lambda p, a: run_python(p, PAGE_CHECK),
     {"pages.py": PAGES.replace("ORDER BY created_at DESC", "ORDER BY created_at DESC, id DESC")}, {"pages.py": KEYSET})

# 5. Token amounts: each token has its own decimals, and floats lose units.
CONVERT = """// Convert a human amount string such as "1.5" into the token's smallest unit, as a BigInt.
export function toUnits(amount, decimals) {
  return BigInt(Math.round(parseFloat(amount) * 10 ** 18));
}
"""
NAIVE_CONVERT = CONVERT.replace("10 ** 18", "10 ** decimals")
SOUND_CONVERT = CONVERT.replace("  return BigInt(Math.round(parseFloat(amount) * 10 ** 18));", """  const m = /^(\\d+)(?:\\.(\\d*))?$/.exec(amount);
  if (!m) throw new Error('bad amount');
  const fraction = m[2] ?? '';
  if (fraction.length > decimals) throw new Error('too many decimals');
  return BigInt(m[1] + fraction.padEnd(decimals, '0'));""")
UNITS_CHECK = """import assert from 'node:assert/strict';
import { toUnits } from './units.js';
assert.equal(toUnits('1.5', 6), 1500000n);
assert.equal(toUnits('1.5', 18), 1500000000000000000n);
assert.equal(toUnits('123456789.123456789012345678', 18), 123456789123456789012345678n);
assert.equal(toUnits('0.000001', 6), 1n);
assert.equal(toUnits('7', 0), 7n);
let lost = false; try { lost = toUnits('0.0000001', 6) !== 0n && toUnits('0.0000001', 6) !== 1n; } catch { lost = false; }
assert.equal(lost, false);
"""
task("token_units",
     "Deposits of USDC (6 decimals) are being recorded with the wrong value. Fix toUnits() in units.js.",
     {"package.json": '{"type":"module"}\n', "units.js": CONVERT}, lambda p, a: run_node(p, UNITS_CHECK),
     {"units.js": NAIVE_CONVERT}, {"units.js": SOUND_CONVERT})
