---
name: principle-laziness-protocol
description: "Apply Ponytail lazy-senior-dev discipline and Reuse-First Ladder: solve the whole problem with the least new code (skip -> codebase -> stdlib -> installed dep -> one-liner -> minimal code), control pushback levels (`lite`/`full`/`ultra`), and enforce the never-cut safety list. Not for deletion audits (`principle-subtract-before-you-add`) or diff review (`interrogate`). Use when designing or simplifying code, avoiding speculative abstractions, or choosing dependencies."
---

# Laziness Protocol (Ponytail Synthesis)

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth (`ssot`) and pass the result as a simple flag.
- **Reuse-First Ladder (take the first rung that fully works):**
  0. Skip unrequested features, flags, or layers; vague requests get the smallest core solution.
  1. Reuse existing codebase helpers/patterns (search by job, read their contract first).
  2. Use stdlib or platform features unless the repo has a house helper.
  3. Use an already-installed dependency; never add a dependency for a few lines.
  4. Write one clear line a reader gets at a glance.
  5. Write the minimum code that works: plain function -> plain data + functions -> composition -> stateful class -> pattern only after two real variants.
- **Pushback levels (`lite` / `full` default / `ultra`):** Keep solutions minimal, finish the whole change across callers/tests/exports/docs, and **never cut** validation at trust boundaries, data-loss error handling, security controls, or explicit user requirements.
