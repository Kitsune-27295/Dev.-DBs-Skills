# Sources: Implement Spec (`implement-spec`)

- Upstream: [mattpocock/skills, `skills/engineering/implement-spec/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/implement-spec) (`SKILL.md`). MIT License, Copyright (c) 2026 Matt Pocock. Retrieved 2026-12-02 from the extracted repository archive (read in full; the upstream `agents/` folder with harness metadata was not copied).
- Licence: the upstream text is reproduced under the MIT License; the copyright and permission notice of the upstream repository applies to it.

## Changes in this pack (`Dev.-DBs-Skills`)

- Frontmatter reduced to `name` and `description` (upstream `disable-model-invocation: true` dropped; user-invoked-only stated in the body); description rewritten in third person with a Not-for clause.
- Body adds the user-invoked-only sentence and one line telling the agent to set `model` and `effort` on every subagent call (`model-effort-routing`). The 9 steps are verbatim.
- The pack's `implement` skill already carries a shorter paraphrase of this loop in `implement/references/orchestrating-a-spec-by-task-graph.md`; this skill is the full upstream text as its own entry point.

## Not adopted

- Upstream harness metadata (`agents/openai.yaml`) and any frontmatter key other than `name` and `description`.
