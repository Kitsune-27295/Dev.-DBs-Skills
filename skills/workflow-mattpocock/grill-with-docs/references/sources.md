# Sources: Grill With Docs (`grill-with-docs`)

- Upstream: [mattpocock/skills, `skills/engineering/grill-with-docs/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs) (`SKILL.md` (7 lines)). MIT License, Copyright (c) 2026 Matt Pocock. Retrieved 2026-12-02 from the extracted repository archive (read in full; the upstream `agents/` folder with harness metadata was not copied).
- Licence: the upstream text is reproduced under the MIT License; the copyright and permission notice of the upstream repository applies to it.

## Changes in this pack (`Dev.-DBs-Skills`)

- Frontmatter reduced to `name` and `description` (upstream `disable-model-invocation: true` dropped; user-invoked-only stated in the body); description rewritten in third person with a Not-for clause.
- Upstream body is one line (call `grilling` and `domain-modeling`). Written here like the pack's `grill-me` alias: call `grilling`, then `domain-modeling`, with a fallback to reading their SKILL.md when the harness has no Skill tool, and a line saying when the glossary and ADRs are written (only confirmed decisions; ADR template `adr-architecture`).
- `grilling/references/docs-variant.md` in this pack already describes the same variant; this skill is the named entry point for it.

## Not adopted

- Upstream harness metadata (`agents/openai.yaml`) and any frontmatter key other than `name` and `description`.
