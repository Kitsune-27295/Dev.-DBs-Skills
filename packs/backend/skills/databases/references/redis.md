# Redis

## Caching
- Cache-aside with TTL; after a database write, delete the key rather than writing the new value, since concurrent writers can leave the older one.
- Include tenant in the key. Stampede: one rebuild under a short distributed lock or early refresh with jittered TTLs; an in-process lock does not cover other instances.
- Eviction: `allkeys-lru` or `lfu` for caches; `noeviction` for queues and sessions you cannot lose. `volatile-*` with no TTLs behaves as `noeviction`. Keep cache and durable data on separate instances; numbered databases share memory and policy.

## Atomicity
Single commands are atomic; check-then-act needs a script or `MULTI` with `WATCH`. Set TTL in the same operation as the counter.

## Locks
`SET key token NX PX ms`, release with a script that compares the token. Expiry can pass while the holder is paused, so a lock only reduces duplicate work; correctness needs a fencing token or a database constraint.

## Messaging
- Pub/Sub drops messages for absent subscribers.
- Streams with groups are at-least-once: ack after success, make handlers idempotent, reclaim stale pending entries (`XAUTOCLAIM`), cap delivery attempts. `MAXLEN` can trim unprocessed entries.

## Operations
`SCAN`, not `KEYS`; no `FLUSHALL` without authorization. In Cluster, multi-key commands and scripts need one hash slot (`{tag}`). Persistence is RDB or AOF: without a tested configuration assume data can vanish. Set connect and command timeouts and bound the pool. Require auth and TLS; never expose it publicly.
