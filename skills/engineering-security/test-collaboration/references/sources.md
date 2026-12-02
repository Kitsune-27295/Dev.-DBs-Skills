# Sources - test-collaboration

## Origin
Idea from an internal ficha of a third-party skill collection (MIT-licensed source; ficha ECC-skills-S05, entry "test-collaboration"), rewritten in the maintainer's own words. No third-party text, lists or examples were copied.

## Licence
Source collection MIT, no restriction on ideas. This skill's text is original.

## Baseline gaps (what an agent without the skill does)
Analytical baseline from the three admission requests; no scored with/without run has been executed yet.
1. "Which tests protect this rule?": the agent greps for the rule's name and lists whatever matches; no stable ids, no state, no statement of what is missing.
2. "Close this bug with a regression guard": the agent writes a simplified test that passes on the old code too, and marks the bug done.
3. "Client and server must test against the same contract": the agent copies the fields into both test suites, creating two specs that drift.
Gaps: no stable id and state model, no real-failure-shape rule, no single contract input, no "not applicable needs a reason", no drift warning.

## Claims not adopted
- A required file name or location for the register (the source named one; this skill is tool and layout neutral).
- Calendar-based re-scan cadence (replaced by event triggers, as the ficha says).

## Reading limits
Neighbor skills read in this pack for boundaries only. No external URL fetched.
