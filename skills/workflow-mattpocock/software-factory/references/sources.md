# Sources: Software Factory (`software-factory`)

- Upstream: [mattpocock/skills, `skills/in-progress/software-factory/`](https://github.com/mattpocock/skills/tree/main/skills/in-progress/software-factory) (`SKILL.md`, `EXAMPLE-TASKS.md`, `GIT-HOSTS.md`, `OBSERVABILITY-PLATFORMS.md`, `RUNNERS.md`, `TICKET-TRACKERS.md`). MIT License, Copyright (c) 2026 Matt Pocock. Retrieved 2026-12-02 from the extracted repository archive (read in full; the upstream `agents/` folder with harness metadata was not copied).
- Licence: the upstream text is reproduced under the MIT License; the copyright and permission notice of the upstream repository applies to it.

## Changes in this pack (`Dev.-DBs-Skills`)

- Frontmatter reduced to `name` and `description` (upstream `disable-model-invocation: true` dropped; user-invoked-only stated in the body); description rewritten in third person with a Not-for clause.
- Body adds the user-invoked-only sentence, a note that upstream keeps this skill under `in-progress` and that the slot surveys are dated 2026-10, and the Sources link. The five supporting files are verbatim (their external product links are upstream's, not re-checked here).

## Not adopted

- Upstream harness metadata (`agents/openai.yaml`) and any frontmatter key other than `name` and `description`.

## 2026-12-07: foundations before automation

| Source | Status / date | What it contributed |
|---|---|---|
| Lauren Tan (SpaceXSI), AI Engineer talk "All Code Is Slop (Except Mine)", https://www.youtube.com/watch?v=O_zcc6Xl12g | Transcript pasted by the owner and read 2026-12-07; not re-fetched | [foundations-before-automation.md](foundations-before-automation.md): the trust pyramid as an order of effort, the correction ladder, the copy-the-codebase risk, foundations before automation, review by verification artifacts. |

Not adopted as fact: the figures (about 11,000 PRs in a month, a revert rate near 0.5%, 227 contributors, 70% of tokens on verification) are self-reported by an employee of the company that sells the tool; the 70% is a quoted tweet; none independently verified. A revert rate misses defects nobody reverted. Reduced human review and auto-merged fix PRs are not adopted for tenant isolation, money or secret code. Banning 99% of comments is a team choice. TLA+, Lean and property-based UI tests are experimental in the talk. Results depend on the model and the codebase.
