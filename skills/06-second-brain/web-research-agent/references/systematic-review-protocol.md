# Literature, scoping and systematic reviews

Read when the user asks for a literature review, a state-of-the-art background section, or a review of papers, preprints, patents or technical reports. The general research rules in `SKILL.md` still apply; this adds the protocol that makes a review reproducible.

## Contents
- 1. Pick the rigor level
- 2. Turn the topic into a question
- 3. Write the protocol before searching
- 4. Search log
- 5. Deduplicate
- 6. Screen
- 7. Extract
- 8. Synthesize with confidence grades
- 9. Verify every citation
- 10. Output outline

## 1. Pick the rigor level

| Level | Use for | What it promises |
|---|---|---|
| Narrative | orientation, a quick background | a reasoned synthesis, no completeness claim |
| Scoping | mapping concepts, methods and gaps | a recorded search, broad inclusion, no quality pooling |
| Systematic | claims that will be published or acted on | a protocol fixed in advance, reproducible search, recorded exclusions |
| Meta-analysis | pooled effect sizes | a systematic review plus statistics; hand the statistics to a specialist method |

Ask which level is needed. Without an answer, default to scoping for exploration and systematic for anything published or safety-relevant. Never call a review systematic without a written protocol.

## 2. Turn the topic into a question

For clinical or life-science work use population, intervention or exposure, comparator, outcome. For technical work use: system or domain, method, baseline it is compared with, evaluation metric. Write the question in one sentence.

## 3. Write the protocol before searching

Databases or indexes, date range, languages, publication types, inclusion criteria, exclusion criteria, and the exact search strings. Typical indexes: a biomedical index for life sciences, a preprint server for computing, mathematics and physics, a broad scholarly graph or DOI registry for discovery, plus registries, patent offices, standards bodies or official technical docs when the field needs them. One index alone does not support a broad claim unless the scope says so.

## 4. Search log

One row per search, kept apart from the prose:

| Index | Date searched | Exact query | Filters | Results | Export |
|---|---|---|---|---:|---|

Keep the raw identifiers (DOI, index id, URL) and abstracts in the ledger (`report-and-ledger.md`), not in the narrative.

## 5. Deduplicate

Match on the strongest key available: DOI first, then the index identifier, then an exact title match, then a normalized title together with first author and year. Note the number of duplicates dropped.

## 6. Screen

Screen in three passes (title, abstract, full text). For systematic work record the exclusion reason for each dropped item: wrong population or data, wrong method, wrong outcome, not primary research, duplicate, full text unavailable, outside the date range.

## 7. Extract

A table with one row per included study: design, population or dataset, method, comparator, outcome or metric, key finding, limitations. For technical papers add the benchmark, the baseline and a reproducibility note (code or data available or not).

## 8. Synthesize with confidence grades

Group by theme, not paper by paper. Cover the strongest evidence, the conflicting evidence, methodological weaknesses, population or dataset limits, recency and replication, and open questions. Grade each claim:

- **High:** replicated, good-quality evidence from independent groups.
- **Medium:** plausible, yet held back by a small sample, a weak method or age.
- **Low:** early, single-source, speculative or weakly measured.

Report negative and conflicting findings; leaving them out biases the review.

## 9. Verify every citation

Before finalizing: resolve each DOI, index id or official URL; check authors and year; confirm the cited work makes the claim attributed to it; mark preprints as preprints; tell reviews from primary studies. A search snippet is never evidence.

## 10. Output outline

Title with generation date, review level, search window and indexes; research question; search strategy; inclusion and exclusion criteria; evidence summary table; thematic synthesis with grades; gaps and limitations; references; search log.
