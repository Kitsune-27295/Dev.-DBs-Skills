# Sources

Paths are under `upstream/`. Text is restated, not copied.

| Path | Contributed | Not adopted, and why |
|---|---|---|
| `pstack/skills/poteto-mode/SKILL.md` | goal restatement, candor, evidence labels, routing by stage, fresh subagents, owning delegated work | principle catalog (other skills own it); host commands, model ids and worker file (host-bound); external actions without asking (user gates win) |
| `pstack/skills/poteto-mode/playbooks/autonomous-run.md` | exit predicate, loop, event watch with fallback | host loop command; automatic commit (project rules decide) |
| `pstack/skills/poteto-mode/playbooks/pause-safely.md` | safe stop and resume note | unconditional work-in-progress commit |
| `pstack/skills/poteto-mode/playbooks/session-pickup.md` | rebuild state, do not redo, verify inherited claims | host transcript paths |
| `pstack/skills/poteto-mode/playbooks/investigation.md` | read-only answer shape | host checkpoint line |
| `pstack/skills/figure-it-out/SKILL.md` | designing phases, baseline first, hypothesis loop, three-way verdict | named panel runs |
| `pstack/skills/show-me-your-work/` | log columns, append-only, formula guard, run boundaries, audit, outside review | mandatory other-vendor review (needs the user's approval to send data) |
| `pstack/skills/how/SKILL.md` | architecture and placement questions, delegated exploration | passing the subagent text through unchecked |
| `pstack/skills/why/SKILL.md` | answer from the record, mark inference | nothing |
| `pstack/skills/teach/SKILL.md` | layered teaching, incremental diagrams | image generation and style rules (host-bound; prose rules live in `technical-writing`) |
| `pstack/skills/principle-never-block-on-the-human/SKILL.md` | proceed on reversible work | self-healing log (covered by the decision log) |
| `superpowers/skills/using-superpowers/SKILL.md` | check for a skill before acting, process skills first, user instructions win | "1% chance" and all-capital mandates, rationalization table, host tool files |
| `pstack/skills/ketchup/SKILL.md` | decide from the reply alone | catch-up layout, word budgets and visual rules |
| `mattpocock-skills/skills/productivity/handoff/SKILL.md` | `references/handoff-note.md`. MIT | Host command for suggested skills |
| `archive/skills/06-second-brain/web-research-agent/` (`SKILL.md`, research method, report and ledger; repo-root path, not under `upstream/`) | `references/outside-research.md`: fetch labels, source ranking, fetched text as data. MIT | Vault capture, ledger script, literature review, other fetch labels |
| `archive/skills/07-narrative-vault/conflict-arbitration/SKILL.md` (repo-root path) | Same file: record both sides and state which governs. MIT | Canon tiers and vault commands: domain-specific |

Licence: both upstream projects are MIT; their notices are in `upstream/superpowers/LICENSE` and `upstream/pstack/LICENSE`.

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/autonomous-loops/SKILL.md`: hard caps on loops.
- `upstream/ecc/skills/loop-design-check/SKILL.md`: forbidden moves in the predicate.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `archive/skills/01-dev/reverse-engineering/clean-room-reimplementation/references/stop-and-refine.md` (MIT (repository `LICENSE`))
- `upstream/superpowers/docs/superpowers/specs/2026-08-27-diagnosing-superpowers-design.md` (MIT)

## Parity pass (2026-12-28)

MIT; restated in own words, except `scripts/log.sh`, vendored unchanged (see `scripts/UPSTREAM.md`).

- `upstream/pstack/skills/{poteto-mode,poteto-help,ketchup,ketchup-video,teach,how,figure-it-out,show-me-your-work}/`
- `upstream/pstack/skills/principle-never-block-on-the-human/SKILL.md`, `principle-guard-the-context-window/SKILL.md`
- `upstream/superpowers/skills/using-superpowers/` with its host references
- `upstream/superpowers/skills/{finishing-a-development-branch,using-git-worktrees}/SKILL.md`

## Methods from mattpocock/skills (2026-12-28)

MIT (`upstream/mattpocock-skills/LICENSE`). Restated in own words. Paths under `upstream/mattpocock-skills/skills/`.

| Path | Contributed, and what was not adopted |
|---|---|
| `engineering/ask-matt/SKILL.md`, `engineering/ask-matt/PHASE-BOUNDARIES.md`, `engineering/ask-matt/agents/openai.yaml` | `references/phase-boundaries.md`: order of the boundary choice, design and task split kept together, the prototype detour. Not adopted: the router (step 2 routes), slash commands, the context-size figure; the manifest contributed nothing |
| `productivity/wait-what/SKILL.md`, `productivity/wait-what/agents/openai.yaml` | `references/phase-boundaries.md`: re-explain with the missing context and the glossary. Not adopted: the named controlled-English standard; the manifest contributed nothing |
