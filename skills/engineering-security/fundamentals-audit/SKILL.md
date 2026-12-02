---
name: fundamentals-audit
description: "Read-only audit of an application, especially an AI-built one, against five engineering fundamentals at once (integration tests, client trust, race conditions, idempotency, separation of responsibilities), ending in an AUDIT.md that ranks the top five risks and names which fix skill to run first. Also the single home of the fix run order and the pre-run safety rules (branch, plan first, human-reviewed migrations, one process at a time). Not for the fixes themselves (`integration-tests`, `write-integrity-fix`, `layered-refactor`), a deep security review (`security-audit`) or a database audit (`database-audit`). Use when someone asks what is wrong with an AI-built app before changing it, which fix to run first, what rules to follow before running fix prompts, or whether a project's shipping basics are in place (CI runs tests, secrets out of the repo, dependency scanning, reversible migrations, 404 page, error tracking) or its agent context files are stale."
---

# Fundamentals audit and run order

Read-only: change no project file, run no migration, install nothing. Read code, run read-only commands, write one report. Fixes are the skills named below, run one at a time. This file is the single home of the run order and the pre-run rules; they cite it.

## Pre-run safety rules (apply before any fix skill)

- Work on a **separate branch**; nothing goes straight to the main branch.
- Every skill shows its **plan first**; read it before accepting. Do not run a prompt or skill whose effect you do not understand.
- **Every new migration is reviewed by a human before it runs.** A production database is never touched without the owner looking.
- **One process at a time** on a codebase: no two branches, tabs or agents working the same area.
- Never delete, skip or loosen a test to get green (`integration-tests`).
- No magic prompt exists: read the report, fix one thing at a time, approve each.

## Run order of the fixes

1. `integration-tests`: lock current behavior first, so nothing that follows breaks silently.
2. `never-trust-the-client`: the open door (leaked keys, rules in the browser, loose policies); `security-audit` finds more of it.
3. `write-integrity-fix`: money and scarce resources.
4. `layered-refactor`: last, with tests already protecting the behavior.

The database has its own audit and run order (exposure, backups, usage cost, transactions, schema, migrations, performance): `database-audit`. Run it beside this one when the application owns a database.

## The audit (steps in order; note findings before moving on)

1. **Integration tests.** Is a test tool configured? Is the test database separate from production? What is the command to run everything? Run it only if it cannot touch production, then give passes and failures. List the critical flows (signup, login, checkout, subscription, webhooks): which have a route-level test, which only a unit test with mocks, which nothing.
2. **Client trust.** Price, discount, permission, admin-role or plan-limit rules that live only in the front end. Keys and tokens in client code or client-exposed variables, classed public by design or secret (prefix rules: `never-trust-the-client`). For a database exposed by API, apply `database-audit` (tables, policies, grants, open port). Depth: `security-audit`.
3. **Race conditions.** Every read-decide-write over a limited resource (stock, coupon, balance, credit, seat, invite): what happens if two identical requests arrive together, and whether a unique constraint, atomic operation or row lock protects it. Flag protections that rely on an in-memory lock, an expiring cache lock or a cached read, and say whether the database alone would do.
4. **Idempotency.** Inbound webhooks: signature verified on the raw body? A processed-events record with a unique id? What if the same event arrives twice? Calls to the payment gateway: do they send an idempotency key?
5. **Separation of responsibilities.** The longest files; in each, whether screen, business rules and data or service access are mixed. Name candidate number 1 to refactor.

## Deliverable

`AUDIT.md` at the project root: one table per step (finding, risk high/medium/low, file and line, suggested fix) and, at the top, the **five highest risks** in order. Anything not verifiable says "not verified" and why, never a guess. End with which of the five fix skills to run first and why.

## Optional lenses (add to the same AUDIT.md)

- **What breaks in production.** Re-read the findings asking what fails under real load, bad deploys, a dead dependency or a leaked secret. Use local evidence only (code, config, tests, local logs); send nothing to an external service. A green CI is not production safety: say which risks the pipeline never exercises. State in the report that this is an engineering review, not a formal certification.
- **Inherited codebase.** When the app has no record of why it is built this way, first reconstruct the past decisions from history, docs and code shape, marking each as evidence or guess. Then keep a gap log on four axes: reasoning, code practice, missing features, technology choice. Fix forward one item at a time with the run order above, and finish with a re-audit that shows which gaps closed.

## Quick Decision Checklist

- [ ] Am I keeping this audit read-only: no project file changed, no migration run, nothing installed?
- [ ] Am I on a separate branch, with each fix skill's plan read before accepting it?
- [ ] Is every new migration reviewed by a human before it runs?
- [ ] Is only one process working on the codebase at a time?
- [ ] Am I avoiding deleting, skipping or loosening any test to get green?
- [ ] Am I following the run order: tests, client trust, races and idempotency, then refactor?
- [ ] Does AUDIT.md list the five highest risks and mark unverifiable items as not verified?

## Deep references

- [Sources](references/sources.md) — fetch statuses, reading limits and claims not adopted
- [How the five audits compose](references/how-the-five-audits-compose.md) — the reasoning behind the run order and how each audit step maps to a fix skill
- [Common failure scenarios](references/common-failure-scenarios.md) — concrete signals to look for while auditing
- [Project foundations checklist and context-artifact doctor](references/project-foundations-checklist.md) — read when asked whether a project is ready to ship or what basics it lacks (14 file-provable items with exact done definitions and proof, plus the network-only items), and when agent context files may be stale (the three drift kinds and the doctor procedure). Single owner of that checklist.
- [Trigger evals](references/trigger-evals.md) — three should-trigger and three near-miss prompts for the description
