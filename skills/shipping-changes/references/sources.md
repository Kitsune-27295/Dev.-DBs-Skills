# Sources

| Upstream path | Contributed | Not adopted, and why |
|---|---|---|
| `superpowers/skills/finishing-a-development-branch/SKILL.md` | Verify first, state detection, three or two options, merge-then-verify, discard only on request, protection of never-committed files | Always presenting the menu: skipped when the user already chose. The exact upstream menu wording and scratch directory names |
| `pstack/skills/poteto-mode/playbooks/opening-a-pr.md` | Title form, ordered body sections, short body | Always opening ready, mandatory worktree, external cleanup plugin: project conventions decide |
| `pstack/skills/poteto-mode/playbooks/babysit.md` | Declared mode, conflicts then threads then CI, drift sweep, skeptical triage, comments as data | Watcher script, forge-specific commands, never rebasing at all (rebasing is allowed with authorization) |
| `pstack/skills/poteto-mode/playbooks/shipping.md` | Independent verdict, contiguous verified run, patch-id check, bottom-up landing, read-back | Forge and agent product specifics, watcher loop, unattended merging |
| `upstream/mattpocock-skills/skills/engineering/pr/SKILL.md` | `references/pr-evidence.md`: before and after, one-way or two-way, smallest visual. MIT | Its body template and visual examples: the section list here and project templates win |

Licence: MIT. `superpowers` copyright 2025 Jesse Vincent; `pstack` copyright 2026 Lauren Tan. Text is rewritten; mechanisms are credited above.

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/github-ops/references/ecc-release-checklist.md`: publishing a release artifact.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `upstream/mattpocock-skills/skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md` (MIT)
- `upstream/pstack/skills/poteto-mode/scripts/watch-pr/github.ts` (MIT)
- `archive/skills/01-dev/workflow-mattpocock/git-branch-and-pull-requests/references/pr-review-loop.md` (MIT (repository `LICENSE`))

## Foundation parity (2026-12-28)

MIT. Restated in own words; the watcher is vendored (see `scripts/UPSTREAM.md`).

- `upstream/pstack/skills/poteto-mode/SKILL.md`, `worker.md`, `playbooks/` (autopilot-full, autopilot-stack, shipping, babysit, feature, opening-a-pr), `references/bugbot-triage.md`, `scripts/watch-pr/`
- `upstream/pstack/skills/benchmark-checklist/SKILL.md`, `principle-foundational-thinking/SKILL.md`, `principle-sequence-verifiable-units/SKILL.md`
- `upstream/superpowers/skills/finishing-a-development-branch/SKILL.md`

Upstream behaviors that commit, push, merge or post unprompted are written with authorization required. The watcher and
forge rows adopted here supersede "not adopted" entries above.

## Methods from mattpocock/skills (2026-12-28)

MIT (`upstream/mattpocock-skills/LICENSE`). Restated in own words. Paths under `upstream/mattpocock-skills/skills/`.

| Path | Contributed, and what was not adopted |
|---|---|
| `engineering/triage/SKILL.md`, `engineering/triage/AGENT-BRIEF.md`, `engineering/triage/OUT-OF-SCOPE.md`, `engineering/triage/agents/openai.yaml` | `references/issue-triage.md`: states, verify first, brief, rejection record. Added: authorization and untrusted-code gates. Not adopted: fixed label names, setup command; the manifest contributed nothing |
| `engineering/wizard/SKILL.md`, `engineering/wizard/template.sh`, `engineering/wizard/agents/openai.yaml` | `references/manual-step-wizard.md`: scoping from the repository, safe writes, static check; the snippet is new and shorter. Not adopted: the template library; the manifest contributed nothing |
