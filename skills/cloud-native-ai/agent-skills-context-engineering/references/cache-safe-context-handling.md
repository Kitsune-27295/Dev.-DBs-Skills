# Cache-Safe Context Handling

Last verified 2026-11-30. Our own invariants for any code that trims, rewrites or logs the context sent to a model. They follow from how prompt caching works in general (a cached prefix is reused only while the bytes before the cache point are identical); check the provider's current documentation for exact limits and prices before relying on a number.

## Contents
- Why prefix stability is a hard constraint
- Invariants
- Detecting volatile content without rewriting it
- Reversible compaction with a retrieval handle
- Logging rules
- Tests

## Why prefix stability is a hard constraint

Providers that cache the start of a prompt reuse it only when everything before the cache point is byte-identical. A harmless-looking edit near the top (reordering tools, trimming an old message, swapping a timestamp) invalidates the cache for the whole conversation, so the next turn pays full input price and latency. Context hygiene that mutates the prefix can cost more than the tokens it saves.

## Invariants

1. **Never mutate the stable prefix.** System prompt, tool definitions and earlier turns are append-only within a session. Changes go at the end of the context, never in the middle.
2. **Keep order deterministic.** Tool lists, skill lists and map-derived sections are sorted by a fixed key; no iteration order that varies between runs.
3. **Put volatile data last.** Dates, request ids, user-specific state and retrieved snippets live in the final turn or a trailing block, not in the system prompt.
4. **Compact at a boundary, not in place.** When trimming is needed, produce one new prefix (summary plus the retained tail) and treat it as a new cache start; do not edit old turns piecemeal.
5. **Fail safe on doubt.** If a transformation cannot prove it leaves the prefix unchanged, skip it for this turn.

## Detecting volatile content without rewriting it

Cache misses often come from content that changes every request. Detect it; do not "fix" it by editing the prompt text in flight.

- Scan the prefix for patterns that rarely repeat: UUIDs, ISO timestamps, epoch numbers, random-looking hex or base64 tokens, absolute temp paths with a counter.
- Report the **type and position** (section name, byte offset), never the matched text.
- Surface it as a warning to the author, who removes the volatile value at its source or moves it to the tail. The runtime does not rewrite it, because a silent rewrite changes what the model sees and breaks the append-only rule.
- Compare a hash of the prefix between consecutive turns; a changed hash with no intended edit is the alarm, and the diff location points at the culprit.

## Reversible compaction with a retrieval handle

Compaction that destroys detail is only safe if the detail is not needed again. Make it reversible:

1. Store the full original (tool output, file content, page) outside the window under an opaque id.
2. Replace it in context with a short stub: what it was, size, and the id.
3. Give the agent a retrieval tool or a path that returns the original by id.
4. Keep the stub stable across turns, so replacing a large result once does not itself change later prefixes.

The stub records enough to decide whether to retrieve (kind, size, a one-line description), never the content. Clearing old tool results is the lightest form of this; the long-horizon techniques are in [long-horizon-context-strategies.md](long-horizon-context-strategies.md).

## Logging rules

Telemetry about context handling is itself a leak surface. Log **types, ids and counts**, never payloads:

| Log | Do not log |
|---|---|
| Event type, section name, token or byte counts, handle id, hash of the prefix | Prompt text, tool output, file content, matched volatile strings, credentials |
| Number of volatile matches by type | The matched values |
| Which compaction rule fired and how many items it replaced | The replaced content |

## Tests

| Test | Proves |
|---|---|
| Build the same context twice with a fixed clock | The prefix hash is identical |
| Append a turn | The prior prefix is byte-identical |
| Inject a UUID into the system prompt | The detector reports type and offset and logs no value |
| Compact, then retrieve by handle | The original is returned byte-for-byte |
| Capture logs during a run | No payload text appears, only types, ids and counts |
