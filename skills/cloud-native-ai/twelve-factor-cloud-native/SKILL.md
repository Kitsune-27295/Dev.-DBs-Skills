---
name: twelve-factor-cloud-native
description: "Design and review cloud-native services across three modes: (1) Twelve-Factor and 15-factor design (env config, stateless processes, build/release/run, SIGTERM disposability, stdout logs, dev/prod parity, API-first, telemetry, auth, and env-var classification); (2) resilience and observability (timeouts, single-layer retries with backoff/jitter/budget, failure-domain circuit breakers, bulkheads, fallbacks, OpenTelemetry); and (3) zero-downtime parallel change (expand-migrate-contract across schemas, code, APIs, and events). Not for login/token design (use authn-authz-guard), secret scanning (use security-audit), or idempotent write integrity (use write-integrity-fix). Use when making an app container-ready, auditing config/statelessness/shutdown/logging, classifying env vars, designing retries/breakers/bulkheads/telemetry, or planning an expand-contract migration."
---

# Twelve-Factor and Cloud-Native Design

One idea: **design the app so the platform, not the app, owns where it runs: everything that varies per deploy comes in from outside, nothing that must survive lives inside the process.** This skill also owns runtime resilience policies (timeouts, retries, breakers, bulkheads, OpenTelemetry) and zero-downtime expand-contract rollouts. Sources, retrieved statuses and claims not adopted: [references/sources.md](references/sources.md).

> **Scope boundary:** login, session and token design live in `authn-authz-guard`. Secret scanning and git-history review live in `security-audit`. Making retried writes idempotent lives in `write-integrity-fix`. Moving business rules from client to server lives in `never-trust-the-client`. This skill owns the factor checklist, variable placement, resilience/telemetry policies, and expand-contract parallel changes.

## Modes and use cases

| Mode / task | Go to / read when |
|---|---|
| Twelve-factor / 15-factor review, statelessness, SIGTERM, stdout logs | Sections 1, 3, 4 + [references/factor-mechanics-and-anti-patterns.md](references/factor-mechanics-and-anti-patterns.md) (read when auditing factors III, V, VI, IX, X, XI) |
| Classify a new env var, secret, or `NEXT_PUBLIC_`/`VITE_` exposure | Section 2 + [references/classifying-a-new-variable.md](references/classifying-a-new-variable.md) (read when deciding where a variable belongs) |
| Retries, backoff/jitter, circuit breakers, bulkheads, OpenTelemetry | Section 5 + [references/mode-circuit-breaker-retry-telemetry.md](references/mode-circuit-breaker-retry-telemetry.md) (read when designing failure-handling policies or telemetry) |
| Zero-downtime schema, API, interface, or event breaking change | Section 5 + [references/mode-parallel-change-expand-contract.md](references/mode-parallel-change-expand-contract.md) (read when planning expand, migrate, and contract releases) |

## 1. The twelve factors

Titles are the site's own wording. The right column is this skill's shorthand for the failure you will see in review (own commentary; the site pages for I, II, IV, VII, VIII and XII were not re-read in depth, see sources).

| # | Factor | Rule | Typical violation |
|---|---|---|---|
| I | Codebase | One codebase tracked in revision control, many deploys | Several deploys from diverging copies |
| II | Dependencies | Explicitly declare and isolate dependencies | Relying on packages installed system-wide |
| III | Config | Store config in the environment | Credentials in source; `if ENV == "staging"` branches |
| IV | Backing services | Treat backing services as attached resources | Local DB handled differently in code from the production one |
| V | Build, release, run | Strictly separate build and run stages | Hotfix edited on the server |
| VI | Processes | Execute the app as one or more stateless processes | Session or cart in process memory; sticky sessions |
| VII | Port binding | Export services via port binding | App only works inside an external web container |
| VIII | Concurrency | Scale out via the process model | Scaling only by bigger threads in one process |
| IX | Disposability | Fast startup, graceful shutdown | Dropped requests or jobs on restart |
| X | Dev/prod parity | Keep development, staging and production as similar as possible | SQLite locally, PostgreSQL in production |
| XI | Logs | Treat logs as event streams | App rotates its own log files |
| XII | Admin processes | Run admin and management tasks as one-off processes | Migration run inside the web start-up path |

Mechanics for III, V, VI, IX, X and XI, with a short SIGTERM example: [factor mechanics](references/factor-mechanics-and-anti-patterns.md).

## 2. Config and variables: classify before you create

Config is anything likely to differ between deploys (backing-service handles, third-party credentials, per-deploy hostnames); wiring that is identical in every deploy stays in code. Test: could the codebase be published right now without leaking a credential? Prefer one independent variable per setting over named environment bundles (`staging`, `qa`, a developer's own) which multiply.

For a new variable pick one class before writing code:

| Class | Home | In the repo |
|---|---|---|
| Secret | Secret store injected at run | Name only, empty in a template |
| Deploy config | Per-deploy config | Name, plus a sane default in code |
| Local | Untracked local env file | Example file with names only |
| Constant | Code | Not a variable |

Only names and classes travel in tickets, chat and logs, never values. A framework prefix that exposes a variable to the browser makes it public: `NEXT_PUBLIC_` values are inlined into the bundle at build time and freeze there; `VITE_` values are exposed to client code and the docs warn against API keys in them. A secret under such a prefix is an incident: remove, rotate, move the call server side. Full procedure and runtime-config caveat: [classifying a new variable](references/classifying-a-new-variable.md).

## 3. Beyond twelve: three factors for distributed systems

Kevin Hoffman's *Beyond the Twelve-Factor App* (2016), as summarized in a vendor article, adds: **API first** (a versioned OpenAPI or Protobuf contract before the implementation), **telemetry** (application metrics, health status and domain events, exposed by the app itself) and **authentication and authorization** (every request, internal calls included; short-lived identities, explicit permissions, no secrets in images or repos). Apply them when many services call each other or run on Kubernetes; a small monolith rarely needs all fifteen (this skill's judgment). Detail and what the article does not say: [beyond twelve-factor](references/beyond-twelve-factor-api-telemetry-auth.md).

