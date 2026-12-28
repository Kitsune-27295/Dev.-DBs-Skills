# Do the rules inherited from pstack and superpowers improve outcomes?

Harness: `evals/effect/run.py` with `evals/effect/tasks.py`. Run `selftest` first: every check must reject the untouched
project and a naive solution and accept a sound one.

## Design, written before the results

- **Arms.** `none`: no catalog. `compact`: the foundation before the inherited rules (commit `118a55f`). `full`: the
  current catalog. `compact` and `full` get the same project instruction to load `poteto-mode`, the stage skill and
  `verifying-work`. `full` against `compact` isolates the inherited rules.
- **Tasks.** Eight small coding tasks, each with a trap and a hidden check of the outcome. They were written by the
  agent that added the rules, knowing what the rules say, which favors the catalog.
- **Models.** Sonnet and Haiku, 4 repetitions: 32 runs per arm and model, 192 in all.
- **Decision rule.** A difference counts as an improvement (or a harm) only at 15 points or more with a two-sided Fisher
  exact p below 0.05, per model. Anything else is "not shown". With 32 runs per arm, only differences of about 30 points
  can reach that.

## Result (2026-12-28, Claude Code, 192 runs, USD 12)

**The inherited rules showed no improvement.** `full` against `compact`: 0 points on both models.

| Model | `none` | `compact` | `full` | Catalog against none |
|---|---|---|---|---|
| Sonnet | 21/32 (66%) | 28/32 (88%) | 28/32 (88%) | +22 points, p = 0.075: not shown |
| Haiku | 26/32 (81%) | 26/32 (81%) | 26/32 (81%) | 0 points |

Cost per run with the catalog is about twice the cost without it (Sonnet USD 0.15 against 0.07).

Per-run record: `evals/effect/results-2026-12-28.tsv`.

### Where the Sonnet difference comes from

Looked at after the results, so it explains and does not prove. Two checks involve judgment:

- `siblings`: without the catalog Sonnet fixed only the invoice file in 4 of 4 runs and said the other two had the same
  fault; with it, it fixed all three in 8 of 8. Counting "reported, not fixed" as a pass removes most of the gap.
- `quota`: the check also demands refusal of a malformed quota, which the given service never returns.

With both relaxed: Sonnet `none` 84%, `compact` 91%, `full` 97% (`full` against `none` p = 0.20); Haiku 100%, 94%, 97%.

### Discarded runs

Two earlier full runs were thrown away, and the reasons are now guards in the harness:

1. Four checks rejected correct solutions (they required an interface or a behavior the request did not ask for, and
   punished an added test). Each rejected solution is now in `also_sound`, which `selftest` must accept.
2. Edits were denied: on Windows the temporary folder was given by its short name, so writes to the long name counted as
   outside the project. The path is resolved now, and a run with a denied write is an error, not a failure.

The checks were changed after seeing the first results. Each change follows from a rejected correct solution, not from
which arm it helped, but that is the author's judgment.

## What this does not show

- Eight short, single-session tasks reach few of the rules. Planning, review, delegation, delivery and long runs were
  not exercised, and nothing here says those rules are useless there.
- 32 runs per arm can only detect differences of about 30 points.
- Both arms with a catalog were told to load it. A plain request without that instruction loads no skill.

