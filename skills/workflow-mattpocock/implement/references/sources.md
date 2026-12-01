# Sources — Implement

- Upstream base: [mattpocock/skills — `skills/engineering/implement/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22).
- **Lapidação / integration (`Dev.-DBs-Skills`):**
  - Removed `disable-model-invocation: true` so agents can invoke `implement` autonomously across end-to-end workflows.
  - Integrated `defensive-domain-modeling` and `solid-principles` design invariants during slice implementation.
  - Added targeted guardrails (`never-trust-the-client`, `write-integrity-fix`) when slices handle money, permissions, shared counters, or webhooks.
  - Clarified fresh-context invocation of `tdd` and `code-review` across harnesses.
- **Added 2026-11-24:** `references/orchestrating-a-spec-by-task-graph.md` paraphrases [mattpocock/skills — `skills/engineering/implement-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; existence and license verified in the upstream tree and raw LICENSE file, 2026-11-24). The per-subagent weights are local policy, not upstream; tiers are owned by `model-effort-routing`.
- **Merged 2026-12-01 (ticket 58, no source text copied):** from the ECC commands `prp-implement` and `orch-add-feature` / `orch-change-feature` / `orch-build-mvp` (ficha: ECC-commands.md, section "Duplicados do fluxo mattpocock (resumo)"): per-task layered validation loop (lint, types, tests, build; stop and fix), commit only after a human confirmation gate. The size-classification and failing-regression-test deltas are owned by `skill-orchestrator` and `diagnosing-bugs`; SKILL.md only links to them. ECC licence not re-checked, idea only.