## 4. Review method

1. Run the failure-symptom table in the mechanics reference against the code and manifests.
2. Grep for environment-name conditionals, hard-coded hosts, local file writes, in-memory session stores and signal handling.
3. Confirm one build is promoted unchanged through environments, with config applied at release.
4. Check SIGTERM handling and job re-entrancy before approving autoscaling or spot capacity.
5. Report findings by factor number with file and line; propose the smallest change that restores the invariant.

## 5. Resilience, telemetry, and zero-downtime parallel change

- **Circuit breaker, retry, bulkhead & OpenTelemetry:** set connect and request timeouts first, retry only transient/safe calls at one layer with backoff, jitter and a retry budget, key circuit breakers per failure domain (treating open-breaker as terminal), isolate slow dependencies with bulkheads and explicit fallbacks, and emit correlated traces, metrics, and logs. Full policy and composition guide: [references/mode-circuit-breaker-retry-telemetry.md](references/mode-circuit-breaker-retry-telemetry.md).
- **Parallel change (expand and contract):** never ship a breaking schema, interface, API, or event change in one deploy — release **Expand** (additive/nullable), **Migrate** (dual-write, throttled idempotent backfill, staged read cutover), and **Contract** (remove old only after zero-use evidence) as separate deployments. Playbook: [references/mode-parallel-change-expand-contract.md](references/mode-parallel-change-expand-contract.md).

## When it earns its keep

Containerized or platform-hosted services (Kubernetes, ECS, Cloud Run, PaaS, serverless), multi-environment systems that scale horizontally, and any pipeline with continuous delivery. Skip a factor-by-factor audit for a throwaway script.

## Quick Decision Checklist

- [ ] Is every per-deploy value in the environment, with no credential or environment-name branch in code?
- [ ] Are processes stateless, with sessions and uploads in a backing service?
- [ ] Is one build promoted unchanged, with config joined at release and no edits on running hosts?
- [ ] Does the process stop accepting work on SIGTERM, finish or return in-flight work, and start in seconds?
- [ ] Do logs go to stdout unbuffered, with migrations and scripts as one-off processes?
- [ ] Do dev and production use the same type and version of each backing service?
- [ ] Is each new variable classified, with browser-prefixed names treated as public?
- [ ] Did I apply the extra three factors only where the system is distributed?

## Deep references

- [Circuit breaker, retry, bulkhead & OpenTelemetry](references/mode-circuit-breaker-retry-telemetry.md) — read when designing timeouts, retries, jitter/budgets, circuit breakers, bulkheads, fallbacks, or OpenTelemetry instrumentation
- [Parallel change (expand and contract)](references/mode-parallel-change-expand-contract.md) — read when planning zero-downtime breaking changes across database schemas, code interfaces, remote APIs, or events
- [Factor mechanics and anti-patterns](references/factor-mechanics-and-anti-patterns.md) — read when auditing config, processes, releases, shutdown, logs or parity
- [Beyond twelve-factor](references/beyond-twelve-factor-api-telemetry-auth.md) — read when adding API-first, telemetry or zero-trust requirements
- [Classifying a new variable](references/classifying-a-new-variable.md) — read when adding a variable, key or setting and deciding its home and exposure
- [Trigger evals](references/trigger-evals.md) — read when tuning the description
- [Sources](references/sources.md) — read for retrieved statuses, reading limits and claims not adopted
- [references/breaker-key-selection-by-failure-domain.md](references/breaker-key-selection-by-failure-domain.md) — read when you need Choosing the Breaker Key by Failure Domain.
- [references/bulkhead-isolation-design.md](references/bulkhead-isolation-design.md) — read when you need Bulkhead Isolation: Partitioning Consumers and Services.
- [references/circuit-breaker-state-machine-and-tuning.md](references/circuit-breaker-state-machine-and-tuning.md) — read when you need Circuit Breaker: State Machine, Counters and Tuning.
- [references/database-expand-contract-playbook.md](references/database-expand-contract-playbook.md) — read when you need Database Expand and Contract: Seven-Step Playbook, Tool Example and PostgreSQL Facts.
- [references/opentelemetry-signals-spans-and-collector-resilience.md](references/opentelemetry-signals-spans-and-collector-resilience.md) — read when you need OpenTelemetry: Signals, Span Model, Conventions and Collector Resilience.
- [references/parallel-change-phases-and-variants.md](references/parallel-change-phases-and-variants.md) — read when you need Parallel Change: Phases, Applications and Caveats.
- [references/retry-timeouts-jitter-and-budgets.md](references/retry-timeouts-jitter-and-budgets.md) — read when you need Retries, Timeouts, Jitter and Retry Budgets.
