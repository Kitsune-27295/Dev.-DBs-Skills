---
name: how
description: "Explain subsystem architecture, runtime flow, onboarding mental models, and placement/ownership/layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Not for design rationale or postmortems (`why`) or structured learning narratives (`teach`). Use when asked \"how does X work\" or doing code walkthroughs before editing."
---

# How

Explore the codebase to answer "how does X work?" questions.

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

## 1. Explain

Spawn one Task subagent with `subagent_type: generalPurpose` and `readonly: true` that explores and explains in one pass. Give it the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase.

## 2. Present

Present the subagent's output. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it.

## Pack References
- Read [`references/pack-synthesis.md`](references/pack-synthesis.md) for pack extensions and local guides.
