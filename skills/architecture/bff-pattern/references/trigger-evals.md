# Trigger evals — bff-pattern

Last verified 2026-11-27. Hand-written prompts; not run against a host.

Should trigger (expected skill: `bff-pattern`):
1. "Our iOS, Android and web apps all hit one REST backend and every release waits on the platform team. Should we split it?"
2. "How many BFFs should we run if one mobile team builds the same app for both platforms?"
3. "Write a route that takes the orders payload from our backend and returns only what the order screen shows."

Near-miss (expected skill in brackets):
1. "Put TLS termination, JWT validation and throttling in front of all our services." [`api-gateway-reverse-proxy`]
2. "Route /v1 and /v2 traffic to different service versions with a canary." [`router-front-controller-routing`]
3. "Add retries with jitter and a circuit breaker around our downstream calls." [`circuit-breaker-retry-telemetry`]

---

## Merged from `micro-frontends-architecture` (2026-12-03)

# Trigger evals (micro-frontends-architecture)

Last verified 2026-11-27. Mental test of the description, not a measured run.

## Should trigger
1. "Five teams share one React SPA and every release is a coordination meeting. Should we split the frontend, and how?" -> this skill
2. "Review our plan: each team publishes an npm package and the shell bumps versions." -> this skill (build-time integration)
3. "How do two micro frontends talk without a shared Redux store, and how do we stop CSS clashes?" -> this skill

## Near-miss (belongs elsewhere)
1. "Split our order backend into services with their own databases." -> `microservices-architecture`
2. "Organize one Next.js app by feature folders instead of layers." -> `vertical-slice-architecture`
3. "Design a mobile-specific API layer in front of our services." -> `bff-pattern`
