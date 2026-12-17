# Fundamentals Audit, Security Audit & Auxiliaries (Consolidated from `a13b0d2`)

## 1. Read-Only Fundamentals Audit

Procedure (pre-run safety rules, fix run order, the five audit steps, `AUDIT.md`, optional lenses): [fundamentals-audit-method.md](fundamentals-audit-method.md). The 14 file-provable shipping basics and the stale-agent-file doctor: [project-foundations-checklist.md](project-foundations-checklist.md). Failure shapes to pattern-match: [common-failure-scenarios.md](common-failure-scenarios.md). The database has its own audit: `database-audit`.

## 2. Security Audit, Threat Modeling & Triage (`interrogate`)

Read-only SaaS quick-check. The per-class checklists (tenant isolation, browser-only permissions, object-id authorization, injection and unsafe sinks) are in `security-attack-classes.md`, and the rule for what counts as a finding (a source, a sink and the missing mitigation at `file:line`) is in `security-audit-method.md`. What those do not cover:
- **Exposed Keys:** source, compose, CI, defaults (`${VAR:-default}`), and git history (revoke leaked keys; deleting is insufficient).

- **Threat Modeling (design-time):** Draw DFDs with trust boundaries and map STRIDE mitigations to tests (the audit-steering threat-model file is a different thing: `security-audit-method.md` section 4).
- **Vulnerability Triage:** Adversarially verify CVEs/alerts, separating severity (CVSS/blast radius) from exploitability/priority.
- **Source-reading security audit or diff review (read when asked to audit a codebase or review a change for vulnerabilities):** procedure, admissibility rules, verdicts and delegation limits are in `security-audit-method.md`; the per-domain attack-class checklists are in `security-attack-classes.md`.
- **Supply Chain (`interrogate` (`references/fundamentals-and-security-audit.md`)):** Vet untrusted repos/packages/MCP servers for install hooks, outbound calls, and license/CVEs before running.
