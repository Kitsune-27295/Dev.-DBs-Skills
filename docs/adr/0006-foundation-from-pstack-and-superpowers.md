# ADR 0006: A compact foundation from pstack and superpowers

- Status: accepted (2026-12-28), amended by [ADR 0007](0007-foundation-parity-with-pstack-and-superpowers.md)

## Context

`upstream/superpowers` (15 skills) and `upstream/pstack` (60) cover the same work with different shapes: a pipeline
that fires by description, and a manual mode that reads small principle skills. Ported one per mechanism they would be
about 45 skills. A host lists skills in about 1% of its context window; past that a skill appears by name alone.

## Decision

1. Thirteen skills, synthesised by operating mechanism, with branch detail in references. The router `poteto-mode`
   lists all of them, so a skill listed by name stays reachable.
2. The names `poteto-mode`, `principle-fix-root-causes` and `principle-migrate-callers-then-delete-legacy-apis` are
   kept, because instruction files require them.
3. `check` caps the descriptions of all active skills at 5,000 characters.
4. No session-start hook. Model-invoked skills and a router.
5. Where the sources conflict: the user's authorization gates win over upstream autonomy; test-first is proportional
   and never deletes code; after 2 failed fixes test the premise, after 3 stop; review loops stop at 5 rounds; a new
   worker gets a brief and a report file; models are chosen by role.
6. Deferred: formal verification, statecharts, the TypeScript guide, session forensics and recall. Not adopted:
   product or host specific skills and the hooks.

## Consequences

- Room in the listing budget for about two more skills. New material goes into a reference of an existing skill first.
- Both sources are MIT (`upstream/*/LICENSE`); the text is rewritten.
- Triggers were measured, benefit was not: see each skill's `references/trigger-evals.md`.

## Rejected

- One skill per mechanism: over the listing budget, and overlapping triggers.
- One "principles" reference per upstream principle: two hops for a few lines each.
