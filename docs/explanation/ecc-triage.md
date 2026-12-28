# ECC triage: every skill, read in full

Date: 2026-12-28. All 293 skills of `upstream/ecc/skills` were read, with their bundled files, and judged against the
16 skills in `skills/`. What was integrated and why is in the [integration matrix](integration-matrix.md).

Verdicts: **ENRICH** (26) one mechanism added to the named skill; **COVERED** (58) the catalog already says it;
**OUT** (209) domain, stack, vendor or ECC-specific; **NEW** (0) would need a new skill.

Each verdict is one reader's judgment. Bundled scripts were read, not run.

| ECC skill | Verdict | Target | Mechanism or reason |
|---|---|---|---|
| accessibility | COVERED | verifying-work | Keyboard, names, focus and audit limits are in web-ui-and-web-performance.md; the rest is standard WCAG and per-platform API mapping a capable model knows. |
| agent-architecture-audit | COVERED | ai-evals | Same 12-layer audit, patterns, code-first fix order and severity already in references/agent-stack-layer-audit.md. |
| agent-eval | COVERED | ai-evals | Repeated runs, deterministic judge first, pinned versions and isolated worktrees are in ai-evals and delegating-work/comparing-candidates; the rest is one CLI tool |
| agent-harness-construction | COVERED | skill-creation-workflow | Tool output/error contract already in references/scripts-for-agents.md (structured output, errors say what to try, bounded); rest is generic advice. |
| agent-introspection-debugging | COVERED | principle-fix-root-causes | Capture state, test one hypothesis, smallest reversible step, stop blind retries: already in fix-root-causes and poteto-mode (long-runs, premise check). |
| agent-payment-x402 | ENRICH | engineering-principles | x402 is vendor-specific, but add fail-closed guard: a limit/permission check that errors, is unreachable, returns a bad shape or compares NaN/Infinity must deny. Catalog has no fail-closed rule (failure-handling.md). |
| agent-self-evaluation | COVERED | verifying-work | 5-axis self score is self-review with keyword heuristics; evidence per claim and fresh-context review are in verifying-work and reviewing-changes. |
| agent-sort | OUT | - | ECC-specific install triage (DAILY vs LIBRARY buckets for ECC components) |
| agentic-engineering | COVERED | delegating-work | Model by role, verifiable units, eval baseline and re-run already in delegating-work, writing-plans, ai-evals. |
| agentic-os | OUT | - | Claude Code-specific "OS" layout (kernel file, agent folder, cron daemons); generic parts already in delegating-work and agent-rules-authoring. |
| ai-first-engineering | COVERED | reviewing-changes | Review for regressions, security, data integrity, failure handling and rollout is in reviewing-changes; rest is generic team advice. |
| ai-regression-testing | COVERED | test-driven-development | Red-first regression test, fresh-context review and naming what a stand-in did not exercise (verifying-work) cover the mock/real parity lesson; code is Next.js/Vitest |
| android-clean-architecture | OUT | - | Android/KMP layering patterns |
| angular-developer | OUT | - | Angular framework guidance (SKILL.md plus 35 references). |
| api-connector-builder | COVERED | engineering-principles | Reuse ladder rung 2 and writing-plans 'follow the codebase's patterns' already cover matching the in-repo integration. |
| api-design | OUT | - | Generic REST conventions (naming, status codes, pagination, versioning) a capable model knows; contract discipline already in designing-changes records-contracts-criteria. |
| architecture-decision-records | COVERED | designing-changes | records-contracts-criteria.md has when to record, fields, statuses, supersede-not-rewrite, ask before creating the folder. |
| article-writing | COVERED | technical-writing | Concrete-first, no filler, facts backed by sources are covered; brand-voice matching is content marketing. |
| automation-audit-ops | COVERED | verifying-work | 'Configured is not working' and proof per claim are verifying-work steps 1-2; the inventory/keep-merge-cut frame is ECC operator workflow |
| autonomous-agent-harness | ENRICH | engineering-principles | reuse-and-seams: before adding/running a new package (npx -y included), verify exact name, publisher and version exist; a guessed name runs whatever is later published there. |
| autonomous-loops | ENRICH | poteto-mode | long-runs.md 'Loop until the predicate holds' has no hard cap: before an unattended loop set max iterations, wall clock and spend, and stop on whichever comes first. |
| backend-patterns | OUT | - | Node/Next.js/Supabase recipes; retry, N+1 and shared rate-limit state are already in engineering-principles and reviewing-changes references |
| benchmark | COVERED | verifying-work | trusting-a-number.md and web-ui-and-web-performance.md cover baseline, repeated runs, percentiles and CWV with more rigor. |
| benchmark-methodology | OUT | - | Business domain: competitor scoring rubric for marketing/positioning work. |
| benchmark-optimization-loop | ENRICH | verifying-work | trusting-a-number climbing section: before the loop fix a ceiling (max variants, time, spend, data touched), not only a minimum of attempts; keep a holdout or replay check against overfitting the frozen metric. |
| blender-motion-state-inspection | OUT | - | Blender product-specific inspection procedure |
| blueprint | COVERED | writing-plans | One-PR steps, cold-start briefs, dependency order, per-step check and adversarial review are in writing-plans, designing-changes, delegating-work and executing-plans. |
| brand-discovery | OUT | - | Business domain: resumable brand identity interview. |
| brand-voice | OUT | - | Marketing voice profiling for one author's social content; matching project style is already in technical-writing. |
| browser-qa | ENRICH | verifying-work | proving-an-app: drive production read-only by default; mutating journeys (pay, delete, bulk) only on non-production with opt-in and test accounts; redact secrets/PII in captures before saving. |
| bun-runtime | OUT | - | Runtime/vendor specific (Bun). |
| canary-watch | COVERED | verifying-work | Console, failed requests, vitals against baseline and real-surface checks are in verifying-work web-ui reference; deploy watching and its thresholds are product tooling. |
| carrier-relationship-management | OUT | - | Business domain: freight carrier management. |
| cisco-ios-patterns | OUT | - | Vendor specific: Cisco IOS review and change-window commands. |
| ck | COVERED | poteto-mode | Resume, save and decision state covered by poteto-mode long-runs and handoff-note; the rest is one product's Node commands and hook. |
| claude-devfleet | OUT | - | Third-party product (DevFleet MCP server) usage. |
| click-path-audit | ENRICH | principle-fix-root-causes | Control does nothing though each call works: list what each shared-state action sets AND resets, trace handler calls/effects in order, check a later one undoes an earlier one, compare final state with the label. |
| clickhouse-io | OUT | - | ClickHouse vendor patterns |
| code-tour | OUT | - | CodeTour .tour file format; explaining code is owned by poteto-mode understanding-code.md. |
| codebase-onboarding | COVERED | poteto-mode | Trace entry to effect, trust code over config, flag unknowns (understanding-code.md); generating CLAUDE.md is agent-rules-authoring. |
| codehealth-mcp | OUT | - | Vendor MCP (CodeScene). Its generic parts (baseline before edit, never invent results of an unavailable check) are in verifying-work. |
| coding-standards | OUT | - | Generic naming/KISS/DRY plus TypeScript/React/Next examples; nothing a capable model misses. |
| competitive-platform-analysis | OUT | - | Creative-agency competitor scoping: business domain. |
| competitive-report-structure | OUT | - | Business/marketing competitive report. |
| compose-multiplatform-patterns | OUT | - | Kotlin Compose framework patterns. |
| config-gc | COVERED | skill-creation-workflow | Retirement, stocktake and redundancy live there (and agent-rules-authoring audit); confirm-before-delete is in shipping-changes and poteto-mode. The rest is Claude Code housekeeping. |
| configure-ecc | OUT | - | ECC installer wizard: product specific. |
| connections-optimizer | OUT | - | X/LinkedIn network pruning and outreach; business domain. |
| content-engine | OUT | - | Social media content production: business domain; generic anti-slop advice already in technical-writing. |
| content-hash-cache-pattern | OUT | - | Generic Python caching pattern; a capable model knows content-hash keys and corruption-as-miss. |
| context-budget | OUT | - | Claude Code specific token audit of agents, skills, MCP and rules; rule budgets and skill listing budget already in agent-rules-authoring and skill-creation-workflow. |
| continuous-agent-loop | COVERED | poteto-mode | Thin index of loop types and recovery (freeze, narrow scope, replay with criteria); long-runs and the retry limits cover it. |
| continuous-learning | COVERED | skill-creation-workflow | Deprecated v1 Stop-hook extractor; learned-skill gate, absorb-before-add and redaction are in stocktake-and-learned-skills.md. |
| continuous-learning-v2 | ENRICH | delegating-work | agent-cli-subprocess: consume/archive a worker's only input only after exit 0 AND an explicit completion marker; a CLI spawned from a hook must disable that hook in the child or it loops. |
| contract-first | COVERED | designing-changes | records-contracts-criteria.md 'A boundary with two sides' has the single artifact, consumer-first, change artifact first, verify real serialized paths, string ids. |
| cost-aware-llm-pipeline | OUT | - | LLM vendor pricing and routing code; transient-only bounded retry is in engineering-principles failure handling. |
| cost-tracking | OUT | - | Reads ECC's own cost-tracker JSONL (cumulative snapshot per session); product specific. |
| council | COVERED | delegating-work | Fresh independent voices without the coordinator's answer, criteria before output, dissent reported: delegating-work and comparing-candidates. |
| council-multi-model | ENRICH | delegating-work | Sending a diff or draft to another vendor's model is data egress: name the recipient, get consent, redact; label same vs cross provider; if it fails report review absent, no silent substitute. |
| counterparty-channel-discipline | OUT | - | Product-specific messaging-agent policy (channels, mentions, audiences). |
| cpp-coding-standards | OUT | - | C++ language standards. |
| cpp-testing | OUT | - | C++ GoogleTest/CTest tooling; test principles already in test-driven-development. |
| crosspost | OUT | - | Social content distribution (marketing domain). |
| csharp-testing | OUT | - | Language specific: xUnit/.NET testing patterns; generic test advice owned by test-driven-development. |
| customer-billing-ops | OUT | - | Business domain: Stripe customer support operations. |
| customs-trade-compliance | OUT | - | Business domain (customs and trade law) |
| dart-flutter-patterns | OUT | - | Dart/Flutter language and framework patterns |
| dashboard-builder | OUT | - | Observability dashboards for Grafana/SigNoz; generic advice (start from operator questions, units, thresholds). |
| data-scraper-agent | OUT | - | Product recipe (Gemini, Notion, GitHub Actions scraper); free-tier and vendor specific. |
| data-throughput-accelerator | COVERED | verifying-work | Work-happened and limiter checks (trusting-a-number.md); resumable counted backfill in migrate-callers live-database-changes.md. |
| database-migrations | COVERED | principle-migrate-callers-then-delete-legacy-apis | live-database-changes already has way back, immutable migrations, schema/data split, locks, CONCURRENTLY, batched backfill and expand-contract; the rest is per-tool. |
| deep-research | COVERED | poteto-mode | outside-research.md covers untrusted sources, ranking, single-source labels, gaps and fact vs inference; rest is firecrawl/exa tool usage. |
| defi-amm-security | OUT | - | Solidity AMM security; domain specific. |
| delivery-gate | ENRICH | agent-rules-authoring | Blocking-hook design: block only on deterministic facts, heuristic text matches warn; a missing setup warns instead of blocking (else deadlock). Active skill says to use hooks and test them, not this. |
| deployment-patterns | OUT | - | Deployment, Docker and CI templates; deploying is outside the catalog. Compatibility and way back are covered by migrate-callers (expand, migrate, contract). |
| design-system | OUT | - | Visual design generation and scoring; web UI proof is in verifying-work web-ui reference. |
| dev-team | ENRICH | delegating-work | Brief: third-party or repo content pasted to a worker is labelled as data inside the brief (worker never saw your rules), bounded summary, secrets and directives dropped. |
| django-celery | OUT | - | Django/Celery framework; idempotency and retry rules already in engineering-principles. |
| django-patterns | OUT | - | Django/DRF framework patterns. |
| django-security | OUT | - | Django framework security configuration |
| django-tdd | OUT | - | Framework specific: pytest-django and DRF testing recipes. |
| django-verification | OUT | - | Django-specific command checklist; fresh-run evidence and diff review already in verifying-work and shipping-changes. |
| dmux-workflows | OUT | - | dmux tool usage; parallel-work rules already in delegating-work. |
| docker-patterns | OUT | - | Docker/Compose product patterns and an ECC installer harness; 'name what a stand-in did not exercise' is already in verifying-work. |
| documentation-lookup | ENRICH | designing-changes | external-api-lookup.md: strip keys, tokens, passwords and private data from any query or pasted error before sending it to a third-party docs or search service. Rest (versioned docs) is covered. |
| dotnet-patterns | OUT | - | C#/.NET patterns. |
| dynamic-workflow-mode | COVERED | poteto-mode | Done check, phase design, handoff and when to build a tool are in poteto-mode/long-runs and engineering-principles step 8; skill extraction in skill-creation-workflow. |
| e2e-testing | OUT | - | Playwright specific; condition waits and flaky tests are in principle-fix-root-causes waiting-on-conditions. |
| ecc-guide | OUT | - | Navigation and install guide for the ECC product. |
| ecc-recipes | OUT | - | Maps workflows to ECC slash-command families; product specific. |
| ecc-tools-cost-audit | ENRICH | reviewing-changes | Self-trigger loop: automation that pushes, opens PRs or comments must be probed for its own events re-entering the trigger (security-and-limits.md lists entry points, not this). |
| email-ops | OUT | - | Mailbox operations; send-proof and untrusted-input rules already in verifying-work and delegating-work. |
| energy-procurement | OUT | - | Business domain: energy procurement. |
| enterprise-agent-ops | OUT | - | Short generic ops checklist (least privilege, timeouts, rollback) with no mechanism beyond engineering-principles. |
| error-handling | COVERED | engineering-principles | failure-handling.md covers typed error contract, no silent catch, bounded jittered retries only on retriable errors (NOTICE already maps it). |
| esign-field-placement | OUT | - | E-signature UI automation. Its approval bound to document version is already stated in skill-frameworks.md; calibration is product specific. |
| eval-harness | COVERED | ai-evals | Capability vs regression evals, code/model/human graders, pass@k and pass^k, baseline and flaky-grader warnings are in ai-evals. |
| evm-token-decimals | OUT | - | EVM token decimals: chain/vendor specific. |
| exa-search | OUT | - | Vendor search MCP usage; untrusted-result rule is already covered by poteto-mode outside-research. |
| fal-ai-media | OUT | - | Vendor specific: fal.ai media generation. |
| fastapi-patterns | OUT | - | Framework specific (FastAPI). |
| finance-billing-ops | OUT | - | Billing/revenue business domain. |
| flox-environments | OUT | - | Vendor tool (Flox/Nix). |
| flutter-dart-code-review | OUT | - | Flutter/Dart review checklist |
| foundation-models-on-device | OUT | - | Apple FoundationModels API |
| frontend-a11y | OUT | - | React/Next accessibility patterns; accessibility checking is in verifying-work web-ui reference. |
| frontend-design-direction | OUT | - | Visual design taste guidance (tone, palette, anti-generic look); design domain, not delivery or quality mechanics. |
| frontend-patterns | OUT | - | Framework specific: React/Next.js component patterns. |
| frontend-slides | OUT | - | HTML slide-deck production (presets, CSS, PPTX extraction, PDF export); product/design domain |
| fsharp-testing | OUT | - | Language specific (F#). |
| gan-style-harness | COVERED | reviewing-changes | Separate evaluator that runs the real app, fresh re-review, plateau/cap: reviewing-changes break-by-running and poteto-mode long-runs. |
| gateguard | ENRICH | agent-rules-authoring | Deny hooks judge one call at a time: a denial does not roll back parallel siblings. Send dependent edits sequentially, re-read after denial; test hook on a batch. |
| generating-python-installer | OUT | - | Nuitka/Inno Setup Windows packaging; product specific. |
| git-workflow | COVERED | shipping-changes | Branch, PR text, landing and cleanup are there, with stricter gates than upstream; the rest is standard git reference the model knows. |
| github-ops | ENRICH | shipping-changes | Publishing a release: publish the exact archive that was tested, read back the registry digest, never move or reuse a tag/version; only a definite not-found proves a version unused (landing.md stops at merge) |
| golang-patterns | OUT | - | Go language idioms. |
| golang-testing | OUT | - | Go testing syntax; TDD and behavior tests are in test-driven-development. |
| google-workspace-ops | OUT | - | Vendor product workflow; inspect-before-edit is generic. |
| growth-log | OUT | - | Personal learning journal; dedupe-by-root-cause and class closing already live in fix-root-causes and skill stocktake. |
| healthcare-cdss-patterns | OUT | - | Clinical decision support (drug interactions, dosing, NEWS2); regulated business domain. |
| healthcare-emr-patterns | OUT | - | Clinical business domain (EMR workflows, drug interaction alerts). |
| healthcare-eval-harness | OUT | - | Healthcare deploy gate. Its 'zero tests found = fail' corroborates the fail-closed ENRICH listed under agent-payment-x402; per-check gates are in ai-evals. |
| healthcare-phi-compliance | OUT | - | Healthcare/regulatory domain with Supabase RLS; owner checks are already in reviewing-changes security-and-limits. |
| hermes-imports | OUT | - | Hermes-to-ECC import workflow; secret/PII scan before publishing is already in shipping-changes step 4 |
| hexagonal-architecture | ENRICH | test-driven-development | test-quality.md: when a boundary has several implementations (incl. an in-memory fake), run one shared contract suite against each so the fake cannot drift. Ports and strangler slices are covered. |
| hipaa-compliance | OUT | - | US healthcare regulation entrypoint; domain specific. |
| homelab-network-readiness | OUT | - | Home network domain (VLAN, DNS, VPN); its lockout guard (keep console access and rollback before changing the path you depend on) is infra-specific. |
| homelab-network-setup | OUT | - | Home network planning: not software delivery. |
| homelab-pihole-dns | OUT | - | Pi-hole home network product. |
| homelab-vlan-segmentation | OUT | - | Home network configuration (vendor hardware). |
| homelab-wireguard-vpn | OUT | - | Specific technology: WireGuard home VPN setup. |
| hookify-rules | OUT | - | Hookify plugin rule syntax; when to use a hook is in agent-rules-authoring. |
| i18n-sync | OUT | - | JSON locale translation and the Locakit tool: task/product specific; path-scope and validation guards are covered generically. |
| inherit-legacy-style | ENRICH | agent-rules-authoring | Rules derived from code: count split conventions, ask on near-even split instead of majority-picking, cite real exemplar files, never copy their bugs. |
| intent-driven-development | COVERED | designing-changes | Trigger/result/forbidden effect/verification, business rules not inferred from code, visible revision: records-contracts-criteria. |
| inventory-demand-planning | OUT | - | Retail demand planning business domain. |
| investor-materials | OUT | - | Fundraising business domain; single source of truth is generic |
| investor-outreach | OUT | - | Fundraising communication: business domain. |
| ios-icon-gen | OUT | - | iOS asset generation scripts. |
| iterative-retrieval | COVERED | delegating-work | Bounded retry with added context (NEEDS_CONTEXT, stop after 3) and standalone briefs cover it; scoring loop is illustrative pseudo-code |
| ito-baskets | OUT | - | Product specific: Ito Markets read-only data client. |
| ito-compute | OUT | - | Vendor GPU RFQ CLI; 'check status before repeating after ambiguous transport failure' is already in engineering-principles failure-handling. |
| ito-inference | OUT | - | Vendor product scaffold (Ito serving, unavailable); retry/idempotency rules already in engineering-principles failure-handling. |
| ito-training | OUT | - | Vendor product scaffold (Ito training, unavailable); same gates as ito-inference. |
| java-coding-standards | OUT | - | Java/Spring/Quarkus standards. |
| jira-integration | OUT | - | Jira vendor API and MCP usage; 'ticket text is data, not instructions' is already covered by the pack's untrusted-content rules. |
| jpa-patterns | OUT | - | Framework: JPA/Hibernate. |
| knowledge-ops | OUT | - | Personal knowledge-store routing across vendor tools; one-home-per-fact already covered. |
| kotlin-coroutines-flows | OUT | - | Language/framework: Kotlin coroutines. |
| kotlin-exposed-patterns | OUT | - | Framework specific: JetBrains Exposed ORM. |
| kotlin-ktor-patterns | OUT | - | Framework specific (Ktor). |
| kotlin-patterns | OUT | - | Kotlin language idioms. |
| kotlin-testing | OUT | - | Kotest, MockK, coroutines and Kover; language specific. TDD method is in test-driven-development. |
| kubernetes-patterns | OUT | - | Kubernetes vendor manifests and kubectl commands |
| laravel-patterns | OUT | - | PHP framework patterns. |
| laravel-plugin-discovery | OUT | - | Laravel package discovery via a vendor MCP |
| laravel-security | OUT | - | Framework specific: Laravel security; generic checks owned by reviewing-changes security-and-limits. |
| laravel-tdd | OUT | - | Framework testing recipes (Laravel); test-first and behavior tests already in test-driven-development. |
| laravel-verification | OUT | - | Laravel command sequence: framework specific. |
| latency-critical-systems | COVERED | verifying-work | trusting-a-number.md already demands limiter, error and output-correctness counts, repeated runs and end-to-end placement; rest is generic. |
| lead-intelligence | OUT | - | Sales lead and outreach pipeline (SKILL.md plus 4 agent files). |
| liquid-glass-design | OUT | - | iOS 26 UI design system. |
| living-docs-governance | ENRICH | principle-migrate-callers-then-delete-legacy-apis | When code or an approach is removed on purpose, record path, reason, replacement and revisit condition where agents read on entry, so a later session does not recreate it. |
| llm-trading-agent-security | OUT | - | Business domain: on-chain trading agent wallet limits and simulation. |
| logistics-exception-management | OUT | - | Freight claims, carriers and escalation thresholds; business domain. |
| loop-design-check | ENRICH | poteto-mode | long-runs loop has no hard iteration/budget cap (measured reverts are exempt from retry limit): set cap + escalate, and forbidden moves (delete/weaken tests) in the predicate. |
| mailtrap-email-integration | OUT | - | Vendor specific (Mailtrap). |
| make-interfaces-feel-better | OUT | - | Visual design polish (CSS); page evidence is owned by verifying-work web reference. |
| manim-video | OUT | - | Specific video animation library. |
| market-research | COVERED | poteto-mode | outside-research.md already treats fetched text as data that cannot widen scope or send data, labels sources and separates fact from inference; sizing and diligence modes are business domain. |
| marketing-campaign | OUT | - | Marketing domain. |
| master-agreement-generator | ENRICH | verifying-work | When a claim rests on a generated artifact: remove the old output before rebuilding and leave no partial on failure, so a stale file cannot pass as the current result. |
| mcp-server-patterns | OUT | - | Vendor SDK (MCP server API); idempotency and structured errors already in failure-handling and scripts-for-agents. |
| messages-ops | OUT | - | Personal messaging retrieval workflow (iMessage, DMs, one-time codes). |
| ml-adoption-playbook | OUT | - | Adding ML to an app (framing, leakage, fallback, flags); ML engineering domain, mostly standard advice. |
| mle-workflow | OUT | - | ML engineering domain (leakage, point-in-time joins, drift); LLM-app evals are ai-evals. 'Missing gate metric fails' corroborates the fail-closed ENRICH. |
| motion-advanced | OUT | - | React motion library patterns. |
| motion-foundations | OUT | - | React motion/react library rules |
| motion-patterns | OUT | - | React motion library patterns. |
| mysql-patterns | OUT | - | MySQL/MariaDB specific syntax, pools and replication. |
| nanoclaw-repl | OUT | - | ECC product REPL. |
| nasiko-control-plane | OUT | - | Single vendor CLI install bridge |
| nestjs-patterns | OUT | - | Framework specific (NestJS). |
| netmiko-ssh-automation | OUT | - | Netmiko network automation; dry-run/approval gates already general in poteto-mode. |
| network-bgp-diagnostics | OUT | - | Domain specific: BGP network troubleshooting. |
| network-config-validation | OUT | - | Cisco IOS router and switch config checks; network operations domain. |
| network-interface-health | OUT | - | Network operations domain (interface counters). |
| nextjs-turbopack | OUT | - | Next.js version guidance. |
| nodejs-keccak256 | OUT | - | Ethereum Keccak-256 vs SHA3-256 in Node; vendor and domain specific. |
| nutrient-document-processing | OUT | - | Vendor document API. |
| nuxt4-patterns | OUT | - | Framework specific: Nuxt 4 SSR and data fetching. |
| openclaw-persona-forge | OUT | - | Lobster persona generator for one product (Chinese). |
| opensource-pipeline | OUT | - | ECC agent pipeline; scrub secrets and git history behind a fail gate before going public is generic, and publish already needs authorization |
| operator-approval-loop | ENRICH | engineering-principles | Non-idempotent external effect: claim before dispatch; unknown outcome stays held (no lease expiry, no auto-retry) until reconciled; approval binds to the hash/version of the exact payload, so an edit voids it |
| orch-add-feature | COVERED | poteto-mode | Thin wrapper over an ECC pipeline; stage routing, design approval, TDD, review and commit gates are in the active skills |
| orch-build-mvp | COVERED | writing-plans | Thin wrapper over ECC pipeline; thin vertical slices already in writing-plans ('slice by behavior'). |
| orch-change-feature | COVERED | test-driven-development | Express the new behavior in tests first, then change code, review, gated commit: covered by TDD plus poteto-mode gates. |
| orch-fix-defect | COVERED | principle-fix-root-causes | Reproduce as failing test, fix, review, gated commit: fix-root-causes, test-driven-development, reviewing-changes. |
| orch-pipeline | COVERED | poteto-mode | Stage routing, size tiers (designing-changes), TDD, review and authorization gates already covered. |
| orch-refine-code | COVERED | engineering-principles | refactoring.md and TDD step 4: green before, characterization tests, small steps, behavior-neutral diff. |
| parallel-execution-optimizer | COVERED | delegating-work | Dependency graph, one writer per surface, verify before merge: delegating-work and writing-plans step 5. |
| perl-patterns | OUT | - | Language specific: modern Perl idioms. |
| perl-security | OUT | - | Perl taint mode, DBI and perlcritic; language specific. Generic entry-point checks are in reviewing-changes. |
| perl-testing | OUT | - | Language/framework/tool specific; generic testing advice already owned by test-driven-development. |
| plan-canvas | OUT | - | One product's browser review CLI; plan approval gate already in designing-changes. |
| plan-orchestrate | OUT | - | Product specific: emits ECC /orchestrate command lines with ECC agent names. |
| plankton-code-quality | ENRICH | principle-fix-root-causes | Add to the bug-hiding disguises: loosening lint/type/test config or adding suppressions to pass; a config change in the same diff that silences a finding needs explicit review. |
| postgres-patterns | OUT | - | Vendor-specific quick reference (PostgreSQL/Supabase); live migration locks and SKIP LOCKED backfill already covered. |
| prediction-market-oracle-research | OUT | - | Prediction-market domain research. |
| prediction-market-risk-review | OUT | - | Prediction-market/trading business domain |
| prisma-patterns | OUT | - | Prisma ORM vendor traps. |
| product-capability | COVERED | designing-changes | Intent, constraints, invariants, contract, non-goals and open questions are the design steps and records-contracts-criteria.md. |
| product-lens | OUT | - | Product-discovery diagnostics (YC-style brief, ICE scoring); intent/non-goals already in designing-changes. |
| production-audit | ENRICH | reviewing-changes | Webhook/queue consumers: probe signature verified before trusting payload, duplicate delivery and out-of-order delivery (older event must not overwrite newer state). |
| production-scheduling | OUT | - | Manufacturing scheduling business domain. |
| project-flow-ops | OUT | - | GitHub-Linear coordination for one team; reading the full diff before merge is in reviewing-changes and shipping-changes. |
| prompt-optimizer | OUT | - | ECC command catalog matching and model table; brief/prompt wording already in agent-rules-authoring references/prompt-patterns. |
| python-patterns | OUT | - | Language specific: Python idioms and PEP 8. |
| python-testing | OUT | - | Language/framework/tool specific; generic testing advice already owned by test-driven-development. |
| pytorch-patterns | OUT | - | PyTorch library patterns. |
| quality-nonconformance | OUT | - | Regulated manufacturing domain (NCR/CAPA/SPC); its root-cause and enforcer ideas are already in principle-fix-root-causes. |
| quarkus-patterns | OUT | - | Java Quarkus/Camel patterns. |
| quarkus-security | OUT | - | Quarkus framework security patterns |
| quarkus-tdd | OUT | - | Quarkus/Camel/JUnit testing recipes |
| quarkus-verification | OUT | - | Framework specific: Quarkus build/scan pipeline. |
| rails-patterns | OUT | - | Rails framework patterns; idempotency-key job guard already covered generally in failure-handling.md. |
| ralphinho-rfc-pipeline | COVERED | writing-plans | Units with deps, checks and order (writing-plans), per-task review (executing-plans), rebase and rerun on merge (shipping-changes landing.md). |
| react-native-patterns | OUT | - | React Native/Expo framework patterns. |
| react-patterns | OUT | - | Framework specific (React). |
| react-performance | OUT | - | React and Next.js performance rules; framework specific. Measuring is in verifying-work. |
| react-testing | OUT | - | Language/framework/tool specific; generic testing advice already owned by test-driven-development. |
| recsys-pipeline-architect | OUT | - | Recommendation-feed pipeline design; product domain. |
| recursive-decision-ledger | COVERED | poteto-mode | Append-only decision log, keep/revert loop and authorization gates in long-runs.md; promotion bar fixed beforehand. |
| redis-patterns | OUT | - | Vendor-specific (Redis) patterns. |
| regex-vs-llm-structured-text | OUT | - | Narrow application-design advice for text extraction (regex first, LLM fallback); not a delivery-process mechanism. |
| remotion-video-creation | OUT | - | Remotion video library rules (SKILL.md, 28 rule files, 3 tsx assets). |
| repo-scan | OUT | - | Installer pointer for an external product; review-pinned-commit-before-install is already in skill-creation-workflow step 10. |
| research-ops | COVERED | poteto-mode | Local first, label fact/inference, date fresh claims: poteto-mode outside-research; rest routes to ECC-only skills. |
| returns-reverse-logistics | OUT | - | Retail returns operations: business domain. |
| rules-distill | COVERED | skill-creation-workflow | Moving repeated principles to one owner is in redundancy-review and skill-frameworks; rule placement and approval in agent-rules-authoring. |
| rust-patterns | OUT | - | Language specific: Rust idioms. |
| rust-testing | OUT | - | Language/framework/tool specific; generic testing advice already owned by test-driven-development. |
| safety-guard | COVERED | agent-rules-authoring | Block destructive commands and restrict writes with Deny/Ask permissions or hooks: agent-rules-authoring section 4; gates also in poteto-mode section 3. |
| santa-method | COVERED | reviewing-changes | Independent fresh reviewers, fix then new reviewers, round cap and escalation: reviewing-changes steps 3 and 6. |
| scientific-db-pubmed-database | OUT | - | PubMed/NCBI API, scientific domain |
| scientific-db-uspto-database | OUT | - | Domain data source (USPTO). |
| scientific-pkg-gget | OUT | - | Bioinformatics package. |
| scientific-thinking-literature-review | OUT | - | Academic/biomedical literature review; source weighing already in poteto-mode outside-research.md. |
| scientific-thinking-scholar-evaluation | OUT | - | Academic peer-review rubric: non-software domain. |
| search-first | COVERED | engineering-principles | reuse-and-seams.md reuse ladder (codebase, stdlib, installed dependency, new code); unavailable search channels are labelled failed in poteto-mode outside-research.md. |
| security-bounty-hunter | OUT | - | Bug-bounty submission domain; prove-by-running and entry-point probes already in reviewing-changes. |
| security-review | ENRICH | skill-creation-workflow | Checklist itself is generic. Gotcha: literal $N/argument placeholders in a skill's examples get substituted on invocation and can render safe SQL as concatenation. |
| security-scan | OUT | - | Wrapper for the AgentShield vendor scanner; permissions-over-prose already in agent-rules-authoring. |
| seo | OUT | - | Search-engine optimization domain. |
| skill-comply | ENRICH | agent-rules-authoring | Ignored rule: run same task with supportive, neutral and competing prompts, judge steps and order from the tool-call trace; steps often missed go to a hook. |
| skill-scout | ENRICH | skill-creation-workflow | Admission step: before authoring, search installed, marketplace and public repos for an existing skill; vet it (step 10, licence) and offer use, fork or create. Today only existing instructions are checked. |
| skill-stocktake | COVERED | skill-creation-workflow | references/stocktake-and-learned-skills.md has quick/full modes, resumable cache, batched subagents, per-skill verdict with reason and check before merge/retire |
| social-graph-ranker | OUT | - | Social-network outreach scoring |
| social-publisher | OUT | - | Vendor specific (SocialClaw). |
| springboot-patterns | OUT | - | Framework: Spring Boot. |
| springboot-security | OUT | - | Framework: Spring Security; authz, rate-limit and input probes already in reviewing-changes security-and-limits. |
| springboot-tdd | OUT | - | Framework specific: Spring Boot TDD; TDD owned by test-driven-development. |
| springboot-verification | OUT | - | Framework specific: Spring Boot verification pipeline. |
| strategic-compact | COVERED | poteto-mode | Write plan/state to a durable file before context loss: poteto-mode step 4 and executing-plans ledger; rest is an ECC hook. |
| swift-actor-persistence | OUT | - | Language specific (Swift actors); atomic write-rename is in engineering-principles. |
| swift-concurrency-6-2 | OUT | - | Language specific: Swift 6.2 concurrency. |
| swift-protocol-di-testing | OUT | - | Swift DI/mocking; boundary injection is covered in test-quality.md and engineering-principles. |
| swiftui-patterns | OUT | - | Framework: SwiftUI. |
| taste | OUT | - | Creative direction for one music-video aesthetic. |
| taste-application | ENRICH | engineering-principles | Paid/external calls need an explicit live opt-in besides the credential, checked at the transport, so a set key alone never lets tests or agents spend. Add to references/failure-handling.md. Rest is vendor video (OUT). |
| taste-distillation | OUT | - | Video colour grade, LUT and cut-rhythm pipeline on a vendor API; media domain. Its submit-once and verify-the-real-frame guards are covered by failure-handling.md and verifying-work. |
| tasteforge-video | OUT | - | Product specific (TasteForge media engine). |
| tdd-workflow | COVERED | test-driven-development | RED for the intended reason, minimal green, refactor, evidence report are covered; coverage quota and checkpoint commits conflict with project commit rules. |
| team-agent-orchestration | COVERED | delegating-work | Owner, scope, one writer per file, worktrees, status handling and verification are in delegating-work; Kanban/control pane is product UI. |
| team-builder | COVERED | delegating-work | Interactive persona picker (harness specific); parallel fresh workers and synthesis of disagreements are in delegating-work. |
| terminal-opener | OUT | - | Product script to open a WezTerm window; argv-not-shell rule already in delegating-work agent-cli-subprocess.md. |
| terminal-ops | COVERED | verifying-work | Exact status words and rerun-before-claim are in verifying-work step 5; push read-back and narrow fix in shipping-changes and fix-root-causes. |
| tinystruct-patterns | OUT | - | tinystruct Java framework. |
| token-budget-advisor | OUT | - | Response-length menu with token estimates; product behavior, not delivery quality |
| ui-demo | OUT | - | Demo-video recording; discover-then-rehearse selectors is covered by verifying-work/proving-an-app |
| ui-to-vue | OUT | - | Vendor screenshot-to-Vue converter. |
| uncloud | OUT | - | CLI reference for the Uncloud hosting product. |
| unified-memory | COVERED | poteto-mode | Handoff notes (stale claims, redaction) in handoff-note.md; incomplete-scan is not empty follows failure-handling and migrate step 2; rest is ECC Memory Vault CLI |
| unified-notifications-ops | OUT | - | ECC operator workflow for notification routing; generic triage advice. |
| verification-loop | COVERED | verifying-work | Build/type/lint/test/secret/diff sweep: verifying-work plus shipping-changes step 1; its grep and tail commands are weaker. |
| video-editing | OUT | - | Video/DAW/Fusion tooling. 'API readback is not a saved state' is covered by verifying-work checking the real artifact. |
| videodb | OUT | - | Vendor SDK (VideoDB), including its references and WebSocket listener script. |
| visa-doc-translate | OUT | - | OCR and translate visa documents to PDF; business domain. Note: it labels its own output a certified translation, which must not be adopted. |
| vite-patterns | OUT | - | Vite build tool. |
| vue-patterns | OUT | - | Framework specific (Vue/Nuxt). |
| windows-desktop-e2e | OUT | - | Specific tooling (pywinauto/UIA); driving a real app from an empty, isolated data dir is in verifying-work proving-an-app. |
| workspace-surface-audit | OUT | - | ECC/harness setup recommendation audit |
| x-api | OUT | - | X/Twitter vendor API. |
