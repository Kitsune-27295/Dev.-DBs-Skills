# Ideation lenses: generating alternative framings

`SKILL.md` teaches vocabulary and rewrites a description. This file is the step before that when the operator's description is thin, stuck on one framing, or only has one candidate problem: it gives named lenses that each produce a different reframing. Run two or three, not all. Each lens ends with candidates to rank in step 1 of `SKILL.md`, never with a verdict.

Pick by symptom: "we only see one solution" -> constraint removal or assumption flip; "everything we found is the same idea" -> adjacent-field borrowing or combination; "the problem feels too big or too small" -> scale shift; "nobody agrees what the problem is" -> assumption flip, then step 0 of `SKILL.md`.

## Quality gate for every lens

A candidate counts only if it is structural: the mechanism transfers, not just the label. Keep it when it yields one testable prediction ("if this framing is right, X should also hold"). Drop it when an expert in both vocabularies would call it a metaphor.

## 1. Analogy transfer

Use when the problem looks unique but probably is not.
1. Restate the problem with no domain nouns, only roles and relations ("many producers, one slow consumer, loss is costly").
2. List two or three other systems with the same roles; prefer the most distant one that still has the same causal structure.
3. Write how that system solves it, then what breaks when moved over.

Example: "Our report generator times out on large customers" becomes "a bursty producer feeding a fixed-rate consumer", which names the problem class of backpressure and brings queueing vocabulary (admission control, load shedding).

## 2. Constraint removal and tightening

Use when every option seems to need the same expensive thing.
1. List 5 to 10 constraints of the current approach, including unstated ones.
2. Mark each hard (physics or law), soft (convention) or hidden (never stated); work on soft and hidden ones.
3. For each, ask what happens if it is dropped, and what happens if it is made ten times stricter.

Example: "Search results must be exact" dropped gives approximate retrieval; "page must render in 100 ms" tightened gives precomputation at write time instead of read time.

## 3. Assumption flip (inversion)

Use when the team says "everyone knows that ...".
1. Write 5 assumptions the field treats as given.
2. State the opposite of each as a design.
3. Discard the incoherent ones; for the already-tried ones, check whether the conditions that made them fail have changed.

Example: "Users must log in before anything" flipped gives anonymous-first sessions that are claimed later.

## 4. Combination (cross-product)

Use when two vocabularies each solve half of the problem.
1. Pick two domains and list 5 core primitives in each.
2. Cross them in a small grid and read each cell as "what if primitive A did the job of B's problem?".
3. Keep the one or two cells where the mechanism, not the metaphor, survives.

Example: grid "versioned documents" against "rate limiting" yields time-windowed edit quotas per document, a design neither list contained alone.

## 5. Scale shift (abstraction ladder)

Use when the problem feels either too vague or too small to matter.
1. State the current problem in one sentence.
2. Go up: replace each specific element with a variable and ask whether the result is a known general problem. Go down: add an extreme case (one user, one billion rows) and see what breaks.
3. Compare the three rungs; the best rung to work on is often not the starting one.

Example: "Retry failed emails" generalises to "at-least-once delivery with idempotent receivers", which already has a mature vocabulary.

## 6. Change the viewpoint (agent, objective, timescale)

Use when the stated objective may be the wrong one.
1. Ask who else is acting in the system (the data, the reviewer, the operator) and describe the problem from their side.
2. Ask what objective would make the current problem disappear instead of being solved.
3. Try a different timescale (once, continuously, amortised) and note which framing gets easier.

Example: "Make the nightly import faster" becomes "make the import unnecessary" once the source can push changes.

## 7. Adjacent-field borrowing and the adjacent possible

Use when a field has just gained a new capability (cheaper compute, a new standard, a new tool) and old ideas may now work.
1. List what became cheap or possible in the last few years near this problem.
2. Ask which previously rejected approaches depended on exactly that being expensive.
3. Check one such revived idea against the evidence of why it failed, not just that it did.

Example: client-side processing rejected for slow devices becomes viable once the target devices changed.

## 8. Hold the contradiction

Use when two requirements look incompatible (fast and exact, open and private).
1. Write both requirements as sentences and refuse to trade one away.
2. Ask what structure would satisfy both at different levels (fast path plus exact fallback, public shape plus private values).
3. If none exists, name the real trade-off and who bears it.

## Closing the pass

For each lens run, keep at most two candidates and put each into the three-problems list of `SKILL.md` (name, term, sign that tells it apart). Say which lens produced it and one sentence on why the mapping is structural. If a lens produced only metaphors, say so and drop it.
