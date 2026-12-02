# Sources - module-regression

## Origin
Idea from an internal ficha of a third-party skill collection (MIT-licensed source; ficha ECC-skills-S03, entry "module-regression"), rewritten in the maintainer's own words. No third-party text, lists or examples were copied.

## Licence
Source collection MIT, no restriction on ideas. This skill's text is original.

## Baseline gaps (what an agent without the skill does)
Analytical baseline from the three admission requests; no scored with/without run has been executed yet.
1. "I changed module A and B broke": the agent fixes B and adds a test for A; it does not record who depends on A, so the next change repeats the break.
2. "Which tests after this change in a monorepo?": the agent runs the whole suite or guesses by folder name; no dependency evidence, no skip rule, no base commit.
3. "Organise acceptance commands by dependency": the agent writes a prose list; no executable command per module, no scan to keep it true, verdict from its own reading of output.
Gaps: no consumer ledger with evidence, no propagation rule, no pinned base, no exit-code verdict, no untrusted-command caution.

## Claims not adopted
- Any specific tool, graph generator or hook from the source collection (kept tool-neutral).
- Fixed thresholds beyond "about three interdependent modules", which is a rule of thumb, not a measurement.

## Reading limits
Neighbor skills read in this pack for boundaries only. No external URL fetched.
