# ClickHouse

Check current docs for your version.

## Table design
- `ORDER BY` is the sparse primary index: columns you filter on, generally low cardinality first. Hard to change later.
- Partition for data lifecycle (often by month), not for speed; many partitions hurt.
- `LowCardinality` for repeated strings; avoid needless `Nullable`.

## Deduplication and aggregation
- `ReplacingMergeTree` removes rows sharing the sorting key only during background merges, at no set time. A timestamp in `ORDER BY` stops retries with new timestamps from collapsing. For exact answers use `FINAL` or aggregate with `argMax`.
- A materialized view runs on each inserted block only: it sees no history (backfill separately), later updates or deletes. Target column state types must match the `-State` functions; read with `-Merge` and `GROUP BY`.

## Ingestion
- Insert in large batches; many small inserts create too many parts. For many small writers consider asynchronous inserts and decide whether to wait for the flush.
- Retried identical blocks may be deduplicated on replicated tables; do not rely on it without checking settings.
- Syncing from Postgres with `LISTEN/NOTIFY` loses changes while disconnected: use logical replication or an outbox.

## Diagnosis
`system.query_log` (`type = 'QueryFinish'`: duration, `read_rows`, memory) and `system.parts WHERE active`. `EXPLAIN indexes = 1` shows granules skipped. Large joins load the right side into memory: put the smaller table there or use dictionaries.
