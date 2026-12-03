# Ledger and noise

Read when setting up the ledger, judging noise or choosing the number of repeats.

## Ledger file

Plain text or a table, append-only. One row per run:

| field | content |
|---|---|
| run id | counter, never reused |
| hypothesis | one sentence, why this should move the metric |
| command | the exact command, including flags and seed |
| versions | code ref (commit or diff id), data snapshot, tool and model versions, machine class |
| result | primary metric (all repeats), failures and timeouts, constraint checks one by one |
| decision | reject, candidate, winner, stop; with the reason |

The header block repeats the frozen preconditions (objective, metric, constraints, sample set id, evaluator id, budget) so a reader needs nothing else.

## Learning the noise

1. Run the baseline 5 to 10 times in the final environment; record min, median, max.
2. Treat a variant as better only if its median beats the baseline median by clearly more than the baseline's spread, and its worst run is not worse than the baseline's typical run.
3. For small differences, interleave baseline and variant runs (A, B, A, B) so drift in the machine affects both.
4. For rates over a fixed sample set (hit rate), differences of one or two samples are noise; report counts, not only percentages. For stochastic agents, several attempts per sample are needed; the attempt math lives in the capability-ecosystem repo (packages/eval-bench).
5. Cost per task: include every call on the path (retries, judge calls, tool calls), not only the headline one.

## Constraint check list

Run every hard constraint on every variant, even clear winners: correctness against the independent samples, resource ceilings, compatibility, behaviour of neighbouring paths. A variant that was not checked against a constraint is not admissible.

## Stopping rule examples

- Budget spent (variants, time or money).
- Target met on frozen and held-out samples.
- Several consecutive variants inside the noise: the loop is exhausted; report the ledger and the likeliest remaining lever.
