# Fundamentals Audit, Security Audit & Auxiliaries (Consolidated from `a13b0d2`)

## 1. Read-Only Fundamentals Audit (`fundamentals-audit`)

Change no project file, run no migration, install nothing. Write `AUDIT.md` ranking the top 5 risks and naming the first fix skill.

### Pre-Run Safety Rules & Fix Run Order
1. Separate branch; never edit main directly.
2. Show plan first; human reviews every new migration before execution; one process per codebase area at a time.
3. Never delete, skip, or loosen a test to get green (`tdd`).
4. **Fix Run Order:** `integration-tests` (lock real behavior against non-prod DB) -> `never-trust-the-client` (server-side enforcement, secret isolation) -> `write-integrity-fix` (transactions, races, idempotency) -> `layered-refactor` (extract UI/domain/data layers cleanly after tests pass). Paired with `database-audit` when the app owns a DB.

### Four Audit Steps
1. **Integration tests:** Separate test DB? Route-level tests over critical flows (signup, login, checkout, webhooks) vs mock-only gaps?
2. **Client trust (`never-trust-the-client`):** Prices, discounts, roles, plan limits enforced server-side? Zero secrets in `NEXT_PUBLIC_`/`VITE_`/`EXPO_PUBLIC_` client bundles?
3. **Races and idempotency:** run the checks of `principle-make-operations-idempotent` (`references/write-integrity-and-ops-safety.md`): read-decide-write on limited resources, webhook signatures and processed event ids, idempotency keys.
4. **Separation of responsibilities (`layered-refactor`):** Split mixed UI + business rules + DB access files only after characterization/integration tests protect behavior.

Also check the **14 Project-Foundations Shipping Basics**: CI runs tests, secrets out of repo, dependency/supply-chain scanning (`dependency-supply-chain`), reversible migrations, 404/error handling, error tracking, and up-to-date agent context files.

## 2. Security Audit, Threat Modeling & Triage (`security-audit`)

Read-only SaaS quick-check. The per-class checklists (tenant isolation, browser-only permissions, object-id authorization, injection and unsafe sinks) are in `security-attack-classes.md`, and the rule for what counts as a finding (a source, a sink and the missing mitigation at `file:line`) is in `security-audit-method.md`. What those do not cover:
- **Exposed Keys:** source, compose, CI, defaults (`${VAR:-default}`), and git history (revoke leaked keys; deleting is insufficient).

- **Threat Modeling (design-time):** Draw DFDs with trust boundaries and map STRIDE mitigations to tests (the audit-steering threat-model file is a different thing: `security-audit-method.md` section 4).
- **Vulnerability Triage:** Adversarially verify CVEs/alerts, separating severity (CVSS/blast radius) from exploitability/priority.
- **Source-reading security audit or diff review (read when asked to audit a codebase or review a change for vulnerabilities):** procedure, admissibility rules, verdicts and delegation limits are in `security-audit-method.md`; the per-domain attack-class checklists are in `security-attack-classes.md`.
- **Supply Chain (`dependency-supply-chain`):** Vet untrusted repos/packages/MCP servers for install hooks, outbound calls, and license/CVEs before running.
