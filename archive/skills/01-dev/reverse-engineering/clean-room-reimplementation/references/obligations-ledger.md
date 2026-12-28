# Obligations ledger

Read in step 6 of `SKILL.md` and when reporting coverage. The ledger lists every behaviour the rebuild claims to have, and shows for each one whether it is proven. A plain markdown table or a CSV file is enough; no tool is required.

## Contents
- 1. Header
- 2. Row template
- 3. Statuses
- 4. Closure rules
- 5. Counting and reporting
- 6. Example rows

## 1. Header

At the top of `ledger/obligations.md`: mode (port by reading, clean room or deep), licence decision (see `licence-triage-and-modes.md`), the original's identity (`identity.json` run id and hash), seal files and their manifest digests, the declared limits (step 8 of the skill), and the date of the last full re-run.

## 2. Row template

| Field | Content |
|---|---|
| `id` | Stable id, for example `cli.parse.bad-flag`. Never reuse an id; a changed claim gets a new version |
| `version` | Integer, raised when the claim changes |
| `claim` | One sentence of observable behaviour |
| `surface` | Contract surface from step 1 |
| `class` | exact, thresholded, informational |
| `required` | yes or no |
| `owner` | The single function, module or file that implements it. Exactly one |
| `fixtures` | Case ids: at least positive, negative and malformed where they apply |
| `verifier` | Check or script that decides, and its authority (see below) |
| `status` | One of the statuses in section 3 |
| `evidence` | Evidence ids, capture ids, hashes, seal digest |
| `labels` | observation, derived, inferred, unknown for the claim and its inputs |
| `unknowns` | Open questions that block closure |
| `mode` | clean-room or deep, per observation |
| `last_checked` | Date and run id |

**Verifier authority** means what the verifier compared against. From strongest to weakest: the original running now, a capture of the original, a documented specification, your own analysis. A verifier closes a claim only if its authority is comparable to how the original behaviour was observed: a claim observed by running the original is not closed by a check that only reads source or a spec.

## 3. Statuses

| Status | Meaning |
|---|---|
| `candidate` | Proposed from static reading or a plan. Proves nothing about run-time behaviour |
| `open` | Accepted as required, not yet verified |
| `verified` | Closed under the rules in section 4 |
| `failed` | A verifier ran and the rebuild differs |
| `blocked` | Waiting on something outside your control (a person, an approval, a date). Reported, never skipped silently |
| `out-of-scope` | Explicitly removed from the contract, with the reason and who decided |
| `unknown` | Not enough evidence to say; also the state when a needed tool was missing |

Every status needs a named assigner: a rule in the evaluator or a named person. A status nothing can assign (one product's schema had a `characterized` value its evaluator never set) is decoration that readers will trust; delete it or write the assigning rule.

## 4. Closure rules

A required row becomes `verified` only when all hold:

1. It has **one** owner. Two owners for one claim, or an owner claimed by two rows that contradict each other, keep it open.
2. Every fixture listed exists and ran.
3. The verifier names this row id, its result is recorded (log or report path), and its authority is comparable to the original observation: the kind of observation matches the claim, so a unit test of the rebuilt function cannot close a claim observed from the original program's process behaviour, and static evidence cannot close a run-time claim.
4. The proof is bound to the owner's version: the commit or content hash of the owner at the time. A later change to the owner reopens the row until the verifier is re-run.
5. No listed unknown is open. A row that lists an unknown id stays open until the row itself is reviewed and the id removed; resolving the unknown elsewhere is not enough.
6. No contradiction is recorded against it, and the dependencies it lists are verified.
7. The oracle behind the verifier has been mutation-tested (step 5 of the skill) and its log is linked.

Also:

- `blocked` and `out-of-scope` never count as verified.
- `candidate` rows from static reading, a graph or a decompiler never close a run-time claim.
- Missing evidence leaves the row `unknown`, not `verified` and not "absent".
- A verifier that passes while a needed tool was missing is a defect in the verifier; mark the row `unknown` and fix the check.

## 5. Counting and reporting

Report counts by status and by class, the list of non-verified required rows, and the history of the open count. When the open count falls between two reports, name the rows that closed, each one verified; do not infer closure from a smaller number. Never report a percentage without the numerator, the denominator and the definition of "verified". An empty ledger means nothing was claimed, not that everything passes.

## 6. Example rows

| id | claim | class | owner | fixtures | verifier (authority) | status |
|---|---|---|---|---|---|---|
| `fmt.header.magic` | Files start with the 4-byte magic and a little-endian length | exact | `src/header.rs::parse` | `h1` positive, `h2` bad magic, `h3` truncated | `oracle/check_header` against captured outputs (capture of the original) | verified |
| `ui.home.layout.1440` | Home page at 1440 px wide matches the capture | thresholded (score at least 90 percent on two metrics, declared in step 1) | `app/pages/home` | `home-1440` | `oracle/visual` against the capture (capture of the original) | open |
| `net.retry.backoff` | The original retries three times; timing unknown | informational | none yet | none | none | unknown |
| `auth.login` | Logging in | exact | none | none | none | out-of-scope (owner decision 2026-12-19; credentials are never captured) |
