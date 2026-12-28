# Comparing candidates and racing workers

Read when several workers attempt the same task. Use it where one attempt would lock in the wrong shape; it costs a multiple of a single run.

## Declare the shape first

| Shape | Selection rule, fixed before starting |
|---|---|
| Partition | each worker owns a slice; all required slices need a result |
| First pass | the first result that meets the check wins |
| Rank all | score every result and order them |
| Best of, then merge | pick a base and port the best parts of the others |

## Best of, then merge

1. Write one prompt that all candidates receive: the artifact to produce and a short rationale naming alternatives rejected.
2. Write 3 to 6 gradeable criteria before seeing any output. The candidates see the task, not the scoring.
3. Start each candidate in a fresh context with its own output directory or worktree. Different model families widen the range; the same model repeated is fine when the work is mostly volume.
4. Optionally start a read-only judge in a fresh context, from a different family than the coordinator when the host offers one, scoring candidates by anonymous label.
5. Read every candidate end to end and score it criterion by criterion. A disagreement with the judge means a bias or a vague criterion; read both reasons.
6. Pick the base that a maintainer can extend most easily without breaking invariants; between near equals, the smaller interface.
7. Port by hand the one or two good ideas from each loser, so the result still has one model behind it.
8. Verify the merged artifact like any other. A problem found now means a weak prompt or a missed idea from a candidate.

Convergence is a good sign: ship the shared shape. Wide divergence means the prompt was underspecified; tighten it and rerun instead of averaging.

Report the base and why, what was ported from which candidate, what was rejected, dropouts and the verification result.
