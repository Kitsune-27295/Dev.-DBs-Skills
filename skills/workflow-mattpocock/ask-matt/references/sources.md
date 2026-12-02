# Sources: Ask Matt (`ask-matt`)

- Upstream: [mattpocock/skills, `skills/engineering/ask-matt/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/ask-matt) (`SKILL.md`, `PHASE-BOUNDARIES.md`). MIT License, Copyright (c) 2026 Matt Pocock. Retrieved 2026-12-02 from the extracted repository archive (read in full; the upstream `agents/` folder with harness metadata was not copied).
- Licence: the upstream text is reproduced under the MIT License; the copyright and permission notice of the upstream repository applies to it.

## Changes in this pack (`Dev.-DBs-Skills`)

- Frontmatter reduced to `name` and `description` (upstream `disable-model-invocation: true` dropped; the user-invoked-only rule is stated in the body instead); description rewritten in third person with a Not-for clause.
- Body adds one sentence saying the router covers the skills of this pack, and a line listing `/software-factory`, `/migrate-to-shoehorn` and `/scaffold-exercises` under Standalone.
- Upstream `/pr`, `/research` and `/writing-for-agents` are fused into pack skills (`git-commits-and-prs`, `deep-web-research`, `skill-creation-workflow`); the writing trio (`writing-fragments`, `writing-shape`, `writing-beats`) into `writing-workflow`. The router names them (wave 2, 2026-12-02; earlier text said "not shipped").
- `PHASE-BOUNDARIES.md` is unchanged. Sources link appended.

## Not adopted

- Upstream harness metadata (`agents/openai.yaml`) and any frontmatter key other than `name` and `description`.
