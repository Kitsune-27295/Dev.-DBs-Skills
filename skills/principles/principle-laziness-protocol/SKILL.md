---
name: principle-laziness-protocol
description: "Apply Ponytail lazy-senior-dev discipline and Reuse-First Ladder: solve the whole problem with the least new code (skip -> codebase -> stdlib -> installed dep -> one-liner -> minimal code), control pushback levels (`lite`/`full`/`ultra`), and enforce the never-cut safety list. Not for deletion audits (`principle-subtract-before-you-add`) or diff review (`interrogate`). Use when designing or simplifying code, avoiding speculative abstractions, or choosing dependencies."
---

# Laziness Protocol

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.

## Pack References
- Read [`references/pack-synthesis.md`](references/pack-synthesis.md) for pack extensions and local guides.
