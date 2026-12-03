---
name: security-audit
description: "Read-only security review, threat modeling, and vulnerability triage across any stack: audit apps (especially AI-generated or vibe-coded) for the five common SaaS flaws (missing tenant/owner isolation, browser-only permissions, IDOR, leaked keys including git history, XSS/unhandled input), review PR diffs for missing controls, run design-time threat modeling (four questions, DFDs with trust boundaries, STRIDE mitigations and tests), triage scanner alerts/CVEs into evidence-backed verdicts separating severity from priority, or run an explicit opt-in full audit. Not for fixing client-side business rules (use never-trust-the-client), database exposure (use database-audit), login/OAuth design (use authn-authz-guard), or vetting untrusted third-party repos (use dependency-supply-chain). Use when asked for a pre-launch security review, PR security diff, design-time threat model, scanner/CVE triage, or an explicit full or pen-test style audit."
---

# Security audit (five flaws, threat modeling, triage)

One idea: **treat every claim as unverified until proven in real code or design boundaries; audit read-only against named flaw classes, model threats before building, and triage findings into evidence-backed verdicts that separate severity from priority.** An AI delivers an application that works and does not warn you which doors it left open; naming the classes and trying to disprove each candidate keeps reports factual. Read-only on the project: change no source file, run no migration, install nothing globally. The only writes are the report, its generator script and its isolated environment, in a report folder (default `docs/security-audit/`).

## Modes

| Mode | Go to | Read when |
|---|---|---|
| **Five-Class Code Audit** (default, read-only) | Step 0, Five Classes & Audit Rules below | Auditing an app (especially AI-generated/vibe-coded) pre-launch for tenant isolation, browser-only auth, IDOR, leaked keys, and XSS |
| **Diff Review** | [diff-review-mode.md](references/diff-review-mode.md) | Reviewing a pull request or local diff to hunt missing, widened, or removed security controls |
| **Threat Modeling (design-time)** | [mode-threat-modeling.md](references/mode-threat-modeling.md) | Designing or changing a service, endpoint, trust boundary, data class, or integration — draw DFDs with trust boundaries and run STRIDE into decisions and tests |
| **Vulnerability Triage (finding in, verdict out)** | [mode-vulnerability-triage.md](references/mode-vulnerability-triage.md) | Triaging a scanner alert, CVE, or security bug report — reproduce or reject adversarially, separate severity from priority, assign owner and SLA |
| **Full / End-to-End Audit** (opt-in only) | [full-audit-protocol.md](references/full-audit-protocol.md) | Only on an explicit full, end-to-end, or pen-test request (never by default; ask one clarifying question if ambiguous) |

## Step 0: detect the stack

Language, framework, ORM or query builder, auth mechanism, frontend, deploy files (Docker, CI, Helm, Terraform). Map each class below to that stack's equivalent. Say how in the report's method note. A class that does not apply (no frontend, no database exposed by API) is reported as **not applicable**, never forced into findings.

## The five classes

1. **Database without a lock (tenant or owner isolation).** Name the project's isolation mechanism first (row-level security, tenant middleware, manual `user_id` filter, ORM scope), then find where it is missing or holey. With row-level security, also check views, the table owner and policy-less tables ([references/tenant-isolation-and-rls-checks.md](references/tenant-isolation-and-rls-checks.md)). Look for listing, search, aggregate, report and export queries that do not filter by the authenticated user or their organization. For a database reachable through an API, its open port, policies and grants have their own checklist: `database-audit`.
2. **Permission decided in the browser.** Privileged operations (admin, settings, user management, writes) where the UI hides things by role (`isAdmin`, `canEdit`) but the server does not check the same privilege. Cross every front-end gate with its endpoint.
3. **IDOR.** Routes that fetch, change or delete an object by id (path, query or body) without checking it belongs to the caller. Sequential ids make it trivial: change 105 to 106 and the next person's data arrives, and it is easy to automate when no rate limit exists. Random ids are only defense in depth, never a substitute for the ownership check (OWASP). Walk **every** route handler, not a sample.
4. **Exposed keys.** API keys, tokens, passwords, signing secrets (JWT, webhooks), private keys and default credentials in source, config, compose files, charts, CI, scripts and docs. Watch public defaults that become real secrets when not overridden (`${VAR:-default}`) and the absence of a startup check that fails fast when a required secret is missing or still a default. Search **git history** (a deleted key is still there; revoke it, deleting is not enough) and the front-end bundle (every client variable is readable JavaScript).
5. **Unhandled input (XSS).** Front end: `innerHTML`, `dangerouslySetInnerHTML`, `v-html`, `[innerHTML]`, unsanitized markdown or HTML, user-controlled `href`/`src` (`javascript:`), `eval`, `new Function`. Back end: user input in e-mail HTML, templates or responses without escaping. Check whether a sanitization library exists and is applied where found. Also uploads with no type or content check and admin fields that accept raw HTML or script that then runs on every page. Treat everything the user types as hostile: validate, clean, limit.

