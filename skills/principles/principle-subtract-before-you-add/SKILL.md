---
name: principle-subtract-before-you-add
description: "Apply when sequencing an addition, refactor, simplification, or safe deletion audit (Ponytail Gain): remove dead code, redundant validators, unused APIs/flags, and stub references with consumer-evidence verification first, then build on the simpler base. Not for pre-edit impact analysis (`blast-radius`). Use when evolving a system, auditing a repo for bloat/dead code, or retiring unused surfaces."
---

# Subtract Before You Add (Ponytail Deletion & Simplification Synthesis)

When evolving a system, remove complexity first, then build. Default to subtraction.

Make simplification a continual investment. Leave the design slightly simpler and more capable behind the same or smaller surface than you found it.

- Sequence removal before construction; cut before you polish.
- **Consumer-evidence deletion (`ponytail-gain`):** Before deleting an exported API, flag, config key, or subsystem, verify zero live references across static callers, dynamic/string/config lookups, and runtime entry points; keep a one-line rollback note and update docs/tests in the same change.
- Design for observed usage, not speculative edge cases; no speculative validators, parsers, or single-use wrappers.
- Simplify prompts and references: delete stubs with no novel content.
