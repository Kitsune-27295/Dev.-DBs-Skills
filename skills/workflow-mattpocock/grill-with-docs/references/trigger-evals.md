# Trigger evals: Grill With Docs (`grill-with-docs`)

## Should trigger

1. "Grill me on this design and keep the glossary and ADRs updated as we go." Expected: `grill-with-docs`.
2. "We are in the repo: sharpen this idea and record the domain terms in GLOSSARY.md." Expected: `grill-with-docs`.
3. "Stress-test the plan and write an ADR for every hard-to-reverse decision we settle." Expected: `grill-with-docs`.

## Near-miss (should not trigger)

1. "Grill me on a talk outline; there is no repo and nothing should be saved." Expected neighbour: `grill-me`.
2. "Just interview me with the rounds format, no docs." Expected neighbour: `grilling`.
3. "Rename the overloaded term 'account' across the glossary." Expected neighbour: `domain-modeling`.
