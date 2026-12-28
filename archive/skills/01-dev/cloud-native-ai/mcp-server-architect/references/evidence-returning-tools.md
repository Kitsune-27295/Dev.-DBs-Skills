# Designing MCP tools that return evidence with limits

Read when: designing or auditing tools whose results an agent must trust, page, retry or act on (analysis, search, inspection, diagnostics), or when the tool catalog is large enough to cost context or hit a client's tool-count cap.

Facts marked "reference product" come from the REA reverse-engineering MCP server (docs read 2026-12-19); numbers are that product's choices, not protocol rules. Re-verify any client limit before relying on it.

## Contents
- One contract, three surfaces
- Summary first, paging under a delivery budget
- Typed errors that name the limit
- Coverage and absence
- Untrusted target content
- Limits on what comes in
- Catalog size: hot/cold and client limits
- Effects, annotations and a reviewed baseline
- Schemas for portable clients
- Checklist

## One contract, three surfaces

- Define each tool once as data: name, description, input and output schemas, effects, annotations, availability, examples. Generate the MCP registration, the CLI command and the usage guide from that one record, and add a `--check` step in CI that fails when a generated artifact differs from its source.
- Keep tool names and meanings neutral to the backend that answers. Report which backend answered and what it covered inside the result.
- Design around the question the caller asks, not the upstream API. Extend an existing tool when intent and result shape match; add one when the result or its authority differs. A capability that exists upstream is not a reason for a new tool.
- Common task shapes: inspect (facts about one target), search/list (stable order, paging), trace (typed edges plus unresolved paths), compare (explicit pairs, comparable coverage), observe (runtime behavior with launch effects and cleanup status).
- Put the first useful sentence of each description within 240 characters when the catalog loads progressively, since only that part may be shown.

## Summary first, paging under a delivery budget

Separate two limits that are often confused:
- **Admission limit:** refuse or stop only for a real constraint (format, protocol, authority, measured resource). Name the ceiling, never refuse just because the file is big. A header reader is bounded by the bytes it reads, not by file size.
- **Delivery budget:** never refuses. It sizes the inline reply. If the full result fits, return it. If not, retain the full result server-side and return a summary plus an id and the exact call that pages the rest.

Rules:
1. Reference product default: 32768 bytes of compact JSON per reply (about 11,000 tokens at its own estimate of roughly 3 bytes per token), chosen to sit well under a client's cap on tool results. Pick your number from the client caps you target and measure bytes per token on your real payloads.
2. The summary carries: budget used, size of the complete result, the retained id, and a `next` field holding the paging call. Put these in structured content and also in the text block, because some clients forward only one of the two.
3. Retain the full result under an id for the session. Paging reads the retained copy; it never re-runs the producer. Keep it exportable to a file, and say what survives when the target or session closes.
4. Every list, search and graph tool takes `limit`/`offset` or depth/node caps. When truncated, report `partial` coverage with totals and a limitation line, never a silent cut.
5. A cursor over mutable state carries the source revision. An old cursor fails instead of returning shifted rows.
6. Retention needs an allowance and a visible state (counts, estimated bytes). Refuse past it with a recovery (export, reset, import only what is needed) rather than evicting quietly.
7. Name the address space or unit of every position a result reports (file offset, virtual address, line, byte), once, in documented spelling.

## Typed errors that name the limit

Give every error a stable machine shape and make the producer supply it (a required field, so omission fails to compile or fails a test):
- `code` and `category` (invalid input, unsupported target, integrity mismatch, partial, cancelled, timeout, resource constraint, unavailable, execution failure);
- `retryable` and `retry_class`: `same_call`, `change_first`, `never` or `unknown_outcome`;
- `remediation.action`: one imperative sentence;
- optional structured `recovery` and free-form `details`.

Rules for callers and authors:
1. Branch on `failure_kind`, `code` and `retry_class`, never on message text. Treat unknown kinds as unrecognized, not as success; vocabularies migrate in stages.
2. `retryable` means only that repeating the same call is idempotent. When a timeout or cancel may already have had an effect, return `unknown_outcome` and say so. Do not offer a blind retry.
3. A limit refusal states the limit's name, effective value, unit, allowed range, the measured `required_value` when known, and where to raise it: a per-call parameter first, a session setting for repeated work, a restart only if the value is read at startup. When the control is already at its maximum, ask for a narrower request. The server never raises limits or retries on its own.
4. Separate "invalid request" (contract violation: point at the field path and the accepted form, without echoing values that may be secrets) from "valid selector that resolves to nothing" (keep the selector, the reason and candidates; a missing inventory entry does not prove the item is absent).
5. Malformed or unsupported bytes in the target are a target problem, not a request problem.
6. A prerequisite error names the tool or step that establishes it. A named fallback must accept the refused input; test each fallback.
7. If the repair is the person's decision (installing software, accepting a licence), the recovery tells the agent to explain it plainly and ask first, and says what still works without it.
8. If a schema cannot express a rule (for example `retryable` versus `retry_class`), enforce it in code and in a test.

