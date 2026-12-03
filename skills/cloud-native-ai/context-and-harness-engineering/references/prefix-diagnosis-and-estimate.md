# Prefix Diagnosis and Offline Estimate

Last verified 2026-12-01. Method only; no prices or minimums are stated here because they are dated. Fill them from the provider's current pages and write the retrieval date next to each.

## Contents
- Diagnose a missing hit
- Estimate layout
- Worked shape (symbols only)
- Reporting the measurement

## Diagnose a missing hit

1. Capture the full request body (tools, system, messages, parameters) of two consecutive calls that should share a prefix, in a place where secrets are not logged. Redact values for the diff if needed, but keep structure and order.
2. Diff them from the top. The first differing byte is where the shared prefix ends. Typical causes: a timestamp or request id in the system text, tool or key order that varies, a changed tool schema, a different model or setting, retrieved text placed before the stable part.
3. Check the prefix length against the provider's current minimum for this model.
4. Check the gap between calls against the lifetime in use; a gap longer than the lifetime is a write each time.
5. Check the usage fields: if neither cache-write nor cache-read tokens appear, caching is not enabled or the prefix is below the minimum.
6. Fix the earliest difference first; later ones may vanish.

## Estimate layout

For one lifetime window with `n` calls sharing a prefix of `P` tokens, variable input `V` per call and output `O` per call:

- No caching: `n * (P + V)` input tokens at the base input rate, plus output.
- Caching, steady traffic (one write, `n - 1` reads): `P` at the write rate, `(n - 1) * P` at the read rate, `n * V` at the base rate, plus output.
- Caching, sparse traffic: add one write per expiry; with calls spaced beyond the lifetime every call is a write.
- Break-even `n`: the smallest `n` where the caching total is below the no-caching total.

Write the rate multipliers as symbols (`w`, `r`) until they are read from the current docs. Sensitivities worth a line each: prefix edits (each forces a rewrite), traffic shape, lifetime option, and the share of tokens that is genuinely stable.

## Worked shape (symbols only)

`P = 8,000`, `V = 300`, `n = 50` per window: compare `50 * 8,300` base-rate tokens against `8,000 w + 49 * 8,000 r + 50 * 300` weighted tokens. With the real `w` and `r` filled in, the difference is the estimated saving, labelled unmeasured. If `V` is large relative to `P`, or `n` small, the saving shrinks.

## Reporting the measurement

Report: window, number of calls, summed uncached input, cache-read and cache-write tokens, hit rate (cache-read over total input), the prefix changes during the window, and what you did not measure (output tokens, latency if not timed). Do not extrapolate beyond the window without saying so.
