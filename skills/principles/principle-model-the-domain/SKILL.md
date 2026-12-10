---
name: principle-model-the-domain
description: "Model domain language, bounded contexts, GLOSSARY.md / GLOSSARY-MAP.md, ADRs, and invalid-state-proof data structures. Not for single-module interface depth (`architect`) or database audits (exposure, backups, cost, constraints, migrations, slow queries: `database-audit`). Use when modeling stateful domains or naming domain concepts."
---

# Model the Domain (Matt Pocock Domain Modeling + `pstack` Synthesis)

Encode the domain in a data structure and canonical vocabulary instead of scattering it across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

- **Canonical vocabulary & ADRs:** Maintain `GLOSSARY.md` (single-context) or `GLOSSARY-MAP.md` (multi-context bounded contexts) alongside `docs/adr/` decision records; keep code symbol names aligned with domain terms.
- **Make invalid states unrepresentable:** Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map/registry/discriminated union instead of cross-file branching, and an index/queue where access patterns call for it.
- Do not force it. Keep boring code when the shape is clear, local, and unlikely to grow, and distrust indirection that adds layers without removing branches or invalid states.
- **Database audits:** `database-audit` owns the 7-area audit; read [references/database-audit-and-diagnostics.md](references/database-audit-and-diagnostics.md) only for the engine diagnostic list.