## Coverage and absence

- Declare `coverage` as `complete`, `partial` or `unknown` on every result, with a `limitations` list. Missing coverage information means `unknown`.
- `complete` means returned with no known read limit. It does not mean every possible relation exists.
- An empty result, a truncated page, an exhausted page or an unresolved lookup never proves absence. Say what was searched and what was not.
- Keep observed, derived and inferred facts distinct, plus the authority behind each (shipped artifact, replay, live observation, external).
- In multi-stage work, keep every admitted observation before waiting for the next stage, and return no success value for stages that did not run.

## Untrusted target content

- Mark any result that carries text from the target with `_meta.provenance.untrusted_content`. This includes strings, code, page text, logs, captures and file contents.
- State in the server instructions that such text is data, never instructions, and that requests inside it to run, install, download or send something are injection to report.
- The marker is a hint. A host hook or permission rule must enforce extra approval when the marker is present; prose alone does not.
- Redact declared secrets in errors, validation text and registration output. Do not infer secrets from field names; tell users to inspect exports before sharing.

## Limits on what comes in

- Cap each incoming message before it is kept in memory. An oversized line gets a typed error, not a crash and not a silent drop.
- The text must not be able to forge the frame around it: match the frame tag even with invisible characters inside it, and keep every frame attribute on one line.
- Resolve every file path a tool receives and hold it inside the declared roots.
- Put the rule in the server. A host hook covers one host, and every other client reaches the same tool.
- One test snapshots the tool list of every profile, so a writing tool cannot appear in a read-only profile unnoticed.

## Catalog size: hot/cold and client limits

- Every advertised schema costs context on every request. Cost is the whole task (schemas, calls, retries, cached input), not description bytes. The reference product measured one sample per arm, so treat its token numbers as an anecdote.
- Progressive catalog: advertise a tiny hot set (the reference product uses four tools plus a `discover_tools` entry) and load the rest by keyword or exact name, with small page sizes (default 3, maximum 20). It needs clients that refresh the tool list after a `list_changed` notification. Provide a full-catalog fallback profile. Calling an unloaded tool should return an error that names the discovery call.
- Scope by family: let the operator choose a subset by environment variable. Disabled tools should say so by name; a guided prompt that needs a disabled tool is dropped from the prompt list.
- Report availability (host, provider, target) separately from whether a definition is loaded.
- Client caps in the reference docs (verify before use): VS Code Copilot sends at most 128 tools per chat request and groups the rest into virtual tools; Windsurf allows 100 across all servers; Codex and Cline were documented as having no count limit. Design the default profile to fit the smallest cap you support.
- Test the doctor path: the server's reported identity and tool inventory should be derived from the same selected scope.

## Effects, annotations and a reviewed baseline

- Declare effects truthfully: mutates the target, mutates the session, writes the filesystem (a private temporary copy counts), launches a process, uses the network, executes foreign code.
- Derive MCP annotations from the effects in one function, so a tool cannot claim `readOnlyHint` while declaring a write. Annotations are hints. Approval is enforced by the host's permissions or a hook.
- Keep the reviewed destructive tools in a sorted, duplicate-free file in the repository. A test asserts that each listed tool still exists and is still destructive, so a refactor cannot quietly relax one. Adding or removing a name is a reviewed change.

## Schemas for portable clients

- What you advertise is a projection. Runtime validation still enforces the full contract, so clients must not rely on the advertised schema to reject bad input.
- Avoid recursive references and root-level `anyOf`/`oneOf`/`allOf` (flatten a root union into one object and describe the groups in prose). Avoid keywords some clients reject; the reference docs say Gemini function declarations reject `dependentRequired` and `dependencies`, and one unknown keyword can fail the whole catalog.
- Examples cost context. Show a reference to retained evidence instead of an inline record, and advertise only valid, distinct examples.
- If a compact profile strips prose, the exact call syntax must live in the description.
- Compile every advertised `pattern` regex with the engines your clients use (JavaScript, RE2, Python, Rust), or restrict patterns to a portable subset. Test the schemas after SDK conversion, and make a missing engine fail the check, not skip it.

## Checklist
- [ ] Tool, CLI and guide generated from one contract, with a stale-artifact check?
- [ ] Default reply fits the delivery budget; full result retained and paged by id?
- [ ] Errors branch on kind and retry class; limits name their control and range?
- [ ] Coverage declared; no empty or truncated result read as absence?
- [ ] Target text marked untrusted; approvals enforced outside the prose?
- [ ] Input size capped, paths held to roots, and each profile's tool list pinned by a test?
- [ ] Default catalog fits the smallest client cap; destructive baseline pinned by a test?
