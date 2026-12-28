# Trusting a number

For any latency, throughput, size, cost, speedup, regression or eval score you measured. A number can be precise and still describe something other than the work you think it does.

## Before running

- Write the claim in the words you would publish ("export is faster at the median on the large dataset"). The questions below test that sentence.
- Write what result would change the decision, and the noise floor. If run-to-run spread is larger than the effect, stop.
- Read the measuring script: what it times, what it counts, what it ignores.
- Check how busy the machine is. If other load cannot be stopped, interleave the sides and say so.

A rough figure the user asked for needs one run: still answer questions 4 and 7 and say it was one run. A choice between options is not a rough figure.

## Seven questions, each answered from a run

1. **Why not double?** Name the limiter from a profile or counters taken during a run, not from reading code. Profile in a separate run you do not report, since profilers slow things. Evidence sources: per-process CPU, a runtime profiler, I/O wait, syscall counts; then map the hot spot to source. Check that the load generator did not saturate first. When a change did not move the number, find the limiter that explains why before calling the change useless.
2. **Was each side tuned?** Release build, production flags, pools, batching, warm or cold caches as in production, same versions and data. A side left on defaults compares configurations, not implementations. A limiter that is a setting (a commit per row, a debug build, a missing index) means that side is untuned: tune it and measure again before picking a winner. If you cannot tune it, pick no winner from that run; narrowing the wording does not help someone choosing what to adopt.
3. **Does it break a limit?** Compare against bandwidth, core count, and the share of time the changed part took: removing a tenth of the run buys about a tenth at most. A result past a limit measured a cache, a no-op or a bug.
4. **Did it error?** Count failures and non-success responses and check outputs are correct. Add the count if the script lacks it.
5. **Does it reproduce?** At least 5 runs per side, alternating (A, B, A, B). Report median and range. A gap inside the variation is no measurable difference; for a close call use a statistical test.
6. **Does it matter?** Put a micro result next to the end-to-end path the user waits on, at realistic size and concurrency.
7. **Did the work happen?** Confirm it ran inside the timed region: requests arrived, rows were written, results were consumed. Unconsumed lazy sequences, unawaited calls and timeouts yield numbers for nothing.

## Eval scores

Ask also: did every run do the task, does the gap hold across repeated trials and models, and does the scenario matter to a user.

## Reporting

Lead with the verdict: faster, slower, no measurable difference, or inconclusive. Give number, unit, run count, range and limiter. It is inconclusive if you claim a difference without a limiter, a side ran untuned, or questions 4 or 7 went unchecked; name the gap. Inconclusive, or a measurement of the wrong surface, is not a pass; flag it.

## Fixing one slow thing

Record the baseline first. Then consider remedies from cheapest, stopping when the target is met: stop doing unused work; do it once; do it less; do it later; do it when nobody waits; do it concurrently; do it cheaper. Measure again after each change. Parse profile artifacts and compare them by query (for example load both into SQLite and diff) instead of by eye. A fix that crosses a function boundary gets its shape designed first (`designing-changes`). Put the baseline through the seven questions before planning from it, and every later number too. Trace the code to ground each hypothesis, and claim no performance ceiling without running it. Report the baseline, the post-fix number, the delta and the artifact path.

## Climbing toward a target over many attempts

1. Name the workload dimensions that can move the result (data size, history, state, concurrency) and reproduce the user's complaint with a realistic case. Take the target and floor from the user's numbers when given, otherwise agree them. Fix one metric, its direction, and a stop condition pairing a target with a minimum number of attempts, so an early lucky run does not end the work, and a ceiling (variants, time, spend, data touched), so a miss ends it too. If no case reproduces the complaint, fix the reproduction before any attempt.
2. Build one command that prints the metric, error count and amount of work done. Show it separates a slow case from an easy one, then freeze it. Record the baseline and a passing regression suite. Hold back inputs, or a replay, that the attempts never see, and check the final candidate on them: a frozen metric can be overfitted. Put the harness through the seven questions before freezing it, and have the one command sample enough to clear the noise (a median of N, not one run).
3. Keep a log, one row per attempt: hypothesis, change, before, after, tests, kept or reverted. Read it before each new attempt.
4. One hypothesis per attempt, naming a mechanism. Keep it only if the metric moves past noise and the suite stays green; otherwise revert your own change in full. Commit accepted changes only where the project's rules allow it. Where subagents exist, delegate each change and review its diff. For performance, try hypotheses in the remedy order of the section above, cheapest first; only the order carries over, not its stop rule. Ground each hypothesis in how the target is built, so the mechanism it names is specific.
5. On a plateau change category, re-read the source, combine near-misses or try something more radical before concluding the target is out of reach. Correctness and simplicity outrank the number: revert a win that breaks behavior, keep a simplification that holds the number.
6. Stop at the condition, or when remaining ideas are not worth their cost. Do not relax the condition to meet it. Do not quit while cheap untried ideas remain; if you are stuck, say so instead of spinning.
7. Report the metric and target, baseline to final with the percent delta, attempts kept and reverted, each accepted fix, the log path and the best idea to try next.
