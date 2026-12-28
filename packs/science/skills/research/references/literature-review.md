# Literature reviews

Read when screening, counting or synthesizing a set of studies. Database syntax belongs to `scientific-databases`.

## Choose the type

| Type | Answers | Minimum |
|---|---|---|
| Narrative | What is the landscape? | Stated selection basis |
| Scoping | What has been studied, how, where are the gaps? | Protocol, reproducible search, charting table |
| Systematic | What does the evidence show for a precise question? | Protocol first, several databases, screening with reasons, bias appraisal |
| Meta-analysis | What is the pooled effect? | A systematic review whose studies are comparable enough to pool |

Reporting standards: PRISMA 2020 (27-item checklist, flow diagram) for systematic reviews; its ScR extension for
scoping reviews; PRISMA-S for reporting searches. PRISMA says how to report, not whether a study is good. Health
protocols can be registered in PROSPERO before screening. Check current versions of all of these.

## Protocol, written before the first real search

- Question: PICO (population, intervention or exposure, comparator, outcome) for clinical work; system, method,
  baseline and metric for technical work.
- Databases, date window, languages, publication types.
- Inclusion and exclusion criteria, and the exact search strings.
- What will be extracted and how disagreement is resolved.

A criterion changed after seeing results is a deviation: record it and why.

## Deduplicate in this order

1. DOI (case-insensitive, strip the resolver prefix)
2. PMID or arXiv ID (drop the arXiv version suffix)
3. Exact title
4. Normalized title plus first author and year

A preprint and its published version are one study. Two papers from one cohort are one population: note the overlap.

## Screen

Title, then abstract, then full text. At full-text stage record one reason per exclusion (wrong population,
intervention or outcome, not primary research, duplicate, no full text, outside window). Keep counts at every stage so
the flow adds up. A systematic review normally uses two independent screeners; one reader, including a model, is a
limitation to state, not a detail to omit.

## Extract

One row per study: design, population or data, method, comparator, outcome and its measure, result with uncertainty,
funding or conflicts, limitations. Technical work adds dataset, benchmark, metric, baseline and whether code and data
allow reproduction. Extract from the results, not from the abstract.

## Synthesize

- Organize by theme or question; put conflicting findings side by side with a reason if one is supported.
- Report null and negative results. Note publication bias where only positive results surface.
- Grade certainty per outcome (GRADE is the usual scheme in health), not per paper.
- Do not pool effects measured on different scales, populations or designs just because a number exists.

## Deliverable

Question; review type and search window; search log; criteria; counts per stage; evidence table; thematic synthesis;
gaps and limitations; verified references.

## Search log shape

| Database | Date | Query (verbatim) | Filters | Results | Export |
|---|---|---|---|---|---|
