---
name: principle-subtract-before-you-add
description: "Apply when sequencing an addition, refactor, simplification, or safe deletion audit (Ponytail Gain): remove dead code, redundant validators, unused APIs/flags, and stub references with consumer-evidence verification first, then build on the simpler base. Not for pre-edit impact analysis (`blast-radius`). Use when evolving a system, auditing a repo for bloat/dead code, or retiring unused surfaces."
---

# Subtract Before You Add

When evolving a system, remove complexity first, then build. Default to subtraction.

Make simplification a continual investment. Leave the design slightly simpler and more capable behind the same or smaller surface than you found it.

- Sequence removal before construction
- Cut before you polish (get to the minimum before investing in quality)
- Design for observed usage, not speculative edge cases
- No speculative validators, parsers, or guards beyond what the spec demands
- Simplify prompts (remove redundant instructions, excessive templates)
- When a reference has no novel content, delete it rather than leaving a stub

## Pack References
- Read [`references/pack-synthesis.md`](references/pack-synthesis.md) for pack extensions and local guides.
