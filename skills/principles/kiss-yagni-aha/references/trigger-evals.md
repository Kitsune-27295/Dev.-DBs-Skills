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

## Added 2026-12-02 (reuse ladder, benchmark method, command map)

Should trigger:

7. "Before I write this CSV export from scratch, how do I check whether the repo, the platform or an installed library already does it, and what do I tell a subagent so it does the same?"
8. "A post claims a write-less prompt cuts code by half. How do I tell whether that measurement is fair, and how should I test a change to our own minimalism rule?"

Near miss:

5. "Which package should I add for date parsing, and is it safe to put in the lockfile?" -> `dependency-supply-chain`

## Added 2026-12-02 (native-over-dependency catalogue; not run against a host)

Should trigger:
9. "Should I install lodash for cloneDeep and groupBy, or does the platform already do both? Anything that bites?" [kiss-yagni-aha]

Near miss:
6. "Restyle our confirmation modal: spacing, motion and focus order." [frontend-design-craft]

---

## Merged from `yagni-evolutionary-architecture` (2026-12-03)

# Trigger evals (yagni-evolutionary-architecture)

Last verified 2026-11-27. Mental test of the description, not a measured run.

## Should trigger
1. "We want a plugin bus and multi-tenant routing now in case we need them next year. Worth it?" -> this skill
2. "A manager says YAGNI means we can skip tests and refactoring to hit the date." -> this skill
3. "Should this prototype use Kubernetes and Kafka from day one, or be replaced later?" -> this skill

## Near-miss (belongs elsewhere)
1. "Should I add this boolean parameter to the helper now?" -> `kiss-yagni-aha`
2. "Monolith or microservices for our team of six?" -> `monolith-architecture` / `microservices-architecture`
3. "Two helpers look alike; should I merge them?" -> `kiss-yagni-aha` / `ssot-and-dry`
