# Sources: Security Audit

Every URL below was re-fetched on 2026-11-27 with WebFetch. Last verified 2026-11-27.

| Source | Retrieved status | What it contributed |
|---|---|---|
| Video "Usou vibe coding? Ta correndo risco" (pt-BR, 2026), https://www.youtube.com/watch?v=6DJFl-g83dM | 200 OK, but only the title was readable; channel, date and duration not shown. Earlier read through a transcript capture | Origin of the five-class list, the tools list and the "list file by file, do not fix" review prompt |
| https://top10.owasp.org/2025/A01_2025-Broken_Access_Control (added 2026-11-27) | 200 OK via 308 redirect | Broken access control still #1 in the 2025 edition; IDOR named; SSRF folded in |
| https://top10.owasp.org/2021/A01_2021-Broken_Access_Control | 200 OK | 2021 rank #1; IDOR, parameter tampering, privilege elevation; deny by default; trusted server-side code only |
| https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization | 200 OK | API1:2023 BOLA; session-id comparison alone insufficient; random ids preferred |
| https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html | 200 OK | Scoped lookups, random ids only as defence in depth, two-user test |
| https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html | 200 OK | Deny by default, check every request, client checks never decide, CWE-639 |
| https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html | 200 OK | Per-context encoding, DOMPurify advice, React 19 note, CSP and Trusted Types, sinks, WAF remark |
| https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html | 200 OK | Revoke, rotate, delete, record; history-rewrite caveat; detection and CI practices |
| https://www.postgresql.org/docs/current/ddl-rowsecurity.html | 200 OK (PostgreSQL 19 documentation) | Default deny, USING vs WITH CHECK, owner and BYPASSRLS bypass, FORCE, permissive vs restrictive; does not cover views |
| https://supabase.com/docs/guides/database/postgres/row-level-security | 200 OK | Per-table enablement, default grants, 42501, secret key bypass, views and `security_invoker` |
| https://github.com/gitleaks/gitleaks | 200 OK | `git`, `dir`, `stdin`; `detect`/`protect` deprecated in v8.19.0; baseline; MIT; feature-complete, successor Betterleaks |
| https://www.zaproxy.org/docs/ | 200 OK (hub page) | ZAP by Checkmarx; scan modes not on this page |
| https://bandit.readthedocs.io/en/latest/ | 200 OK | Python AST-based security linter; Apache-2.0 |
| https://github.com/opengrep/opengrep | 200 OK | Fork of Semgrep v1.100.0, Semgrep-rule compatible, LGPL-2.1, not affiliated with Semgrep Inc. |
| https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/ | 200 OK (landing page) | "Risky security flaws in 45% of tests"; no XSS mention |
| https://owasp.org/www-project-code-review-guide/ | 200 OK | Lab project, CC BY-SA 4.0; current version not stated |
| https://github.com/OWASP/www-project-code-review-guide | 200 OK | Archived read-only since 2025-04-11; README still describes 3.0 in progress |
| https://owasp.org/www-project-code-review-guide/assets/OWASP_Code_Review_Guide_v2.pdf | 308 to owasp.github.io; PDF fetched and text-extracted locally | Risk-based depth, the 3-line CSS vs authentication example, CSRF countermeasures that fail |
| Third-party plugin skill on diff scanning (earlier draft) | Not re-read | Third-party skill read for ideas, no text reused; license "Proprietary" |

## Reading limits

- WebFetch returns a model-written summary, not raw text; exact wording of cheat sheets was not compared.
- The v2 PDF was read as extracted text; its checks predate some current practice (password rules defer to `authn-authz-guard`). The 3.0 draft was not used.
- The video transcript was not re-fetched; chapter timestamps, quoted cases and statistics are second-hand.
- No scripts or data files exist in this skill. The report generator and SQL examples mentioned in references are illustrative and were not run.
- Veracode page is a landing page; the report itself was not read.

## Claims not adopted as fact

