# Sources — To Spec

- Upstream base: [mattpocock/skills — `skills/engineering/to-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22).
- **Lapidação / integration (`Dev.-DBs-Skills`):**
  - Removed `disable-model-invocation: true` so agents can invoke `to-spec` autonomously across end-to-end workflows (defaulting to `.scratch/<feature-slug>/spec.md` when unconfigured).
  - Connected seam selection directly to `codebase-design`, `testing-pyramid-and-shapes`, and `integration-tests`.
  - Connected Implementation Decisions and ADR/schema capture to `adr-architecture`, `architecture-decision-trees-tradeoffs`, `arc42-api-contracts-architecture`, and `database-audit`.
  - Added explicit `.scratch/<feature-slug>/spec.md` local fallback note while keeping `setup-matt-pocock-skills` as primary config path.

## Merge deltas (2026-12-01, ticket 69)

| Origin | Licence | Ficha | Adopted idea (own words) |
|---|---|---|---|
| `intent-driven-development` (ECC skill) | MIT/third-party mix per ficha; idea only, no text copied (lead to confirm) | `ECC-skills-S02.md`, "Deltas MERGE" | Two depths; assumptions-not-inferred rule; numbered criteria with five fields; revision handling and material-risk blocking. |
| `product-capability` (ECC skill) | MIT (ECC v2.2.3); idea only | `ECC-skills-S04.md`, "MERGE (deltas)" | Collect invariants, interfaces and open decisions before multi-service work. |
| `planner` (ECC agent) | MIT (ECC v2.2.3); idea only | `ECC-agents.md`, "MERGE (deltas)" | Phased plan with implementation order. |
| `prp-plan` / `prp-prd` / `plan-prd` (ECC commands) | MIT (ECC v2.2.3); idea only | `ECC-commands.md`, "Duplicados do fluxo mattpocock (resumo)" | Extract existing patterns before planning; problem-first PRD with hypotheses and questions (rounds delegated to `grilling`). |

Not adopted: ECC document layouts and command names. Already covered: seams and prior art (steps 2 and Testing Decisions).


## Wave 2 (added 2026-12-02): failure modes

- `references/failure-modes.md` restates, in our own words, the "Common questions" and "It's working if" sections of the upstream docs page `docs/engineering/to-spec.md` (mattpocock/skills, MIT, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from the extracted repository archive, read in full).
- Not taken: the `/to-prd` rename history and install prose.
