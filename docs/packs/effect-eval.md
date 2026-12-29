# Pack effect eval

Question: do the domain packs change outcomes? Harness: `evals/effect/run.py --suite packs`; five tasks with a
hidden behavior check each, in `evals/effect/tasks_packs.py`. `selftest` rejects the untouched and the naive solution
of every task and accepts the sound one.

## 2026-12-29, 80 runs, 4 per cell

Arms: no catalog, against the skills of the `documents`, `backend` and `web3` packs with an instruction to load the
one that fits.

| Model | No catalog | With packs | Fisher p |
|---|---|---|---|
| haiku | 19 of 20 | 20 of 20 | 1.00 |
| sonnet | 20 of 20 | 16 of 20 | 0.11 |

**No gain was shown.** Without the catalog the runs passed 39 of 40, so these tasks leave no room to show one. Each
run with packs loaded a skill. Cost per run rose (sonnet: 0.075 to 0.115 USD).

The four sonnet failures with packs:

- **Webhook, 3 of 4 failed.** The handler became `async`, so a caller reading `handle(...).status` got a promise. The
  `services` skill warns against work that is not awaited, and no run without it did this. Fixed with one gotcha
  about keeping the signature; the same cell then passed 8 of 8. That second number is measured on the task that
  exposed the fault, so it shows the fault is gone and nothing more.
- **CSV export, 1 of 4 failed.** The solution chose `;` as the delimiter for the reader's locale; the check reads
  commas. The prompt names no locale, so this is left as it is.

## Limits

Small cells, two models, five tasks written by the same author as the skills. A result of no difference here does not
show that the packs have none on harder tasks.
