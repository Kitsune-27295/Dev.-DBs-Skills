# Pitfall Index: Caps, Limits, Parsers and Readers

Read when a tool truncates, compares two inventories, or parses hostile input. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Hub: [pitfall-index.md](pitfall-index.md). The unifying rule: **a cap must be visible in the result, and what a cap hides must not be read as absence.**

## Caps and honesty

| Class and symptom | Cause | Fix |
|---|---|---|
| Counts shown, rows silently cut | Row cap with no flag | A flag beside the counts, partial coverage, a limitation text |
| Counts of a capped window read as totals | Matched and unmatched counted over the examined part only | Report examined, total and listed separately |
| A report lists only the first N limitations | Display cap with no marker | Name how many were omitted in every format; test N plus one |
| A comparison reads as complete | Each side's own limits dropped | Carry both sides' limits, labelled left and right |
| A reference or occurrence list cut with no count | Per-item display cap | Return the true count and a per-row cut flag |
| A cap applied on one parse path only | Fallback path for hostile input pushes without a limit | Apply the same cap on every push on every path; test the fallback |
| A real dependency lost behind a cap | First N candidates kept before filtering | Recognise first, then count only recognised items |
| Inventory cut after expansion; identities shortened | Limit counted names, not expanded bytes | Count entries and expanded bytes before allocating; never shorten an identity; report a prefix |
| Omitted paths treated as confirmed missing | A diff read the retained names | Carry truncation into the diff; mark the rest uncertain |
| A source map section never read looked like missing sources | Unread external or nested sections | Count unread sections and say so |
| Graph or fact cap silent; map claims complete | Edges or facts dropped with no counter | Count each dropped item, name the cap, make coverage partial |
| A limit on what is kept does not limit the work | Walk read whole directories, kept everything else | Count what is examined; stop at the first thing over the limit; assert read counts with a counting iterator; docs admit the cut order is not stable |
| A listing is "incomplete" with no reason | Two fields for what was missed; callers read one | Make every caller read all fields; test with a real unreadable folder |
| Skipped entries returned as the whole folder | Read errors swallowed | Report counts, reasons and an incomplete flag |
| An ignore file blocks or exhausts memory | Read whole, errors swallowed | Capped, regular-file-only reader; name skipped files |
| Budget bypassed by growth after inventory | Size compared once, then read whole | Read capped by the remaining budget and bytes actually read |
| An expansion exceeds its input limit (placeholders repeated) | Limit on the template, not its result | Count what expansion adds across the document and refuse before copying |
| A deadline drops a whole result for slow machines | Work grows with the machine's size (PATH length, antivirus cost) | Find what the work grows with and cut it; tell the person a part was left out; test with a long PATH |
| The same bytes verified many times | Per-probe work repeated across overlapping candidates | Count work across the whole scan; poll cancel inside long sums; skipped is not a mismatch |
| A loop stops only at its step cap | Failed commands return an "ok" result | Cap on what it is stuck on (build commands failing in a row), not only total steps |
| A retry buys more rounds | Budget counted per run | Save the count with the project; reset only for a new request |
| A default's cap overrides the person's value | Default limit applied before the set value | Apply a default's limit only where none was set |
| A budget on capture runs before deduplication | Redaction expanded repeats | Budget only distinct retained bodies; keep unavailable cached responses |
| Distinct source names collapse to one safe path | Sanitising lost identity; file blocks later child | Keep ordinary paths, put collisions in a separate indexed folder, keep full identities in the manifest |
| A partial archive listing counted as a complete install | Parser stopped on a limit but caller wrote what it had | Typed stop in the result; extraction refuses before writing any member |
| A line cap cut a big JSON message | Reader capped partial lines at 1 MiB | Cap at the client's accepted size; test a multi-megabyte line |

## Parsers and readers

| Class and symptom | Cause | Fix |
|---|---|---|
| A fix lands in one of two copies | Two readers of the same rule | One implementation, called from both; test through the public entry |
| A structure's declared size enforced in one reader only (firmware carver overran) | Fixed offsets read past a short declared header | Bound every fixed-offset read by the declared size; test short headers |
| Conversion changes an identity (NaN fingerprint) | Widening altered sign or payload bits | Keep original bits for identities; convert for display only |
| Odd encoding hides readable data (non-minimal length, unknown flag bits) | Strict rejection | Keep the readable element, mark the anomaly, carry the warning |
| A literal reader reports a default when something may override it | Spreads, computed keys or later writes skipped | Anything that may add or replace values makes the result unknown; test on real minified input |
| Hostile source overflows the parser stack | Nesting estimate missed else-chains, prefix runs, regex versus division | Fail closed to a lexer fallback with a nesting reason; test deep shapes |
| A conditional call erased earlier values | Treated as always executed | Keep the condition; merge written values with the skipped path |
| Two occurrences got the same label | A display label was also a key | Reserve literal labels; separate disambiguator; include unchanged items |
