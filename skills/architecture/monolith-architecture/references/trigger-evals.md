# Trigger Evals - monolith-architecture

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 6/6 (train 4/4, validation 2/2); should-not-trigger 0/0 (train 0/0, validation 0/0). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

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
