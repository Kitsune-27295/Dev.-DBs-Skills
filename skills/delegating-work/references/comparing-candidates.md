# Comparing candidates and racing workers

Read when several workers attempt the same task. Use it where one attempt would lock in the wrong shape; it costs a multiple of a single run.

## Declare the shape first

| Shape | Selection rule, fixed before starting |
|---|---|
| Partition | each worker owns a slice; all required slices need a result |
| First pass | the first result that meets the check wins |
| Rank all | score every result and order them |
| Best of, then merge | pick a base and port the best parts of the others |

A fan-out may mix shapes: partition into slices and race identical briefs within a slice. In a model race, name each
arm's model before starting. If a requested model is rejected and a fallback runs, say so in the report. Verification
workers answer `PASS`, `ISSUES` or `BLOCKED` with evidence, and one that proves a defect reports every issue it can
prove, not only the first. The fan-out report states the race selection rule used and presents results as a table.

## Best of, then merge

1. Write one prompt that all candidates receive: the artifact to produce and a short rationale naming alternatives rejected.
2. Write 3 to 6 gradeable criteria before seeing any output. The candidates see the task, not the scoring. Let executable checks decide first and keep the rubric for what only judgment can score.
3. Start each candidate in a fresh context with its own output directory or worktree. When a seat's model is unavailable, keep at least two runners. Different model families widen the range; the same model repeated is fine when the work is mostly volume. A review or design panel takes one runner from each family available.
4. Optionally start a read-only judge in a fresh context, from a different family than the coordinator when the host offers one, scoring candidates by anonymous label and recommending a base while you read. If your own model is unknown or no other family is available, say the vendor-independence check did not run; if you skip the judge, say so. Start it once every candidate has finished. The grounds for skipping are narrow: executable checks decide the outcome, or no judge model is available.
5. Read every candidate end to end and score it criterion by criterion. A disagreement with the judge means a bias or a vague criterion; read both reasons.
6. Pick the base that a maintainer can extend most easily without breaking invariants; between near equals, the smaller interface.
7. Port by hand the one or two good ideas from each loser, so the result still has one model behind it.
8. Verify the merged artifact like any other. A problem found now means a weak prompt or a missed idea from a candidate.

Convergence is a good sign: ship the shared shape. Wide divergence means the prompt was underspecified; tighten it and rerun instead of averaging.

Report the judge's verdict (or that the judge was skipped), any convergence, the base and why, what was ported from which candidate, what was rejected, dropouts and the verification result. A candidate that returns nothing is noted as a dropout and the others go on.
