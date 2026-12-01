# Trigger evals: package-by-feature-component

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
