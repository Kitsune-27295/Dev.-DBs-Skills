# Sources

Rules were restated, not copied. Web checks dated 2026-12-28.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/healthcare-cdss-patterns/SKILL.md` | pure engine, severity, both-direction tests; fail-open results, single/daily mix and AVPU omission corrected | MIT |
| `upstream/ecc/skills/healthcare-emr-patterns/SKILL.md` | alerts, overrides, signed records and addenda | MIT |
| `upstream/ecc/skills/healthcare-eval-harness/SKILL.md` | gate suites and thresholds; zero-test and suite-error handling rewritten | MIT |
| `upstream/ecc/skills/healthcare-phi-compliance/SKILL.md` | classification, row security, audit, leak paths; DISHA statement corrected | MIT |
| `upstream/ecc/skills/hipaa-compliance/SKILL.md` | business associate gate, minimum necessary | MIT |

Checked: 45 CFR 164.404, 164.408, 164.502, 164.514; HHS cloud FAQ and Security Rule status (search summaries);
PostgreSQL row security documentation; RCP NEWS2 report (text extracted); FDA CDS guidance revision (search
summaries); Jest 30 upgrade guide. GDPR articles, DPDP, 6-year retention and EU MDR classification are from general
knowledge, not fetched.

## Executed 2026-12-29

`gate.mjs` against Jest 30 (Playwright image v1.66.1-noble): pass, failure, skip, todo and load error gave the
expected exit codes. Not run: clinical systems.
