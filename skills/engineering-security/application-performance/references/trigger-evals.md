# Trigger evals

Last verified 2026-11-27

Should trigger `application-performance`:

1. "The orders page takes six seconds to load as the table grew. Make it faster."
2. "Where is the time going in this endpoint? p95 is 2 s and I do not know what to fix first."
3. "Add a performance budget to CI so this import job cannot get slower unnoticed."
4. "Our hourly load job is fast but the dashboard still shows data 40 minutes old; where do I start measuring?"
5. "Save the benchmark baseline as JSON and compare p95 and build time before and after my change."

Near misses (expected owner in parentheses):

1. "Yesterday's deploy made checkout slow and nobody knows why." (`diagnosing-bugs`)
2. "This SQL query does a sequential scan; which index should I add?" (`database-audit`)
3. "Design cache invalidation for the product API." (`caching-strategies`)

---

## Merged from `benchmark-optimization-loop` (2026-12-03)

# Trigger evals - benchmark-optimization-loop

Authored 2026-12-01, **not run against a host**. (train) items tune the description; (held-out) items do not. Expected skill in brackets.

## Should trigger
1. (train) "Make this import job 3x faster without losing correctness." [benchmark-optimization-loop]
2. (train) "Improve the hit rate of this retrieval prompt; try variants and keep the best." [benchmark-optimization-loop]
3. (train) "Reduce the cost per task of our agent pipeline within a fixed budget." [benchmark-optimization-loop]
4. (held-out) "Run an experiment loop on the query planner settings and log every attempt." [benchmark-optimization-loop]
5. (held-out) "Iterate on the ranking function until recall at 10 improves, without touching the test set." [benchmark-optimization-loop]

## Near misses
1. (train) "Why is the orders page slow? Find where the time goes." [application-performance]
2. (train) "The export suddenly started failing after the last deploy. Find the cause." [diagnosing-bugs]
3. (train) "Design a regression suite and pick pass@k or pass^k for our agent." [none: lives in capability-ecosystem eval-bench]
4. (held-out) "Add a latency budget gate to CI." [application-performance]
5. (held-out) "Prove this fix works with evidence per criterion." [verification-loop]

## Added 2026-12-02 (A/B harness build rules; not run against a host)

Should trigger:
6. "Build a harness that runs our coding agent with and without the new rule file on 30 tasks and tells us whether it cuts code without dropping safety." [benchmark-optimization-loop]

Near miss:
6. "A blog post says this skill saves 50% of the code. Is that measurement fair?" [kiss-yagni-aha: benchmark method reference]
