---
name: sharpen
description: "Make a task deeper and resolve design-tree decisions through relentless frontier grilling (including human-in-the-loop workflow loops with `Trigger`, `Checkpoint`, `Push right`, `Brief`): surface assumptions, propose recommended answers, and sharpen prompts before execution. Not for renaming domain terms via neighboring fields (`reframe`). Use when asked for /sharpen, grilling a plan/design, or specifying human-in-the-loop workflows."
---

# Sharpen & Frontier Grilling (Matt Pocock Grilling / Loop Spec + `pstack`)

I want a deeper version of this task, not a bigger one. Before acting or rewriting the prompt:

1. **Deepen & ground:** Say what a top professional would do here that isn't asked, name the rawest primary material to start from, name the exact methods/tools, and name an independent check that proves the result.
2. **Frontier Grilling:** When decisions remain open, map a design tree and ask one **frontier round** at a time (numbered questions, each with a `-> recommended answer`, waiting for answers before unlocking downstream branches). Never ask the user for facts you can read from the repo.
3. **Workflow Loop Spec (`loop-me`):** When specifying a recurring workflow (`workflows/*.md`, `NOTES.md`), define `Trigger` (event vs schedule), `Checkpoint` (if needed), `Push right` (defer human checkpoints as late as possible), and `Brief` (tight decision-ready summary).
4. **Prototype experiments:** Ask the agent to prototype empirical choices and leave product/preference choices to the user.
