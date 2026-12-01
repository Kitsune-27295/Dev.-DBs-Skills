# Trigger Evals: prompt-caching-strategy

Last verified 2026-12-01. Check the description against these before editing it. Held-out near-misses are marked.

## Should trigger

1. "My Claude app spends too much on the same system prompt every request." -> `prompt-caching-strategy`
2. "Why am I getting no cache hits? The usage shows zero cache read tokens." -> `prompt-caching-strategy`
3. "Estimate the saving before I turn prompt caching on." -> `prompt-caching-strategy`
4. "Where should the timestamp go so my cached prefix stays stable?" -> `prompt-caching-strategy`

## Near misses (another skill owns it)

1. "Add a Redis cache in front of this product query with a TTL." -> `caching-strategies`
2. "Should this task use the small model with low effort?" -> `model-effort-routing`
3. "How much did my Claude Code sessions cost this week?" -> `agent-cost-report`
4. (held out) "Our compaction code rewrites old messages and the cache keeps missing." -> `context-and-harness-engineering`
5. (held out) "Set Cache-Control and ETag headers for this API." -> `caching-strategies`
