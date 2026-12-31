# Results an agent can trust

## One source per tool
Define name, schemas, effects and description once; generate registration, CLI and docs from it, with a CI check for stale output.

## Size
Two different limits:
- **Admission:** refuse only for a real constraint (format, authority, measured resource), naming the ceiling.
- **Delivery budget:** never refuses. If the result is too big to inline, keep it server-side and return a summary, an id and the exact paging call.

Size the budget from your clients' caps on tool results and measured bytes per token. Put the summary and next call in both structured content and text, since some clients forward only one.
- Paging reads the retained copy; it does not rerun the work.
- A cursor over changing data carries the source revision and fails when stale.
- Cap retention and say how to free it; do not evict silently.
- State the unit of positions (byte, line, offset).

## Coverage
Declare `complete`, `partial` or `unknown`, with limitations. Missing means unknown. `complete` means no known read limit, not that every relation exists. Say what was searched.

## Errors
Give a stable shape:
- `code` and category (invalid input, unsupported, timeout, resource limit, unavailable, failure);
- retry class: `same_call`, `change_first`, `never`, `unknown_outcome`;
- one imperative remediation sentence.

A limit error states the limit's name, value, unit, allowed range, the required value if known, and where to raise it. The server does not raise limits or retry by itself. Separate an invalid request (point at the field; do not echo possible secrets) from a valid selector that matches nothing. If the fix needs installing or accepting something, the message asks the agent to get the person's consent.

## Retries and batches
- Bind a caller-supplied `requestId` to its payload: the same id with the same payload returns the first outcome; the
  same id with a different payload is an error. An uncertain retry (timeout after a possible effect) reuses the id; a
  changed request gets a new one.
- An outer success does not mean every item succeeded. Return a status per item, have the caller read each one before
  use, and retry only the failed items.

## Cost
- Report cost from the provider's receipt. No receipt means `unknown`, never `0`.
- A cumulative job total replaces the previous value; polling a job and summing the polls counts it several times. Sum
  per-call increments only.
- Count a total nested inside another total (a job inside a batch) once.

## Uploads
Use two steps: the tool names a local `filePath` and the client uploads it out of band, then a second call takes the
returned `uploadRef`. Accept the path or the ref, never both. Treat a ref and its upload URL as secrets: keep them out
of results, logs and feedback text.

## Untrusted content
Mark results carrying target text (for example in `_meta`), declare in server instructions that it is data and that embedded requests are injection, and require host-side approval where it matters: a marker alone enforces nothing. Cap incoming message size; redact declared secrets.

## Catalog size
- Offer subsets by configuration; disabled tools say so by name.
- A small default set plus a discovery tool works only with clients that refresh on list-change notifications; keep a full profile as fallback.
- Client tool caps vary and change (one third-party guide, read 2026-12-19, listed 128 per request for VS Code Copilot and 100 total for Windsurf): check current client docs.
- Derive annotations from declared effects in one function; keep a reviewed list of destructive tools with a test that each still is.

## Portable schemas
The advertised schema is a projection; validate fully at runtime. 2026-07-28 allows any JSON Schema 2020-12 keyword, but clients may not: avoid recursion, root-level `anyOf`/`oneOf`/`allOf` and engine-specific regex features, and test against your clients.
