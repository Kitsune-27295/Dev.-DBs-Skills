---
name: prompt-caching-strategy
description: "Cut cost and latency of repeated LLM calls through a stable, reusable prompt prefix, and measure the gain instead of assuming it: identify endpoint, model, tier and cache mode, read the provider's current docs before using any price or minimum size, order the prefix (tools, system, messages) with variable content last, scope cache keys per user, workspace or revision, compare cost offline and label it unmeasured, and compute the hit rate as tokens read from cache over total input tokens. Not for data caches (use `caching-strategies`), choosing the model or effort (use `model-effort-routing`, which owns only the cache side effects of switching), reporting spend from transcripts (use `agent-cost-report`) or trimming and ordering an agent's whole context (use `context-and-harness-engineering`). Use when an LLM app spends too much on the same system prompt, when there are no cache hits, or to estimate the saving before turning prompt caching on."
---

# Prompt Caching Strategy

One idea: **a prompt cache pays only for a prefix that is byte-identical across calls, so design the prompt for stability, scope it for safety, and report the hit rate you measured, not the saving you hoped for.**

> **Scope boundary:** caches of application data (scope, staleness, invalidation, HTTP caching): `caching-strategies`. Which model and effort to pay for, and the cache cost of changing them mid-conversation: `model-effort-routing`. How code may trim or log context without breaking the prefix: `context-and-harness-engineering` (cache-safe handling). Reporting real spend from Claude Code transcripts: `agent-cost-report`. This skill owns the prompt prefix layout, key scoping, the offline estimate and the hit-rate measurement.

## Use cases

| Request | Go to |
|---|---|
| "My Claude app spends too much on the same system prompt" | Steps 1 to 4 |
| "Why am I getting no cache hits?" | Steps 2, 3 and 6 |
| "Estimate the saving before I turn caching on" | Steps 1, 5 and 6 |

## 1. Pin down the facts, from current docs

Record: provider and endpoint, model, billing tier, how caching is enabled (automatic or explicit breakpoints), cache lifetime options and the minimum cacheable prefix. **Read the provider's current prompt-caching and pricing pages before using any number**; prices, minimums, lifetimes and which models support caching change. Date every figure you write down and never paste numbers from memory, from this file or from a blog post. If the docs cannot be read, say the figures are unverified.

## 2. Lay out the prefix

The cached unit is a prefix, in this order: **tools, system prompt, then messages**. Put stable content first and everything that varies last.

- Stable: tool definitions, instructions, fixed examples, reference documents reused across requests.
- Variable, always at the end: the user question, timestamps, request ids, per-user state, retrieved snippets.
- A hit needs **identical** bytes up to the cache point: tool schemas, their order, parameter settings that the provider includes in the key, and system text. Sort anything built from a map or set; do not interpolate a date or id into the system prompt.
- Place cache breakpoints (when the provider uses them) after the largest stable block, not after variable text.
- Editing, trimming or reordering early content invalidates everything after it. Code that does this: `context-and-harness-engineering`.

## 3. Scope keys and check authorization first

- If your application keeps its own cache of prompts, responses or prefixes, key it by **user, workspace or revision** as the data requires, so one tenant's content is never served to another.
- **Authorization is checked before reuse.** A cache key, hash or id is not access control; anyone who can guess or obtain it must still be refused by a real check.
- Private data placed in a shared prefix is shared with every caller of that prefix; keep per-user data in the variable tail, or give each user a separate prefix.
- Do not log prompts to debug cache behavior; log counts and token fields.

## 4. Do not misuse caching

- Caching reduces the price and delay of repeated input; it does **not** shrink the context window. A cached token still occupies context.
- Never pad a prompt to reach a minimum cacheable length. If the stable prefix is below the minimum, the honest options are: accept no caching, merge more genuinely reused material into the prefix, or change what is reused.
- A one-off prompt or a prefix reused less often than the cache lifetime may cost more with caching than without (writes cost extra). Check the reuse pattern first.

## 5. Estimate offline, label it

Inputs: prefix tokens, variable tokens per call, calls per lifetime window, output tokens, and the provider's current multipliers for cache writes and reads. Compare, per window: no caching, caching with the expected number of writes (a rewrite after each expiry) and reads. Show both totals, the break-even number of calls, and the assumptions.

Label the result **unmeasured** whenever it has no real traffic behind it. State what would change the answer (burst vs steady traffic, a different lifetime, a prefix edit that forces rewrites).

## 6. Measure the hit rate

`hit rate = tokens read from cache / total input tokens`, where total input is uncached input plus cache-read plus cache-write tokens as the provider reports them. Take the fields from the response usage data, over a window long enough to include expiries, and report the result with the window and the traffic mix. If the rate is low, check in order: prefix changed between calls (a timestamp, id, unordered key), a prefix below the minimum, calls spaced beyond the lifetime, different models or settings sharing nothing, breakpoint placed after variable text. For Claude Code sessions, spend and cache lines from transcripts: `agent-cost-report`.

## Gotchas

- "No hits" is nearly always a prefix that is not identical; diff two consecutive requests' prefixes byte for byte before blaming the provider.
- Per-user data in the system prompt turns a shared cache into a per-user one and multiplies writes.
- A hit rate computed against only the cached part of the prompt is inflated; the denominator is all input tokens.
- Savings quoted from a vendor example or another team's workload do not transfer; measure your own.
- Caching can hide in the SDK or framework layer; confirm it is actually enabled by reading the usage fields.
- A cache key never replaces an authorization check.

## Quick Decision Checklist

- [ ] Endpoint, model, tier, cache mode and minimum size taken from current docs, dated
- [ ] Prefix ordered tools, system, messages; variable content last; deterministic ordering
- [ ] Keys scoped per user, workspace or revision; authorization checked before reuse
- [ ] No padding to reach a minimum; reuse pattern justifies the write cost
- [ ] Offline estimate shows assumptions and is labelled unmeasured without real traffic
- [ ] Hit rate defined as cache-read tokens over total input tokens and measured from usage fields

## Deep references

- [references/prefix-diagnosis-and-estimate.md](references/prefix-diagnosis-and-estimate.md): read when hits are missing or when writing the offline estimate.
- [references/sources.md](references/sources.md): read for baseline, origin, licence and claims not adopted.
- [references/trigger-evals.md](references/trigger-evals.md): read before editing the description.
