---
name: principle-foundational-thinking
description: "Apply SpaceXSI foundations-before-software-factories and Matt Pocock software-factory design: choose core types/data structures, sequence scaffold-vs-feature work, isolate concurrent state, and map automated factories onto the 6 canonical slots (`Task`, `Trigger`, `Run`, `Runner`, `Ticket tracker`, `Git host`, `Orchestrator`, `Observability platform`). Use before writing logic, automating PR loops, or whiteboarding a software factory."
---

# Foundational Thinking & Software Factory Foundations

Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths. DRY the structure, not every line.

Before sharing state between actors, ask what happens if another actor modifies it concurrently. If the answer is not "nothing", isolate.

Scaffold first (`correct` + `create-verification-skill`). **Foundations before software factories (SpaceXSI):** automating a coding loop that still produces slop multiplies slop and wastes tokens. Harden architecture, lints, and runtime/formal verification before adding automated triggers. Use canonical factory vocabulary (`Task`, `Trigger`, `Run`, `Runner`, `Ticket tracker`, `Ticket source`, `Git host`, `Orchestrator`, `Observability platform`), start throttled with three brakes (automated checks, cold automated review, human review), and never auto-merge money, auth, or secrets. Keep commits small and single-purpose.
