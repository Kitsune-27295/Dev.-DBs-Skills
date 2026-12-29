# Deep reading, knowledge maps and recall

Read when reconstructing a document's argument, mapping it, or testing that someone understands it.

## Depth

| Mode | Deliverable |
|---|---|
| quick | thesis, up to three supporting claims with evidence, three open questions |
| deep (default) | argument tree, ledger, key terms, assumptions, counterarguments, limits |
| book | what each chapter does for the thesis, repeated versus independent evidence, tensions between chapters |

Long material: split on chapters or sections, analyze each, then run a separate synthesis pass. A book thesis map that
could have come from the introduction and conclusion alone means the middle was not used.

## Argument tree

State the central claim as a proposition ("X works better than Y because..."), never a topic ("about habits"). For a
descriptive text, state its organizing question and model. Units: claim, reason, evidence, data, example, assumption
(unstated premise), counterargument, limitation. An example never counts as evidence of generality.

Test each major argument: correlation sold as cause; one case generalized; missing baseline or comparison; a term that
changes meaning midway; evidence that supports only a weaker claim; ignored alternative. Attack the argument actually
made, at its strongest.

## Knowledge map

Every edge carries a verb: supports, explains, defines, illustrates, depends on, qualifies, contradicts, raises.
Proximity is not a relation. Evidence nodes carry location and label.

```text
THESIS: <claim>
├── supports → CLAIM: <claim>
│   ├── supports → EVIDENCE: <what> (p. 12)
│   └── qualifies → LIMITATION: <boundary>
└── depends on → ASSUMPTION: <premise>
```

Mind-map XML output: escape all source text placed in attributes.

## Recall loop (explain-it-back)

1. Name one mechanism or claim to learn.
2. The learner explains it with the source closed. Reopening first invalidates the test.
3. Find the first broken link: undefined term, missing cause, missing support, unknown boundary, or no transfer.
4. Reread only what repairs that gap; explain again.
5. Ask for a prediction in a new case, and for a case where the idea should not apply.
6. Leave a few questions for later review that retrieve mechanisms, not vocabulary.

A good summary written by you is not evidence that the reader understands. An analogy must say where it breaks.
