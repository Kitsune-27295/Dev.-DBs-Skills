# Trigger Evals

Last verified 2026-11-27. Prompts checked by reading against the description.

## Should trigger (kiss-yagni-aha)

1. "These three functions look alike; should I extract a shared helper now?"
2. "Add a `legacy` boolean to `formatInvoice()` so the new caller works."
3. "Should I add a config option and an interface in case we need a second provider later?"
4. "Is a repository interface over our storage speculative, or an allowed boundary? And do generated files count toward our 400-line limit?" (section 8)

## Near misses (belong elsewhere)

1. "Is the Customer model duplicated across our billing and shipping services?" -> `ssot-and-dry`
2. "Should we build a multi-region layer before launch? Weigh build, delay, carry, repair costs." -> `yagni-evolutionary-architecture`
3. "Where should `new PostgresRepo()` be called?" -> `solid-principles`

## Added 2026-12-02 (shortcut ledger and levels)

Should trigger:

5. "I'm taking the simple path with an in-memory cache for now. How should I mark it so the limit isn't forgotten, and can you list every deferral like that in the repo?"
6. "Be as lazy as possible and push back on anything in this ticket we don't need, but don't skip updating the callers and tests."

Near miss:

4. "Find unused flags, dead endpoints and config keys across the repo, with proof nobody consumes them." -> `simplification-audit`
