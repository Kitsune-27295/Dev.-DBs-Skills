---
name: correct
description: "Apply the SpaceXSI Inverse Trust Pyramid and pstack /correct ratchet: turn repeated agent mistakes into architecture, directory-structure context boundaries, banned-footgun lint rules (Dune pattern), types, pre-commit hooks, and tests, keeping docs last. Proves each check fails on a seeded past defect before automating a software factory. Not for prose deletion alone (`no-prose`). Use when agents repeat mistakes, setting up deterministic pre-commit/CI guardrails, or hardening foundations before automation."
---

# Correct

The operator keeps correcting agents in this repo for the same mistakes. Change the repo so the next agent can't make them.

Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.

## Find the mistake classes

First, read recent commits, reverts, review comments, agent instruction files, and comments that explain workarounds. Group the mistakes into classes. A class counts once it has happened twice.

## Fix each class at the highest level that works

1. **Eliminate it with architecture (SpaceXSI Trust Pyramid & Dune).** Give each piece of state one owner and each task one supported way. Separate incompatible contexts via directory structure (`main/` vs `renderer/`, `L0 -> L1 -> L2 -> L3`) enforced by dependency-graph rules. Ban nuanced footguns (raw `useEffect`, implicit `os.environ`, ad-hoc timers) in product code via lints. Replace hand-synced lists with one SSOT and delete old/deprecated patterns an agent would copy (garden hygiene).
2. **Enforce it with types & pre-commit/git guardrails.** Make bad states unrepresentable in types. Add a lint, pre-commit hook, or CI check whose error message names the file, type, or root-cause fix to use instead, plus destructive git guardrails (`--force`/`--no-verify` blocks). If the pattern is already common, fail only on new additions.
3. **Test the behavior & verify foundations before automation.** Fix or delete any test that still passes when behavior breaks. Never automate an outer software-factory loop over slop; harden deterministic gates and verification first.
4. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

## Fix and prove

Then fix the most frequent classes now, one commit each. Prove each new check fails on a real past mistake. Run the same command locally and in CI. Exceptions go on the offending line with a reason, an expiry date, and a human's approval.

## Keep the rule table

Last, keep a table in the agent instruction file that pairs each rule with what enforces it. When the operator corrects you, fix the mistake and add the rule. If the rule was already there and nothing enforces it, that's a repeat, so fix it at the highest level in the same change. Drop a rule once its mistake can't happen.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work. For CI test isolation, atomic port/temp-dir allocation, and regression ledgers, read [references/ci-reliability-and-isolation.md](references/ci-reliability-and-isolation.md).
