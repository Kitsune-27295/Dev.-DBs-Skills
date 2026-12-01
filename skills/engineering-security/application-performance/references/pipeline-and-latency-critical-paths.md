# Pipeline and latency-critical paths

Read when the journey is a data load or an extract-transfer-load flow, or a hot path judged by percentiles and data age. The method (journey, measure, dominant cost, one fix, re-measure) stays in `SKILL.md`; this file only adds what those two shapes need. Iterating on a metric under a frozen judge: `benchmark-optimization-loop`. Cache design: `caching-strategies`.

## 1. Data pipelines

1. **Name the stages and time each one separately:** extraction, transfer, load, transform, and freshness (how old the newest row is when a reader sees it). One end-to-end number hides which stage owns the time.
2. **Measure the live tail first.** Before optimising, record how much data is still arriving or not yet processed while the job runs; a fast bulk load that leaves a growing tail has not improved freshness.
3. **Make writes idempotent, driven by a manifest** (which units were extracted, loaded, skipped). A rerun after a failure then repeats nothing and double-writes nothing, and speed work can be retried safely.
4. **Close with an accounting block as a correctness gate:** rows read vs rows written, maximum timestamp on each side, and the remaining tail. A faster run whose block does not balance is a regression (`verification-loop` owns the completion claim).

## 2. Latency-critical paths

1. **Keep distinct metrics distinct:** p50, p95 and p99 latency, data freshness (age), and queue depth. Each can fail alone; a healthy median says nothing about the tail or about stale data.
2. **Map the hot path segment by segment** (client, edge, service, store, downstream) and measure every segment; do not optimise one you have not timed.
3. **Optimisation order, cheapest first:** fewer round trips; cache with freshness metadata (every entry says how old it is); batching; hot/cold separation of data; backpressure so a slow stage sheds or queues load instead of collapsing.
4. **Canaries for stale data:** a known probe record whose age is checked continuously, so staleness pages before a user notices.
