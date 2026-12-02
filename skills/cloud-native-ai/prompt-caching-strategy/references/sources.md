# Sources: Prompt Caching Strategy

Last verified 2026-12-01.

## Origin

- The idea (a stable prefix, scoped keys, an offline estimate labelled unmeasured and a defined hit rate) comes from a catalogue entry in an MIT-licensed third-party agent-skills collection, read only through a short internal summary (a "ficha"). No third-party text or numbers were copied; wording, layout and the estimate method are original.
- The provider pages to read at use time (not re-fetched while writing this skill, so nothing here is quoted from them): the provider's prompt-caching documentation and its pricing page. The sibling skill `agent-cost-report` already records a dated read of those pages for the Claude case; read its sources file for field names rather than copying figures.
- Neighbor skills read in this pack: `caching-strategies` (data caches), `model-effort-routing` (model and effort; mentions only the cache cost of switching), `context-and-harness-engineering` (cache-safe context handling), `agent-cost-report`.

## Licence

Original text. The inspiring source is MIT; nothing of it is reproduced.

## Baseline gaps (admission)

Desk baseline, **not a measured run** (re-run with fresh contexts before release):

1. "My Claude app spends too much on the same system prompt": typically says "enable prompt caching" with remembered multipliers and a remembered minimum length, without reading current docs, without checking reuse frequency, and without saying where variable content goes.
2. "Why am I getting no cache hits?": typically lists generic causes; rarely proposes a byte-level diff of two consecutive requests or checking the usage fields to confirm caching is on.
3. "Estimate the saving before I turn caching on": typically states a headline percentage; does not model write cost, break-even calls or expiry, and does not label the figure unmeasured.

Admission check: `caching-strategies` covers caches of data and states nothing about prompt prefixes or token usage fields; `model-effort-routing` and `context-and-harness-engineering` mention prompt-cache effects only as side effects of switching or trimming, and are linked for those. Not covered anywhere: prefix layout, key scoping for prompt caches, offline estimate, hit-rate definition.

## Claims not adopted

- Every price, multiplier, minimum length and lifetime: deliberately absent (dated; read the current docs).
- Quoted percentage savings from vendors or third parties: not used.
- The idea that a cache key can double as authorization: rejected, the skill says the opposite.

## Reading limits

Provider documentation was not fetched for this skill; the method is provider-neutral and the Claude-specific fields are named only in `agent-cost-report`'s sources.
