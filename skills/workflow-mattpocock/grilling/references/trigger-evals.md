# Trigger Evals

Added 2026-12-02; not run against a host. Expected skill in brackets.

Should trigger (`grilling`):
1. "Grill me about specs for the workflows I want to build; help me find the loops in my week worth delegating."
2. "Stress-test my plan for the new billing flow before I start building."

Near-miss:
1. "Turn this agreed spec into tickets I can pick up one by one." [`to-tickets`]
2. "Run the spec end to end now." [`implement-spec`]

---

## Merged from `grill-with-docs` (2026-12-03)

# Trigger evals: Grill With Docs (`grill-with-docs`)

## Should trigger

1. "Grill me on this design and keep the glossary and ADRs updated as we go." Expected: `grill-with-docs`.
2. "We are in the repo: sharpen this idea and record the domain terms in GLOSSARY.md." Expected: `grill-with-docs`.
3. "Stress-test the plan and write an ADR for every hard-to-reverse decision we settle." Expected: `grill-with-docs`.

## Near-miss (should not trigger)

1. "Grill me on a talk outline; there is no repo and nothing should be saved." Expected neighbour: `grill-me`.
2. "Just interview me with the rounds format, no docs." Expected neighbour: `grilling`.
3. "Rename the overloaded term 'account' across the glossary." Expected neighbour: `domain-modeling`.
