---
name: principle-model-the-domain
description: "Apply when writing stateful logic, or when code branches a lot, keeps several booleans or flags in sync, grows an if/else chain per feature, or repeats a shape assumption across files: encode the domain in a state machine, typed model, registry or discriminated union, with a canonical vocabulary (GLOSSARY.md or GLOSSARY-MAP.md) and ADRs. Not for single-module interface depth (`architect`), type-level mechanics such as branding or parsing at boundaries (`principle-type-system-discipline`), or database audits (exposure, backups, cost, constraints, migrations, slow queries: `database-audit`). Use when modeling stateful domains, replacing boolean parameters or flag soup, or naming domain concepts."
---

# Model the Domain

Encode the domain in a data structure instead of scattering it across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map, registry, or discriminated union instead of branching spread across files, a reducer instead of ad hoc mutations, and an index, queue, or normalized collection where the access pattern calls for it.

Do not force it. Keep boring code when the shape is clear, local, and unlikely to grow, and distrust an abstraction that adds indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.

## Pack References
- Read [`references/pack-synthesis.md`](references/pack-synthesis.md) for pack extensions and local guides.
