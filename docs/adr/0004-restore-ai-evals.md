# ADR 0004: Serve `ai-evals` again

- Status: accepted (2026-12-28)
- Amends: [ADR 0001](0001-archive-legacy-catalog.md), decision 1

## Context

The course in `upstream/evaluating-ai-systems` was audited to fold its knowledge into the library. It is about
evaluating applications that use a model: error analysis, rubrics, component checks, judges, production gates.
`skill-creation-workflow` owns something narrower, whether a skill triggers and helps.

## Decision

The admission rule in `skill-creation-workflow` (extend the existing owner first) applies. The archived `ai-evals`
already owns this topic, written in our own words partly from this course. Restore it, add what the audit found
missing, and let `skill-creation-workflow` point to it for grading that needs a rubric or a judge. No new skill.

## Rejected

- Folding the whole course into `skill-creation-workflow`: two topics in one skill, a description that would fire
  on application evals, and a body past its own size limit.
- A new skill beside the archived one: the same rules in two places.
