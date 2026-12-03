# Sources — Grilling

- Upstream base: [mattpocock/skills — `skills/productivity/grilling/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22, incorporating fresh-context subagent lookup from PR #1341).
- **Lapidação / integration (`Dev.-DBs-Skills`):** Added optional grounding hook to consult `architecture-decision-trees-tradeoffs`, `ddd-domain-heuristics-debiasing`, or `database-audit` when design-tree branches involve architectural or schema choices.
- (added 2026-11-24) Docs variant: upstream `skills/engineering/grill-with-docs/SKILL.md` and `skills/engineering/domain-modeling/SKILL.md` verified present in the upstream tree and fetched via raw.githubusercontent.com (MIT, Copyright (c) 2026 Matt Pocock; LICENSE confirmed). Written in our own words in `references/docs-variant.md`.
- (added 2026-11-24) Resolve-before-asking: a third-party MIT skill read for ideas, no text reused; adapted to a generic search chain in `references/resolve-before-asking.md`.
- **Merged 2026-12-01 (ticket 57, no source text copied):** one paragraph in SKILL.md (explicit Risks section; question phase, then wait for confirmation before any edit) from the ECC commands `plan` and `feature-dev` (ficha: ECC-commands.md, section "Duplicados do fluxo mattpocock (resumo)"); the two are one statement. ECC licence not re-checked, idea only. The wait-for-confirmation half was already partly covered by the last paragraph ("Do not act on it until the user confirms"); only the Risks section and the "no edit until confirmed" wording are new.
- **Merged 2026-12-02 (workflow-loops variant):** upstream `skills/in-progress/loop-me/SKILL.md` of [mattpocock/skills](https://github.com/mattpocock/skills) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from an extracted copy of the repository; upstream marks it in progress), near-verbatim and trimmed in `references/workflow-loops-variant.md` (loop lens, vocabulary, definition of done, workspace). Adapted: the "create, edit and delete specs as grilling resolves things" step now waits for user confirmation of each decision. Not adopted: `disable-model-invocation` and `argument-hint` keys, `agents/openai.yaml`. This pack's `grilling` stays a local superset of the upstream `grilling`; none of its additions were removed.

---

## Merged from `grill-me` (2026-12-03)

# Sources — Grill Me

- Adapted from [mattpocock/skills — `skills/productivity/grill-me/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22).
- **Lapidação / integration (`Dev.-DBs-Skills`):**
  - Removed `disable-model-invocation: true` and user-only restriction so models can invoke `grill-me` autonomously within end-to-end workflows when requested.
  - Added fallback guidance for harnesses without a native `Skill` tool (Antigravity IDE, Codex, Cursor) to invoke `grilling` directly.

- **Merged 2026-12-01 (ticket 56, no source text copied):** `references/product-lens.md` takes three ideas from the ECC skill `product-lens` (ficha: ECC-skills-S04.md, section "MERGE (deltas)"): go/no-go verdict with a written brief, time-to-first-value audit, impact/confidence/ease prioritisation. Written in own words; ECC licence not re-checked, idea only. No "ja coberto" overlap found in the neighbours.

---

## Merged from `grill-with-docs` (2026-12-03)

# Sources: Grill With Docs (`grill-with-docs`)

- Upstream: [mattpocock/skills, `skills/engineering/grill-with-docs/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs) (`SKILL.md` (7 lines)). MIT License, Copyright (c) 2026 Matt Pocock. Retrieved 2026-12-02 from the extracted repository archive (read in full; the upstream `agents/` folder with harness metadata was not copied).
- Licence: the upstream text is reproduced under the MIT License; the copyright and permission notice of the upstream repository applies to it.

## Changes in this pack (`Dev.-DBs-Skills`)

- Frontmatter reduced to `name` and `description` (upstream `disable-model-invocation: true` dropped; user-invoked-only stated in the body); description rewritten in third person with a Not-for clause.
- Upstream body is one line (call `grilling` and `domain-modeling`). Written here like the pack's `grill-me` alias: call `grilling`, then `domain-modeling`, with a fallback to reading their SKILL.md when the harness has no Skill tool, and a line saying when the glossary and ADRs are written (only confirmed decisions; ADR template `adr-architecture`).
- `grilling/references/docs-variant.md` in this pack already describes the same variant; this skill is the named entry point for it.

## Not adopted

- Upstream harness metadata (`agents/openai.yaml`) and any frontmatter key other than `name` and `description`.
