# Cost, caching, budgets, logs

Provider specifics below follow Anthropic's Messages API as documented in December 2026; check current docs, and the equivalents for other providers.

## Caching

- Order: tools, system, messages. Stable content first; volatile content after the last breakpoint.
- Explicit breakpoints are limited (4 per request) and the minimum cacheable prefix is model-dependent (512 to 4096 tokens).
- Cache writes cost more than plain input and reads much less, so caching pays only when the prefix is reused within its lifetime (default five minutes, a longer option costs more).
- Verify with the usage fields for cache creation and cache read.

## Routing

- Route on an observable property (task type, input size, item count) with thresholds tuned on labelled data, not guessed.
- Keep model names and prices in one config, not scattered constants.
- Log the chosen route and its outcome so thresholds can be revisited.
- Escalate on a failed validation, with a cap on escalations.
- Compare against the simpler option: one capable model at lower effort.

## Retries and budgets

The official SDKs retry transient errors by default (two retries), so wrapping them in another loop multiplies attempts. Configure the SDK's retry and timeout instead. Timeouts are retried too, so wall-clock can reach the timeout times the attempts.

Budget with a frozen record per call (model, tokens, cost) so the total is auditable, and reserve before sending:

```python
def reserve(spent: float, held: float, worst_case: float, limit: float) -> float:
    if spent + held + worst_case > limit:
        raise RuntimeError("budget exceeded before sending")
    return held + worst_case  # under a lock or a database transaction
```

## Usage reports

- Confirm the log exists before reporting; never fill gaps with estimates presented as data.
- Know whether rows are per call (sum) or cumulative snapshots (latest per session, then sum).
- Prefer the recorded cost over recomputing from today's prices.
- Group by model, day and session; say which time zone defines a day (ISO timestamps are usually UTC).
- Persisted transcript bytes are not context size or billed tokens.

## Context audits

List what loads every request (system text, tool schemas, instruction files, memory, history), measure each with token counting, and act on the largest: defer or remove unused tools, shorten descriptions, clear or summarise old tool results.
