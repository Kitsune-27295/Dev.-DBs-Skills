# Sources

Rules were restated, not copied. Web and live checks dated 2026-12-28.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/scientific-db-pubmed-database/SKILL.md` | field tags, MeSH advice, E-utilities flow, search log | MIT |
| `upstream/ecc/skills/scientific-db-uspto-database/SKILL.md` | service choice, secrets, assignment and file-wrapper method, fact/inference split; its PatentSearch example was dropped (service paused) | MIT |
| `upstream/ecc/skills/scientific-pkg-gget/SKILL.md` | modules, environment isolation, reproducibility log | MIT |

Checked: E-utilities (queries, paging limit, rate header, efetch format, run live); gget release notes and docs
(search, setup, blast, cosmic); USPTO notice on the PatentsView migration, ODP account and API key pages (search
summaries) and TSDR bulk download material. 35 U.S.C. 122(b) is from general knowledge, not fetched.

## Executed 2026-12-29

`esearch` snippet against live PubMed; the three gget commands on gget 0.30.9 with and without the `search` extra
(`python:3.13-slim`). Not run: USPTO APIs (account and ID verification), BLAST, COSMIC.
