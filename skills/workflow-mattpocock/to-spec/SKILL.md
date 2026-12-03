---
name: to-spec
description: "Turn the current conversation, plan, or requirements into a structured spec with testing seams and publish it to the project issue tracker (or local .scratch/). Use when synthesizing agreed decisions after planning or grilling without re-interviewing the user."
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

The issue tracker and domain docs layout should have been configured (`docs/agents/issue-tracker.md`, `docs/agents/domain.md`). If not, either ask the user to run `setup-matt-pocock-skills` or fall back to local markdown under `.scratch/<feature-slug>/spec.md` (use `.scratch/` automatically during an autonomous end-to-end run when no tracker is configured).

## Process

1. **Explore & align domain language:** Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary (`GLOSSARY.md`) throughout the spec, and respect any ADRs in `docs/adr/` (see `arc42-api-contracts-architecture`). Where significant architectural or API/schema choices were made in the conversation, reference `architecture-decision-trees-tradeoffs`, `arc42-api-contracts-architecture`, or `database-audit`. Two checks belong here, before any writing: **extract the patterns** the codebase already uses for this kind of change (structure, naming, error handling, existing tests) so the spec follows them; and, for work spanning several services or modules, **collect the invariants, interfaces and unresolved decisions** and put them in Implementation Decisions (the spec doubles as the implementation-requirements PRD).

2. **Sketch testing seams:** Sketch out the seams at which you're going to test the feature (using `codebase-design` vocabulary: **module**, **interface**, **seam**). Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better — the ideal number is one. Where deciding between unit, DB-backed route integration, or contract seams, align with `ci-test-reliability` and `integration-tests`.

Check with the user that these seams match their expectations (and note what each seam catches and what it misses); if the user requested an autonomous end-to-end workflow, document the chosen seams directly in the spec and proceed.

3. **Write & publish:** Write the spec using the template below, then publish it to the project issue tracker (GitHub, GitLab, or `.scratch/<feature-slug>/spec.md`). Apply the `ready-for-agent` triage label when using a tracker with triage labels — no need for additional triage.

## Depth, assumptions and revisions

- **Two depths.** Quick capture: 3-7 acceptance criteria, for small or low-risk changes. Full brief (every section below, plus phases): for high risk (security, data loss, irreversible migration, cost, several services). Say which depth you chose and why.
- **Problem first.** Lead with the problem and the hypotheses behind it. Questions you could not answer from context go in Further Notes as open questions; asking them in rounds is `grilling`, not this skill.
- **Never infer business rules from code.** Pricing, compliance, entitlement or policy rules seen in code are listed as **assumptions to confirm**, not written as requirements.
- **Revisions.** If a criterion fails because of an architectural constraint, mark it `revised`, bump the spec revision and re-present only that delta. Block implementation only for material risk (security, data loss, irreversible migration, cost); otherwise proceed with the revision noted.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions (cross-referencing new or existing ADRs in `docs/adr/`)
- Schema changes and DB invariants (`database-audit`)
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Acceptance Criteria

Numbered. Each criterion states its initial condition, trigger, expected result, forbidden effect (what must NOT happen) and verification method (test at an agreed seam, command, or manual check). `verification-loop` consumes this list as its ledger.

## Phases

Only for the full depth: an ordered list of phases (implementation order, each independently shippable where possible); `to-tickets` slices from it.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior at agreed seams, not implementation details)
- Which modules and seams will be tested (with one-line notes on what each seam catches/misses)
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>

> Sources & MIT attribution: [references/sources.md](references/sources.md).

## Deep references

- [Failure modes and workarounds](references/failure-modes.md) — read when a published spec misbehaves downstream (AFK pollers building the whole spec, truncation in `to-tickets`, template misfit) or before publishing on a busy tracker
