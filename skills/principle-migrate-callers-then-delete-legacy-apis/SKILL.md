---
name: principle-migrate-callers-then-delete-legacy-apis
description: "Use when replacing an API, format or rule that still has callers. Covers the one-wave cutover, expand-migrate-contract for live data, and deleting the old path. Not for new projects."
---

# Migrate Callers, Then Delete Legacy APIs

One idea: a replacement is finished when every caller uses the new form and the old one is gone.

> **Kind:** procedure, model-invoked. **Role:** migrator; it proves that nothing uses the old path before removing it.

A compatibility layer kept "for now" becomes a second way to do the same thing: new code copies the old one, and both must be fixed forever. Aim at the target design rather than at a smooth sequence of half-old states.

## 1. Define the end state and choose the cutover

Write the old contract, the new contract, and what counts as done. Then answer three questions from evidence, not memory: is there stored data in the old shape, can old and new instances or jobs run at the same time, and do consumers outside this change (other teams, published packages, integrations, saved client builds) depend on it?

- All three no, and the change can absorb a coordinated break: **one wave** (step 3).
- Any yes, or unknown after checking: **expand, migrate, contract** (step 4).

The one-wave rule serves a replacement made to simplify or refactor.

Done when: the three answers, their evidence and the chosen path are written.

## 2. Inventory every caller

Search three ways, because a text search for the symbol misses the other two:

- static: imports, calls, types, inheritance, tests, documentation;
- string or configuration: route names, event names, column names, keys, reflection, environment and config files, scripts, scheduled jobs;
- runtime: logs, metrics, access or query statistics, queued messages, stored records.

Include other repositories that consume the contract. A way you could not check is an unknown to report, not a zero.

Done when: each caller is listed with its owner, and each of the three searches has its command or source and result.

## 3. One-wave cutover

In the same change set: add the new form, move every caller, update tests to assert the new contract, delete tests that only protected the old internals, and delete the old code, its adapters and flags. Keep behavior tests that still describe what users expect.

Intermediate steps may be broken when that is planned: say which checks may fail and between which steps, keep the fast checks of the area being edited green, keep the work reversible, and do not ship or merge a broken intermediate state. If the project requires every commit to pass, its rule wins.

Done when: no caller of the old form remains and the old code is deleted in the same change set.

## 4. Expand, migrate, contract

Each phase is deployable on its own and has a way back.

1. **Expand:** add the new form beside the old; nothing breaks for current users. Where data changes shape, write both or translate at one point.
2. **Migrate:** move readers and writers, then backfill old data with a job that is safe to rerun and can resume after stopping. Compare counts or content between old and new.
3. **Contract:** after usage of the old form is measured at zero over a window long enough to include rare jobs and the oldest supported client, remove it.

Name the owner, the removal condition and the date for the temporary layer when you create it, so it does not stay. For external consumers, announce the removal and give them the window. Deploying, running a backfill against live data, dropping columns or deleting data needs the user's authorization; prepare the change and state its consequence and the way back.

For a database in use, read [references/live-database-changes.md](references/live-database-changes.md) when the change touches schema, indexes or stored data: every migration ships with its way back, or says it cannot be undone and why.

Done when: each phase has its check and rollback written, and contract has a measurable removal condition.

## 5. Verify zero references, then delete

Rerun all three searches from step 2 after the migration. Delete only when static, string or configuration, and runtime references are all zero. Remove what the change orphaned: helpers, flags, config, documentation and dependencies. Report unrelated dead code instead of deleting it. When an approach is removed on purpose and could be rebuilt by mistake, record the path, the reason, the replacement and what would justify revisiting it, where an agent reads on entry. Never delete live data as part of code cleanup.

Done when: the repeated searches show no live references, or the remaining ones are listed and the old path stays.

## 6. Verify the end state

Run the full static checks, tests and a runtime exercise of the migrated paths on the real artifact. Intermediate breakage that was allowed must now be gone.

Done when: the full verification passes and its output is recorded, with anything unchecked named.

## Gotchas

- A wrapper that forwards the old call to the new one is still a legacy path; delete it in the same wave.
- Dynamic lookups and names built from strings do not appear in a symbol search.
- "No errors in the last hour" does not show that a monthly job has stopped using the old field.
- A rollback that needs data only the old column held is lost at contract time: check before dropping.
- Temporary support written for an intermediate state usually outlives the plan; prefer declaring the breakage inside a one-wave change.

## Quick Decision Checklist

- [ ] Stored data, coexisting instances and outside consumers checked
- [ ] Callers inventoried by static, string or config, and runtime search
- [ ] One wave when safe; expand, migrate, contract otherwise
- [ ] Temporary layer has an owner and a removal condition
- [ ] Zero live references shown before deletion
- [ ] Destructive or live-data actions authorized
- [ ] Full verification run on the end state

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
