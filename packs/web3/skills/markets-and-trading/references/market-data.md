# Market data: compare, brief, assess, plan

## Deterministic comparison

- Do not mutate inputs. Normalise text (Unicode NFKC, trim, collapse spaces), timestamps to UTC; reject non-finite numbers and probabilities outside 0 to 1.
- Match by stable identifier, then exact normalised claim; similarity is not proof.
- Classify each item match, conflict, missing or stale. Keep duplicates that disagree as conflicts.
- Freshness threshold: the user's, else state the one you assume (for example 24 hours for quotes, 30 days for notes). A missing timestamp is unknown, never "now".
- Sort by identifier; the same inputs and comparison time give the same output.
- Missing inputs: ask for them; do not search the user's private stores broadly.

## Signal quality

Record the probability with time and link, then liquidity, spread, depth, market age, trader concentration if known, resolution authority and wording, fees, and access restrictions. Watch manipulation in thin markets, long-dated prices distorted by capital lock-up, and favourite-longshot bias. Compare with non-market sources (filings, polls, internal figures). Conclude usable, weak or unsuitable for the stated decision. In a product, show timestamp and staleness beside the number and define behaviour when the feed fails; an alert notifies, it does not trade.

## Brief

Separate facts, market-implied signals and your interpretation; cite beside each claim; distinguish publication time from retrieval time; list open questions.

## Planning worksheet (non-executable)

Restate the idea as a neutral hypothesis. Collect, without inventing: eligibility and jurisdiction, venue and market id, side and limit as the user states them, maximum spend, fees, slippage boundary, time in force, resolution rule, deadline. Missing items stay unknown. If asked to execute, list the unresolved gates and stop.

## Failures

Missing or rejected credential: name the scope needed, never collect it in chat. Rate limited: honour `retry-after` once, no loop. Timeout or malformed response: at most one read retry, then report the snapshot unavailable; never present cached or sample data as live. Partial results are labelled incomplete.

## Small read-only client rules

GET only; HTTPS to a fixed origin; no redirects followed with credentials; timeout; no credential on public routes; output carries source, status, retrieval time and cache headers.
