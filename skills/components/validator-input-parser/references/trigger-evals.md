# Trigger Evals: validator-input-parser

Last verified 2026-11-27. Hand-written prompts; not run against a host.

## Should trigger
1. "Our signup endpoint throws on the first bad field. Make it return every problem in one response." -> this skill
2. "Review this webhook handler: where should size limits, unknown-field handling and regex checks go?" -> this skill
3. "Password reset links are built from the request Host header; is that a problem and how do we fix it?" -> this skill

## Near-miss (belongs to a neighbor)
1. "Model Email and Quantity as types so illegal states cannot be constructed." -> `defensive-domain-modeling`
2. "Define the JSON shape and status code for validation failures across all services." -> `error-handling-problem-details`
3. "Which cookie flags and session timeouts should login use?" -> `authn-authz-guard`

---

## Merged from `dto-mapper-anti-corruption-layer` (2026-12-03)

# Trigger Evals: dto-mapper-anti-corruption-layer

Last verified 2026-11-27. Hand-written prompts; not run against a host.

## Should trigger
1. "Our REST controller returns the ORM entity directly; design proper response shapes and where the conversion code should live." -> this skill
2. "We are replacing a legacy billing system in stages and must keep calling it. How do we stop its field names and codes spreading into our domain?" -> this skill
3. "Our auto-mapper silently drops a renamed field; how do we make mapping safe?" -> this skill

## Near-miss (belongs to a neighbor)
1. "What checks should run on this request body before we parse it (size, allowlist, regex)?" -> `validator-input-parser`
2. "What should the 422 error body look like?" -> `error-handling-problem-details`
3. "Should this repository commit several aggregates in one transaction?" -> `repository-unit-of-work`
