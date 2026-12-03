# Trigger evals for vertical-slice-architecture

Last verified 2026-11-27. Starting set, not a scored eval.

Should trigger (expected: this skill)
1. "Every feature touches Controllers, Services, Repositories and DTOs. How do I organize by feature instead?"
2. "My IOrderService just forwards to IOrderRepository. Do I need them?"
3. "Two handlers have similar validators. Share them or keep them in each feature folder?"

Near-miss (expected: neighbor)
1. "Enforce the dependency rule between domain, application and infrastructure circles" -> `clean-architecture`
2. "Split the read model from the write model with separate stores" -> `cqrs-pattern`
3. "Isolate the core behind ports and adapters with fakes" -> `hexagonal-architecture`

---

## Merged from `package-by-feature-component` (2026-12-03)

# Trigger evals: package-by-feature-component

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 8/8 (train 5/5, validation 3/3); should-not-trigger 4/4 (train 2/2, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 (near-misses between the two modes added at merge)

## Should trigger: packaging (layer, feature, component)
1. "Our repo has controllers/, services/, repositories/ and every ticket touches all three. How do we reorganize?" - this skill.
2. "Should we use feature folders or one component per business capability in our .NET API?" - this skill.
3. "Make repositories internal so other modules cannot bypass the service; how do I enforce it?" - this skill.

## Should trigger: screaming architecture (what the top level announces)
1. "Looking at src/, you can't tell this is a clinic app, only that it's Next.js. How should we rename things?" - this skill.
2. "Review our folder names and use-case classes: do they say what the business does?" - this skill.
3. "Our rails new tree holds all the rules in controllers; make the repo reflect the domain." - this skill.

## Near-misses between the two modes (both stay here)
1. "Rename our top-level folders to business names, and then tell me how to group files inside each." - this skill (screaming audit first, then packaging choice).
2. "We moved to feature folders but a newcomer still can't tell what the product is." - this skill (naming audit section).

## Near-misses (other skills)
1. "One file per request with CQRS handlers and no shared services." - `vertical-slice-architecture`.
2. "Domain code imports the ORM; enforce the dependency rule." - `clean-architecture`.
3. "Flat layout vs cmd/ and internal/ for a Go module." - `repository-root-monorepo-architecture`.
4. "Set up apps/ and packages/ with CODEOWNERS for a monorepo." - `repository-root-monorepo-architecture`.

---

## Merged from `repository-root-monorepo-architecture` (2026-12-03)

# Trigger evals: repository-root-monorepo-architecture

Last verified 2026-11-27

## Should trigger
1. "Should this new Go CLI start with cmd/ and pkg/ or stay flat?" - this skill.
2. "We have 6 services in separate repos and keep breaking shared contracts; monorepo or not?" - this skill.
3. "Set up apps/ and packages/ with CODEOWNERS and CI that only runs affected tests." - this skill.

## Near-misses
1. "Rename src/ folders so they show it is a billing system." - `package-by-feature-component`.
2. "Reorganize controllers/services/repositories inside our API." - `package-by-feature-component`.
3. "Enforce module boundaries and schema isolation inside one deployable." - `monolith-architecture`.
