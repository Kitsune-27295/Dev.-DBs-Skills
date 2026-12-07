---
name: architect
description: "Sketch types, signatures, and module seams before code using Matt Pocock deep-module vocabulary (Module, Interface, Implementation, Depth, Seam, Adapter, Leverage, Locality), git-log hotspot deepening, and parallel design-it-twice exploration. Not for database schema review (`correct` or DB audit). Use when asked for /architect, 'architect this', 'design this', deepening shallow modules, or non-trivial work where jumping to code would lock in the wrong shape."
---

# Architect (Deep Modules & Design-It-Twice Synthesis)

Before writing code, trace every system the change touches, then sketch two radically different shapes for it (types, signatures, module seams — Matt Pocock *Design It Twice*) and pick the **deep module**: a small, caller-friendly **Interface** hiding a complex **Implementation** at a clean **Seam**, maximizing **Leverage** (callers/tests) and **Locality** (maintainers).

- **Deletion test:** If deleting a wrapper/module concentrates complexity rather than moving it, merge it into a deeper module.
- **Hotspot deepening:** Inspect `git log --oneline` hot spots, return results instead of mutating inputs, and keep each state behind one owner.
- **Large or contested design:** Run the **arena** skill instead of sketching alone.
- **Architecture styles & component contracts:** Read [references/architecture-styles-and-components.md](references/architecture-styles-and-components.md) when choosing monolith vs microservices, Clean/Hexagonal/Vertical-Slice/EDA/BFF, or designing REST/API gateways, RFC 9457 errors, auth guards, caching, DTO validation, or workers.
