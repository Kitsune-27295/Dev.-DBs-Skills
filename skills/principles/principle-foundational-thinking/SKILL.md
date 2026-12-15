---
name: principle-foundational-thinking
description: "Apply SpaceXSI foundations-before-software-factories and Matt Pocock software-factory design: choose core types/data structures, sequence scaffold-vs-feature work, isolate concurrent state, and map automated factories onto the 8 canonical slots (`Task`, `Trigger`, `Run`, `Runner`, `Ticket tracker`, `Git host`, `Orchestrator`, `Observability platform`). Not for low-level type syntax rules (`principle-type-system-discipline`). Use before writing logic, automating PR loops, or whiteboarding a software factory."
---

# Foundational Thinking

Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths. DRY the structure, not every line.

Before sharing state between actors, ask what happens if another actor modifies it concurrently. If the answer is not "nothing", isolate.

Scaffold first. Whatever helps every later phase (CI, tests, shared types) goes first, after removing dead code. Keep commits small and single-purpose.

## Pack References
- Read [`references/pack-synthesis.md`](references/pack-synthesis.md) for pack extensions and local guides.
