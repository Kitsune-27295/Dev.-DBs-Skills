# Sources — Implement

- Upstream base: [mattpocock/skills — `skills/engineering/implement/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22).
- **Lapidação / integration (`Dev.-DBs-Skills`):**
  - Removed `disable-model-invocation: true` so agents can invoke `implement` autonomously across end-to-end workflows.
  - Integrated `defensive-domain-modeling` and `solid-principles` design invariants during slice implementation.
  - Added targeted guardrails (`never-trust-the-client`, `write-integrity-fix`) when slices handle money, permissions, shared counters, or webhooks.
  - Clarified fresh-context invocation of `tdd` and `code-review` across harnesses.
- **Added 2026-11-24:** `references/orchestrating-a-spec-by-task-graph.md` paraphrases [mattpocock/skills — `skills/engineering/implement-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; existence and license verified in the upstream tree and raw LICENSE file, 2026-11-24). The per-subagent weights are local policy, not upstream; tiers are owned by `model-effort-routing`.
- **Merged 2026-12-01 (ticket 58, no source text copied):** from the ECC commands `prp-implement` and `orch-add-feature` / `orch-change-feature` / `orch-build-mvp` (ficha: ECC-commands.md, section "Duplicados do fluxo mattpocock (resumo)"): per-task layered validation loop (lint, types, tests, build; stop and fix), commit only after a human confirmation gate. The size-classification and failing-regression-test deltas are owned by `skill-orchestrator` and `diagnosing-bugs`; SKILL.md only links to them. ECC licence not re-checked, idea only.

## Wave 2 (added 2026-12-02): failure modes

- `references/failure-modes.md` restates, in our own words, the "Common questions" and "It's working if" sections of the upstream docs pages `docs/engineering/implement.md` and `docs/engineering/implement-spec.md` (mattpocock/skills, MIT, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from the extracted repository archive, read in full). The implement-spec rows live here because `implement-spec` is outside this wave's folder list.
- Not taken: the Sandcastle comparison beyond one row, install and marketing prose. Where the pack differs from upstream (confirm before committing) the file says so.

---

## Merged from `implement-spec` (2026-12-03)

# Sources: Implement Spec (`implement-spec`)

- Upstream: [mattpocock/skills, `skills/engineering/implement-spec/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/implement-spec) (`SKILL.md`). MIT License, Copyright (c) 2026 Matt Pocock. Retrieved 2026-12-02 from the extracted repository archive (read in full; the upstream `agents/` folder with harness metadata was not copied).
- Licence: the upstream text is reproduced under the MIT License; the copyright and permission notice of the upstream repository applies to it.

## Changes in this pack (`Dev.-DBs-Skills`)

- Frontmatter reduced to `name` and `description` (upstream `disable-model-invocation: true` dropped; user-invoked-only stated in the body); description rewritten in third person with a Not-for clause.
- Body adds the user-invoked-only sentence and one line telling the agent to set `model` and `effort` on every subagent call (`model-effort-routing`). The 9 steps are verbatim.
- The pack's `implement` skill already carries a shorter paraphrase of this loop in `implement/references/orchestrating-a-spec-by-task-graph.md`; this skill is the full upstream text as its own entry point.

## Not adopted

- Upstream harness metadata (`agents/openai.yaml`) and any frontmatter key other than `name` and `description`.
