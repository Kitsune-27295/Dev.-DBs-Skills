---
name: architect
description: "Sketch types, signatures, and module seams before code using Matt Pocock deep-module vocabulary (Module, Interface, Implementation, Depth, Seam, Adapter, Leverage, Locality), git-log hotspot deepening, parallel design-it-twice exploration, and an architecture review that reports deepening candidates. Not for database schema review (`correct` or DB audit). Use when asked for /architect, 'architect this', 'design this', deepening shallow modules, improving the codebase architecture, or non-trivial work where jumping to code would lock in the wrong shape."
---

# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run the **arena** skill instead of sketching alone.

## Pack References
- Read [`references/pack-synthesis.md`](references/pack-synthesis.md) for pack extensions and local guides.
