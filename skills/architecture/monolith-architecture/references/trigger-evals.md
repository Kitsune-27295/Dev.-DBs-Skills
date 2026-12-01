# Trigger Evals - monolith-architecture

> **Scored run, 2026-12-01 (single blind pass).** A haiku-class router saw only the 112 name+description lines and the anonymized prompts of all 15 merged skills. Should-trigger passed 6/6; should-not-trigger passed 0/0 (a pass means the skill was, or was not, among the up to 3 skills chosen). Labels were derived from each case's `Expected` text; a few cases are mislabeled near-misses or sit between two skills, so read misses against the case, not as defects by default. One run per prompt, no train/validation split yet.

Last verified 2026-11-27 (near-misses between the two modes added at merge). Starting-point set, not a scored run.

## Should trigger: single deployable and Monolith First

| Prompt | Expected skill |
|---|---|
| "New SaaS, two developers, unclear domain. Should we start with microservices?" | `monolith-architecture` |
| "Our single container falls over when users hit one page; do we split the app now?" | `monolith-architecture` |
| "How do we keep sessions and uploads off local disk so we can run 4 replicas?" | `monolith-architecture` |

## Should trigger: modular monolith

1. "Our billing code imports tables from the orders package and joins them. How do we make these proper modules inside one app?"
2. "Set up Spring Modulith verification so a module can't touch another module's internals."
3. "We want module-per-bounded-context in a single deployable and each module with its own schema; review my layout."
4. "Enforce module boundaries and separate schemas inside one deployable."

## Near misses between the two modes (both stay in this skill)

1. "Is a plain one-project monolith enough, or should we already carve it into modules with separate schemas?" -> `monolith-architecture` (use-case table picks the block)
2. "Our monolith is a big ball of mud; what is the first step before even thinking about services?" -> `monolith-architecture` (modular monolith block)

## Near misses (other skills)

| Prompt | Expected skill |
|---|---|
| "We have 12 teams blocked by shared deploys; what must exist before extracting services?" | `microservices-architecture` |
| "How long should a throwaway MVP architecture live, and when to rewrite?" | `yagni-evolutionary-architecture` |
| "Split the checkout module into its own service with its own pipeline." | `microservices-architecture` |
| "How should I design the outbox table and retry for my event publisher?" | `saga-transactional-outbox-pattern` |
| "Organize controllers, services and repositories inside one module into layers." | `layered-n-tier-architecture` |