## Audit rules

- Report only findings **verified in the real code**; no speculation. Each has file path, exact line(s), snippet, why it is exploitable and severity (critical, high, medium, low, informational).
- List file by file, line by line.
- Record what is **correct** too (e.g. "router X checks ownership in every handler"): it proves coverage and gives the strengths section.
- Note exploitability conditions (feature flags, insecure config required).
- Unverifiable item: write "not verified" and the reason.
- **Try to disprove each finding before reporting it.** Look for the validator, ownership check, framework default or off flag that would stop it; where evidence is missing, the finding is "not verified", not "likely". A reported finding names source, sink and the missing mitigation, each with `file:line`.
- **Candidate gate:** a finding names the lower-trust principal, the input they control, the intended control, the boundary crossed, the affected resource and an observable result; a missing best practice with no affected resource is a hardening note. If one decisive fact lives outside the code (proxy, provider setting, deployed policy), mark it "needs validation" with that fact named and give it no severity.
- **Severity anchors:** critical = unauthenticated code execution, full data-store access or arbitrary account takeover; high = an explicit control fully defeated for a consequential action (auth bypass, cross-tenant read or write, stored script hitting other users); medium = real violation, narrow blast radius or uncommon preconditions; low = non-secret disclosure. Cannot state the concrete damage: rate it lower.
- Judge reachability, impact and existing defenses as separate questions; the severity and verdict tally follows a fixed rule, not an overall impression: lenses and tally in Vulnerability Triage mode ([mode-vulnerability-triage.md](references/mode-vulnerability-triage.md)) and [adversarial-verification-and-tally.md](references/adversarial-verification-and-tally.md).

## Deliverable

A report and ready-to-paste issue drafts (each with checkable acceptance criteria), in the language of the project's team; format in [references/report-and-issues.md](references/report-and-issues.md). Fixes follow `never-trust-the-client` (rules, secrets, policies, ownership, input); to sequence them against other concerns use `fundamentals-audit`.

## Add-ons (only when in scope, same read-only rules)

- **Agent surfaces** (hooks, tool servers, permissions, instruction files, secrets) and controls that exist only in a prompt: [references/agent-surfaces-and-code-level-validation.md](references/agent-surfaces-and-code-level-validation.md).
- **Passive perimeter** (headers, edge cache, exposed files, disclosure), with the explicit list of what it does not prove: [references/passive-perimeter-audit.md](references/passive-perimeter-audit.md).
- **Cloud infrastructure files:** [references/cloud-infrastructure-checklist.md](references/cloud-infrastructure-checklist.md).
- **Full audit** (only on an explicit full, end-to-end or pen-test request; loading this skill does not authorize it, and an ambiguous request gets one question first): sandbox rules for running target code, coverage ledger and profiles, independent verification, budget reserves, terminal states: [references/full-audit-protocol.md](references/full-audit-protocol.md). Heavyweight and optional; the default stays this cheap read-only review.

## Full-audit map (only after an explicit full-audit request, never by default)

Start with the protocol, then load only the row that matches the phase or target. Everything here stays inside the read-only and sandbox rules of the protocol.

