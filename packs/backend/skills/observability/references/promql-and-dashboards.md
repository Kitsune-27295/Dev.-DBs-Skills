# PromQL and dashboards

Prometheus and Grafana behaviour as of 2026-12; check current docs.

## Queries

```promql
# error ratio per service
sum by (service) (rate(http_requests_total{code=~"5.."}[5m]))
  / sum by (service) (rate(http_requests_total[5m]))

# p95 latency from a classic histogram: aggregate first, keep le
histogram_quantile(0.95, sum by (le, service) (rate(http_request_duration_seconds_bucket[5m])))

# native histogram: no _bucket and no le
histogram_quantile(0.95, sum by (service) (rate(http_request_duration_seconds[5m])))
```

- `rate` first, then `sum`: aggregating counters first hides resets.
- The range needs at least four scrape intervals; in Grafana use `$__rate_interval`, which is
  `max($__interval + scrape interval, 4 x scrape interval)`. Set the data source's scrape interval correctly.
- `increase` extrapolates and can return fractions for integer counters.
- A quantile is only as precise as the bucket boundaries: put one at the latency target so the ratio
  "requests under target" is exact.
- A label filter that matches nothing returns empty, not an error: test each selector.
- A counter series that does not exist yet (no 5xx since start) drops out of a ratio instead of reading zero. Fill it
  only when zero is the truth: `or vector(0)` for an unlabelled result; after `sum by (service)`, use
  `or 0 * sum by (service) (rate(http_requests_total[5m]))` on the numerator.

## Dashboard as code

- Keep a stable `uid`, so links survive re-import; make the data source a variable instead of a hard-coded ID.
- Variables for environment and service; "All" must not sum across environments by accident.
- Units on every field (`s`, `bytes`, `reqps`, `percentunit` for 0 to 1 ratios).
- Thresholds come from the targets, not from taste; colour is not the only signal.
- Default time range that shows a whole incident (some hours), refresh no faster than the scrape interval.
- A panel that is edited in the UI and also provisioned from files is overwritten by the next load: pick one home.
- Before import, parse the JSON and query every expression against the real data source; after import, open it.

## Typical service-specific rows

| System | Watch |
|---|---|
| API or gateway | request rate, error ratio, p50/p95/p99, upstream health, open connections |
| Kafka | under-replicated partitions, consumer lag (and its age), disk, rates |
| Elasticsearch | cluster health, unassigned shards, search latency, indexing rate, heap and GC |
| Worker queue | oldest item age, depth, processing rate, retries, dead-letter count |
| Database | connections against the limit, slow queries, replication lag, disk headroom |
