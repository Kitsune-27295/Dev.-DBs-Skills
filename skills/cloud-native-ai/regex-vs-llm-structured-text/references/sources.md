# Sources: Regex vs LLM for Structured Text

Last verified 2026-12-01.

## Origin

- The idea (rules first, a confidence threshold, the LLM only for the doubtful remainder, measured coverage and escalation) comes from a catalogue entry in an MIT-licensed third-party agent-skills collection, read only through a short internal summary (a "ficha"). No third-party text, example or metric was copied; wording, tables and the metrics method are original. The summary's example threshold is mentioned only as a starting point to be replaced by data.
- A duplicate entry expected from another slice was not found in the summaries, so nothing else was merged.
- Neighbor skills read in this pack: `validator-input-parser` (deterministic validation at the trust boundary; linked for safe regex and the final gate), `agentic-rag-architecture` (smallest AI system; linked for the wider choice), `model-effort-routing`, `prompt-caching-strategy`.

## Licence

Original text. The inspiring source is MIT; nothing of it is reproduced.

## Baseline gaps (admission)

Desk baseline, **not a measured run** (re-run with fresh contexts before release):

1. "Extract these invoices or quizzes in bulk and cheaply": typically proposes sending each document to an LLM with a JSON schema, or writes one large regex; no routing by confidence, no cost comparison.
2. "Regex or LLM for this form?": typically gives an opinion from the first example without measuring format regularity on a sample.
3. "My parser fails on 5% of cases": typically patches the failing patterns one by one; rarely proposes treating the failing slice as an escalation set with a scorer, a threshold from data, or a held-out check.

Admission check: `validator-input-parser` is deterministic and at the trust boundary, it has no LLM step, scorer or escalation; `agentic-rag-architecture` picks an architecture and does not cover extraction pipelines. Both are linked, and the pipeline part is not covered elsewhere, so the full skill is kept (the ticket allowed reducing it only if the baseline showed the neighbors already answer).

## Claims not adopted

- Any accuracy, coverage, cost or savings figure from the source example: not used; they depend on that data set.
- A fixed threshold: the skill gives a method to find one.
- Claims about specific model names or prices: none.

## Reading limits

Only the short summary of the original entry was read. No script is shipped; examples are patterns, not tested code.