| Situation | Reference | Read when |
|---|---|---|
| Any full audit | [full-audit-protocol.md](references/full-audit-protocol.md) | first: mode choice, sandbox rules, candidate gate, verdicts, severity, profiles, budget, terminal states and the literal `incomplete_reason` strings |
| Mapping the target, seeding the coverage ledger, reading prior runs | [recon-and-coverage-units.md](references/recon-and-coverage-units.md) | before any hunter runs: recon briefs, prior-run rules, ledger unit shape and canonical ids |
| Assigning hunters, briefing them, running critic waves | [hunting-waves-and-critics.md](references/hunting-waves-and-critics.md) | when delegating units: agent roles (`research` vs `general`), prompt order, hunting method, result JSON, critic loop |
| Choosing what to hunt | [attack-classes-catalog.md](references/attack-classes-catalog.md) | when selecting classes; its routing table picks the domain companion |
| Verifying candidates, writing `findings.json`, writing the report | [validation-and-reporting-contract.md](references/validation-and-reporting-contract.md) | after hunting: verifier brief, record fields per verdict, validators, three report files |
| Checking the two JSON files | `scripts/validate-findings.cjs`, `scripts/validate-coverage-ledger.cjs`, `scripts/report-schema.json` | before the report; format only, proves no vulnerability; Cloudflare MIT notice in `scripts/LICENSE-cloudflare.txt` |

Domain companions, chosen at recon by what the target is (add each one whose boundary is visible; several may apply):

| Target has | Reference |
|---|---|
| Model, RAG, agent loop, MCP, prompt assembly | [domain-ai-and-llm.md](references/domain-ai-and-llm.md) |
| Browser code, extension, webview, service worker, storage, CORS, WebSocket | [domain-client-side.md](references/domain-client-side.md) |
| IAM, IaC, containers, Kubernetes, mesh, serverless, edge, ingress | [domain-cloud-and-deployment.md](references/domain-cloud-and-deployment.md) |
| Multi-tenant data, caches, search, export, backup, migration, deletion | [domain-data-isolation-and-lifecycle.md](references/domain-data-isolation-and-lifecycle.md) |
| Desktop or mobile app, deep links, local IPC, privileged helper | [domain-desktop-mobile-and-local-ipc.md](references/domain-desktop-mobile-and-local-ipc.md) |
| C, C++, `unsafe` Rust, FFI, parsers, kernel, loaders, JIT | [domain-memory-safety-and-binary.md](references/domain-memory-safety-and-binary.md) |
| gRPC, GraphQL transport, brokers, queues, webhooks, custom protocols | [domain-protocols-rpc-and-messaging.md](references/domain-protocols-rpc-and-messaging.md) |
| Shared CPU, memory, workers, queues, quotas or paid-API spend reachable by untrusted work | [domain-resource-exhaustion-and-availability.md](references/domain-resource-exhaustion-and-availability.md) |
| Dependencies, CI, signing, release, updates, plugins | [domain-supply-chain-and-release.md](references/domain-supply-chain-and-release.md) |
| HTTP parsing or caching, sessions, CSRF, JWT, OAuth, SAML, MFA, passkeys, API keys, mTLS | [domain-web-protocol-and-auth.md](references/domain-web-protocol-and-auth.md) |

Done means: no critical or high finding without an issue or advisory, no live secret left unrotated, and the report states what was not covered. Common false positives to discard first: [cross-class false positives](references/five-classes-attack-and-detection-patterns.md). A confirmed leaked secret triggers the response and sweep in the [secrets reference](references/secrets-in-git-history-and-rotation.md).

## Free tools to add

| Tool | Finds |
|---|---|
| OWASP ZAP | dynamic scan of the running web application for common flaws |
| Gitleaks | keys and passwords across the whole git history (`gitleaks git`; `detect` in older versions); feature-complete, security patches only, successor named in its README |
| Bandit | Python code flaws |
| OpenGrep (fork of Semgrep, Semgrep-rule compatible) | pattern-based static analysis across languages |

Tool output feeds the audit; it does not replace the five-class review. Run tools read-only and keep raw reports out of version control.

## Diff review mode (a pull request or local diff)

When the target is a change, not the whole repository, ask whether the diff introduces, widens or removes a security control, and hunt the check that is **missing**; risk classification, checks and output shape: [references/diff-review-mode.md](references/diff-review-mode.md). Rating and routing a finding: Vulnerability Triage mode ([mode-vulnerability-triage.md](references/mode-vulnerability-triage.md)); a design-level change: Threat Modeling mode ([mode-threat-modeling.md](references/mode-threat-modeling.md)); style and correctness: `code-review`.

## Quick Decision Checklist