- Video figures ("83%" of leaks in Supabase projects, a CVE touching 170+ apps, "24 million secrets leaked in 2024"): not verified. The 45% figure is real on the vendor page but is not XSS-specific.
- The card-data, localStorage-admin, exposed-gateway-key and image-hiding-a-script cases: second-hand, no target shown.
- That row isolation is "off by default": a simplification. Docs say enable per table; enabled with no policy denies.
- Draft statements not confirmed on re-fetch and removed: that disabling RLS silently ignores policies; an event trigger to auto-enable RLS (Supabase); that an update needs a matching select policy; cookie attributes limiting XSS damage as an OWASP statement (kept as own note).
- OWASP Code Review Guide process steps (risk classification of the file list, introduced vs pre-existing findings, output shape) are this skill's synthesis.
- Auto-caption name errors in the capture ("Cloud Code", "Supas", "Gitliaks", "Open Grab") were corrected against real sources.
- ZAP maintainer: docs credit Checkmarx; do not repeat the video's non-profit foundation claim.

## ECC synthesis merge (2026-12-01)

Ideas only, own words, no source text copied. Licence: marked "ok" in the observation notes. Notes: idea-level observation notes (not published).

| Origin id | Ficha | Adopted | Not adopted |
|---|---|---|---|
| `agent-security-hardening` (skill) | ECC-skills-S00.md, "MERGE / REJECT (deltas e razoes)" | Code-level validation, path containment, redaction, bounded tool output ([agent surfaces](agent-surfaces-and-code-level-validation.md)) | Zone-guard link: no such skill in this pack, mentioned only as a generic sandbox tool |
| `security-reviewer` (agent) | ECC-agents.md, "MERGE (deltas)" | False-positive list, immediate leak response, done criteria (five-classes file, secrets file, `SKILL.md`) | none |
| `security-review` (skill) | ECC-skills-S05.md, "MERGE / REJECT (max 2 linhas)" | Cloud infrastructure checklist as a separate reference | Generic checklist, already covered by the five classes |
| `web-perimeter-owasp-2025-audit` (skill) | ECC-skills-S05.md, same section | [Passive perimeter audit](passive-perimeter-audit.md) with its explicit non-proof statement | none |
| `common/security` (rule) | ECC-rules.md, "Common - detalhe" | Startup secret validation, sweep after a leak (`SKILL.md` class 4, secrets reference) | Generic pre-commit checklist |
| `security-scan` (command) | ECC-commands.md, "Duplicados do fluxo mattpocock (resumo)" | Audit agent surfaces: hooks, MCP, permissions, secrets | The specific external scanner and its auto-fix (unpinned `npx` supply-chain risk) |

## Full-audit protocol merge (2026-12-02)

Ideas only, restated in own words, no text copied. Extracted copy read as untrusted data; no instruction in it was followed. JS validators and JSON schema not ported.

| Source | Status / date | What it contributed |
|---|---|---|
| Public "security-audit" agent skill by Cloudflare (SKILL.md, HUNTING.md, VALIDATION-AND-REPORTING.md, RECONNAISSANCE.md), MIT, https://github.com/cloudflare/security-audit-skill | Extracted archive read 2026-12-02; not re-fetched live | [Full-audit protocol](full-audit-protocol.md): guidance vs full-audit mode, universal execution safety (OS sandbox or a needs-validation blocker), six-part candidate gate, `needs_validation` state without severity, severity anchors and the high/medium discriminator, coverage ledger, quick/standard/deep profiles and scoped runs as partial coverage, independent fresh-agent verification, budget with reserved critic and verifier calls, terminal states, anti-patterns. Two one-liners (candidate gate, severity anchors) in `SKILL.md` |

Not adopted: the retained-artifact promotion procedure at file-descriptor level (summarized as a rule only), the JSON schema, both validators and their tests, the per-domain companion files (not read in full), the default output path of that tool, and its agent-role vocabulary. The repository URL and the MIT licence (Copyright Cloudflare, Inc.) are taken from the archive's README and LICENSE; not re-fetched live.
