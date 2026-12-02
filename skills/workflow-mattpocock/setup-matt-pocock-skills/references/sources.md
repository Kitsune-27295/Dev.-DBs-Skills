# Sources — Setup Matt Pocock's Skills

- Upstream base: [mattpocock/skills — `skills/engineering/setup-matt-pocock-skills/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/setup-matt-pocock-skills) (`SKILL.md`, `domain.md`, `issue-tracker-github.md`, `issue-tracker-gitlab.md`, `issue-tracker-local.md`, `triage-labels.md`, MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22, including `CONTEXT.md` -> `GLOSSARY.md` convention and `gh repo view`/`glab repo view` verification).
- **Lapidação / integration (`Dev.-DBs-Skills`):**
  - Removed `disable-model-invocation: true` so agents can invoke `setup-matt-pocock-skills` autonomously when bootstrapping workflow configuration.
  - Linked `docs/adr/` and `GLOSSARY-MAP.md` layout cleanly to `adr-architecture`, `ddd-domain-heuristics-debiasing`, `solid-principles`, and `repository-root-monorepo-architecture`.
  - Handled `@AGENTS.md` delegation awareness when selecting between `AGENTS.md` and `CLAUDE.md`.

## Wave 2 (added 2026-12-02): tracker docs merged with upstream

Source: mattpocock/skills `skills/engineering/setup-matt-pocock-skills/{SKILL,domain,issue-tracker-github,issue-tracker-gitlab,issue-tracker-local}.md`, MIT, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from the extracted repository archive, each file diffed against the pack folder and merged, not overwritten.

- Taken (upstream text, small edits): the three "Wayfinding operations" sections (map issue labelled `wayfinder:map`, sub-issue children, `wayfinder:<type>` labels, frontier queries, `gh --blocked-by` and `--add-blocked-by`, open-blocker counting, GitLab linked issues, `/blocked_by` quick action with its Premium/Ultimate limit, optional epics, local `map.md` pointer); the GitHub guards (file only into the user's own repo and check `gh repo view` in forks, `gh issue close --comment` on a closed issue drops the comment, `gh pr view --comments` off a TTY omits the body); the SKILL nuances (monorepo signals rare, PR-surface flag can be flipped later, `bug:triage` label override example); the "term not in the glossary is a signal" rule in `domain.md`.
- Kept from the pack (deliberate): `glab mr list -F json` for merge requests (upstream uses `-O json`; unverified for MRs), the `AGENTS.md` versus `CLAUDE.md` delegation rule, cross-links to `adr-architecture` and `ddd-domain-heuristics-debiasing`; the section name now matches what `wayfinder` reads.
- `domain.md`: the ADR-conflict sentence now points at `domain-modeling` ADR-FORMAT (replace by default) instead of an unconditional supersede rule.
- Not taken: `disable-model-invocation` and the upstream `agents/` metadata.