- [ ] Have I detected the stack first and marked classes that do not apply as not applicable?
- [ ] Is this read-only on the project, with writes limited to the report folder?
- [ ] Do I cover all five classes, not a generic "find vulnerabilities" pass?
- [ ] Did I walk every route handler for ownership checks rather than a sample?
- [ ] Does the server re-check every permission that the front end hides?
- [ ] Did I search git history and the front-end bundle for keys, and require revocation?
- [ ] Is each finding verified in real code with file, lines, snippet and severity, did I try to disprove it first, and are unverifiable items marked "not verified"?
- [ ] Did I also record what is correct, and was the whole report read, not just the summary?
- [ ] Before deploy: every listing filters by user or tenant, every user input is sanitized before becoming HTML, and findings became issues (hardening) or a private advisory (exploitable)?

## Deep references

- [Threat modeling](references/mode-threat-modeling.md) — read before or around design changes (new service, endpoint, trust boundary, data class, or third-party integration) for DFDs, trust boundaries, STRIDE enumeration, and mitigation decisions.
- [Vulnerability triage](references/mode-vulnerability-triage.md) — read when triaging a scanner alert, CVE, or bug report to normalize intake, reproduce or reject adversarially, separate severity from priority, and output a verdict record.
- [Sources](references/sources.md) — origin of the five-class list, retrieved statuses, reading limits and claims not adopted.
- [Report and issues](references/report-and-issues.md) — read when writing the report and the issue drafts.
- [Trigger evals](references/trigger-evals.md) — read when tuning the description.
- [Five classes: attack and detection patterns](references/five-classes-attack-and-detection-patterns.md) — how each class shows up in generated code, how to verify it, false positives.
- [Tenant isolation and RLS checks](references/tenant-isolation-and-rls-checks.md) — read when auditing row-level security or tenant filters.
- [Secrets in git history and rotation](references/secrets-in-git-history-and-rotation.md) — read when scanning history and triaging leaked keys.
- [XSS and output encoding checks](references/xss-and-output-encoding-checks.md) — read when tracing sinks, uploads and admin HTML fields.
- [Agent surfaces and code-level validation](references/agent-surfaces-and-code-level-validation.md) — read when the target is or hosts an AI agent.
- [Passive perimeter audit](references/passive-perimeter-audit.md) — read when asked what the site exposes from outside.
- [Cloud infrastructure checklist](references/cloud-infrastructure-checklist.md) — read when the repo has Terraform, Helm, compose or CI files.
- [Full-audit protocol](references/full-audit-protocol.md) — read only on an explicit full-audit request: execution safety, candidate gate, severity anchors, ledger and profiles, verification, budget, terminal states.
- Full-audit companions (read only inside a full audit, per the map above): [recon and coverage units](references/recon-and-coverage-units.md), [hunting waves and critics](references/hunting-waves-and-critics.md), [attack-class catalog](references/attack-classes-catalog.md), [validation and reporting contract](references/validation-and-reporting-contract.md), and the ten `references/domain-*.md` files.
- [Diff review mode](references/diff-review-mode.md) — read when reviewing a pull request or diff: risk classification, absent-control hunting, OWASP-derived checks, introduced vs pre-existing findings.
- [references/dfd-and-trust-boundaries.md](references/dfd-and-trust-boundaries.md) — read when you need DFD and Trust Boundaries.
- [references/disclosure-routing-and-identifiers.md](references/disclosure-routing-and-identifiers.md) — read when you need Disclosure, Routing and Identifiers.
- [references/exploitability-reachability-and-signals.md](references/exploitability-reachability-and-signals.md) — read when you need Exploitability, Reachability and External Signals.
- [references/rating-mitigation-and-validation.md](references/rating-mitigation-and-validation.md) — read when you need Rating, Mitigation and Validation.
- [references/reproduce-or-reject-and-verdicts.md](references/reproduce-or-reject-and-verdicts.md) — read when you need Reproduce or Reject, and Verdicts.
- [references/severity-vs-priority-cvss-ssvc-owasp.md](references/severity-vs-priority-cvss-ssvc-owasp.md) — read when you need Severity vs Priority: CVSS, SSVC, OWASP Risk Rating.
- [references/stride-and-privacy-threat-enumeration.md](references/stride-and-privacy-threat-enumeration.md) — read when you need STRIDE and Privacy Threat Enumeration.
