# Sources: Improve Codebase Architecture (`improve-codebase-architecture`)

- Upstream: [mattpocock/skills, `skills/engineering/improve-codebase-architecture/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) (`SKILL.md`, `HTML-REPORT.md`). MIT License, Copyright (c) 2026 Matt Pocock. Retrieved 2026-12-02 from the extracted repository archive (read in full; the upstream `agents/` folder with harness metadata was not copied).
- Licence: the upstream text is reproduced under the MIT License; the copyright and permission notice of the upstream repository applies to it.

## Changes in this pack (`Dev.-DBs-Skills`)

- Frontmatter reduced to `name` and `description` (upstream `disable-model-invocation: true` dropped; user-invoked-only stated in the body); description rewritten in third person with a Not-for clause.
- Body unchanged apart from the user-invoked-only sentence and the appended Sources link. It already calls the pack skills `codebase-design`, `grilling` and `domain-modeling`.
- `HTML-REPORT.md` is unchanged. It loads Tailwind and Mermaid from CDNs as upstream does (Mermaid by major version `@11`, Tailwind unpinned): pin exact versions if the report is published anywhere other than a local temp file.

## Not adopted

- Upstream harness metadata (`agents/openai.yaml`) and any frontmatter key other than `name` and `description`.
