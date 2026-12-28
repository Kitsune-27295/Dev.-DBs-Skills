# Sources

| Upstream path (under `upstream/`) | Contributed | Not adopted, and why |
|---|---|---|
| `superpowers/skills/brainstorming/SKILL.md` | sizing, look before asking, one question at a time, play back intent, approaches, design contents, approval | hard gate without exceptions (user delegation can replace it for reversible work); fixed directory and commit of the design (project rules decide) |
| `superpowers/skills/brainstorming/builder-check-prompt.md` | fresh builder review and sorting of its questions | the literal prompt |
| `superpowers/skills/brainstorming/visual-companion.md` | show rather than describe | per-host launch notes beyond the generic background-process rule |
| `pstack/skills/architect/SKILL.md` | two shapes; one owner per state; callers know least | nothing |
| `pstack/skills/in-your-own-words/SKILL.md` | restating goal and problem | nothing |
| `pstack/skills/principle-experience-first/SKILL.md` | consumer's experience decides | nothing material |
| `pstack/skills/principle-exhaust-the-design-space/SKILL.md` | competing prototypes for unprecedented choices | nothing |
| `pstack/skills/poteto-mode/playbooks/prototype.md` | `references/prototypes.md` | tool-specific capture and playbook routing |

Licence: both upstream repositories are MIT; their copyright notices are in each repository's `LICENSE` under `upstream/`. Text here is rewritten.

## Later additions (paths from the repository root)

Ideas restated in new words; no text or code copied.

| Path | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/documentation/official-docs-research/` | `references/external-api-lookup.md` | MIT (repository `LICENSE`) |
| `archive/skills/01-dev/documentation/technical-writing/references/adr-and-living-docs.md` | when a decision earns a record, fields, lifecycle | MIT (repository `LICENSE`) |
| `upstream/ecc/skills/intent-driven-development/SKILL.md` | acceptance criteria, forbidden side effect, rules not inferred from code | MIT |
| `upstream/ecc/skills/contract-first/SKILL.md` | one authoritative contract, changed first, both sides verified | MIT |

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/documentation-lookup/SKILL.md`: strip secrets from queries.

## Parity with upstream (2026-12-28)

MIT. Licences: `upstream/superpowers/LICENSE`, `upstream/pstack/LICENSE`.

| Path (under `upstream/`) | Contributed |
|---|---|
| `superpowers/skills/brainstorming/SKILL.md` | `references/conversation.md`, offer rules of the companion |
| `superpowers/skills/brainstorming/builder-check-prompt.md` | `references/builder-check.md` |
| `superpowers/skills/brainstorming/visual-companion.md` | `references/visual-companion.md`, `references/companion-server.md` |
| `superpowers/skills/brainstorming/scripts/` | `scripts/`, vendored and modified; see `scripts/UPSTREAM.md` |
| `pstack/skills/make-bot-ui/SKILL.md` | `references/webhook-ui.md` |
| `pstack/skills/architect/SKILL.md` | competing candidates, staying with the design |
| `pstack/skills/principle-experience-first/SKILL.md` | interface details, build order against target |

## Methods from mattpocock/skills (2026-12-28)

MIT (`upstream/mattpocock-skills/LICENSE`). Restated in own words. Paths under `upstream/mattpocock-skills/skills/`.

| Path | Contributed, and what was not adopted |
|---|---|
| `engineering/grill-with-docs/SKILL.md`, `engineering/grill-with-docs/agents/openai.yaml` | `references/interviews-and-questionnaires.md`: an interview that leaves a glossary and records. The manifest contributed nothing |
| `productivity/grill-me/SKILL.md`, `productivity/grill-me/agents/openai.yaml` | Same file: the interview that saves nothing. Both skills only call an interview skill that was not among these sources. The manifest contributed nothing |
| `productivity/to-questionnaire/SKILL.md`, `productivity/to-questionnaire/agents/openai.yaml` | Same file: interview about the send, document structure. Not adopted: the fixed file name; the manifest contributed nothing |
