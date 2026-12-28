---
name: scientific-databases
description: "Use when the user wants records from PubMed or NCBI, US patents or trademarks from the USPTO, or gene, sequence, protein or expression lookups with gget, including a PMID, a MeSH query, a prior-art or patent-status check, a BLAST search or an Ensembl ID. Covers PubMed field tags and E-utilities limits, USPTO Open Data Portal, TSDR and assignment records, prior-art gaps, gget setup, version changes and data licences, and reproducible query logs. Not for planning, screening or appraising a literature review (`research`), and not clinical, legal or patentability advice."
---

# Scientific databases

One idea: a database answer is only as good as the query that can be replayed and the coverage that is admitted.

> **Kind:** procedure, model-invoked. **Role:** record retriever; interpretation stays with the user or a qualified professional.

## 1. Choose the source

| Need | Go to | Read |
|---|---|---|
| Biomedical literature, PMIDs, MeSH | PubMed and E-utilities | [references/pubmed.md](references/pubmed.md) before writing a query or a script |
| US patents, applications, trademarks, ownership | USPTO services | [references/uspto.md](references/uspto.md) before calling any endpoint |
| Genes, transcripts, sequences, structures, enrichment | `gget` | [references/gget.md](references/gget.md) before running or installing it |

Official record first; convenience indexes are labelled secondary and checked against it when the answer matters.

Done when: the database and the exact identifiers or concepts are named.

## 2. Check access and permission

- Read current API documentation before trusting a remembered endpoint, field or flag: these change without notice.
- Keys come from the environment or a secret store, never from the command line history, code or output.
- A query leaves the machine. Do not submit unpublished sequences, patient-derived data or an invention not yet filed without the user's explicit go-ahead.
- Creating accounts, accepting data licences, installing packages and downloading large databases need the user's authorization.

Done when: access method, key source and any data sensitivity are settled.

## 3. Run small, then page

Run a narrow query first and read what the service says it understood (for PubMed, `querytranslation`). Respect rate limits, set a timeout, check the HTTP status and any in-body error before parsing, and confirm the number retrieved equals the number reported.

Done when: results are complete or the truncation is stated.

## 4. Log and report

Record database, date, exact query or request body, tool version, filters, result count and output file. Keep identifiers verbatim, prefixes and versions included. Separate record facts, your inference, secondary matches and open gaps.

Done when: another person could rerun the query from the log.

## Gotchas

- An untagged, unquoted PubMed phrase is expanded automatically; quoting it switches that off and changes counts a lot.
- A successful response can carry an error message in the body.
- Zero results often means a wrong field name or an outdated endpoint, not an absence.
- Recently published or filed material is under-indexed or not yet public: absence is not novelty.
- A database association score is not a clinical interpretation; a patent record is not a legal conclusion.

## Quick Decision Checklist

- [ ] Current documentation checked for endpoint, fields and flags
- [ ] No key or sensitive data exposed
- [ ] Count reported equals count retrieved, or the gap is stated
- [ ] Query log complete with date and version
- [ ] Legal or clinical conclusions left to a professional

## Evidence

Read [references/sources.md](references/sources.md) when auditing where these rules came from.
