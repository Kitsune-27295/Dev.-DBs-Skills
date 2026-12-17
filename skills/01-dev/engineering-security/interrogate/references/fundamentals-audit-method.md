# Fundamentals audit: pre-run rules, run order, five audit steps

Read-only: change no project file, run no migration, install nothing. Read code, run read-only commands, write one report. Fixes are one at a time. Provenance: [fundamentals-sources.md](fundamentals-sources.md); trigger prompts: [fundamentals-trigger-evals.md](fundamentals-trigger-evals.md). The database has its own audit and run order: `database-audit` (run it beside this one when the application owns a database).

## Pre-run safety rules (apply before any fix)

- Work on a **separate branch**; nothing goes straight to the main branch.
- Show the **plan first**; read it before accepting. Do not run a prompt or skill whose effect you do not understand.
- **Every new migration is reviewed by a human before it runs.** A production database is never touched without the owner looking.
- **One process at a time** on a codebase: no two branches, tabs or agents working the same area.
- Never delete, skip or loosen a test to get green (`tdd`).
- No magic prompt exists: read the report, fix one thing at a time, approve each.

## Run order of the fixes

1. **Integration tests** (`tdd`): lock current behavior first, so nothing that follows breaks silently.
2. **Client trust** ([security-attack-classes.md](security-attack-classes.md)): the open door (leaked keys, rules in the browser, loose policies).
3. **Write integrity** (`principle-make-operations-idempotent`): money and scarce resources.
4. **Layered refactor** (`architect`): last, with tests already protecting the behavior.

Why this order: the tests written in step 1 supply the setup that the concurrency tests of step 3 and the characterization tests of step 4 reuse, and the unique constraint behind a processed-events table is the same mechanism as the race guard. Skipping step 1 makes each later step reinvent test setup. Reorder only when the report shows a high-risk finding that justifies it, and say why.

## The audit (steps in order; note findings before moving on)

1. **Integration tests.** Is a test tool configured? Is the test database separate from production? What is the command to run everything? Run it only if it cannot touch production, then give passes and failures. List the critical flows (signup, login, checkout, subscription, webhooks): which have a route-level test, which only a unit test with mocks, which nothing.
2. **Client trust.** Price, discount, permission, admin-role or plan-limit rules that live only in the front end. Keys and tokens in client code or client-exposed variables, classed public by design or secret. For a database exposed by API, apply `database-audit` (tables, policies, grants, open port). Depth: [security-audit-method.md](security-audit-method.md).
3. **Race conditions.** Every read-decide-write over a limited resource (stock, coupon, balance, credit, seat, invite): what happens if two identical requests arrive together, and whether a unique constraint, atomic operation or row lock protects it. Flag protections that rely on an in-memory lock, an expiring cache lock or a cached read, and say whether the database alone would do: a lease-based lock can expire while its holder is paused and still write, and the safe fixes are fencing tokens or a database constraint.
4. **Idempotency.** Inbound webhooks: signature verified on the raw body? A processed-events record with a unique id? What if the same event arrives twice? Calls to the payment gateway: do they send an idempotency key? The checks themselves are owned by `principle-make-operations-idempotent`.
5. **Separation of responsibilities.** The longest files; in each, whether screen, business rules and data or service access are mixed. Name candidate number 1 to refactor.

Failure shapes to pattern-match while auditing: [common-failure-scenarios.md](common-failure-scenarios.md).

## Deliverable

`AUDIT.md` at the project root: one table per step (finding, risk high/medium/low, file and line, suggested fix) and, at the top, the **five highest risks**, ranked by exploitability and money impact. Anything not verifiable says "not verified" and why, never a guess. End with which fix to run first and why. Offer the audit before any fix; do not start a fix in the same run.

## Optional lenses (add to the same AUDIT.md)

- **What breaks in production.** Re-read the findings asking what fails under real load, bad deploys, a dead dependency or a leaked secret. Use local evidence only (code, config, tests, local logs); send nothing to an external service. A green CI is not production safety: say which risks the pipeline never exercises. State that this is an engineering review, not a formal certification.
- **Inherited codebase.** When the app has no record of why it is built this way, first reconstruct the past decisions from history, docs and code shape, marking each as evidence or guess. Then keep a gap log on four axes: reasoning, code practice, missing features, technology choice. Fix forward one item at a time with the run order above, and finish with a re-audit that shows which gaps closed.
- **Shipping basics and stale agent files.** Whether a project is ready to ship, or its agent context files may be stale: [project-foundations-checklist.md](project-foundations-checklist.md).
