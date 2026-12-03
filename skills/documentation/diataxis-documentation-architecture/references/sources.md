# Sources — Diátaxis Documentation Architecture

Every URL below was checked during skill rebuild (2026-11-27) with WebFetch.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://diataxis.fr/ | 200 OK, 2026-11-27 | Framework definition, four needs, self-reported adoption claims |
| https://diataxis.fr/start-here/ | 200 OK, 2026-11-27 | Four forms, map, compass questions, four-step workflow |
| https://diataxis.fr/tutorials/ | 200 OK, 2026-11-27 | Teacher responsibility, no side paths, no explanation, visible result per step |
| https://diataxis.fr/how-to-guides/ | 200 OK, 2026-11-27 | Goal-based titles, conditional branches, scope, what to omit |
| https://diataxis.fr/reference/ | 200 OK, 2026-11-27 | Neutrality, consistent patterns, structure mirrors the machinery, examples |
| https://diataxis.fr/explanation/ | 200 OK, 2026-11-27 | Bounded topic, why, alternatives, opinions |
| https://diataxis.fr/application/ | 200 OK, 2026-11-27 | Iterate between work and reflection |

Join-versus-split rule (thesis test, default is no new page, split on deep links, folder at the third page of a kind): adapted from a generic part of an MIT-licensed note-granularity skill of a personal note vault, rewritten for documentation pages; no text reused.

## Reading limits

Pages were read through a summarizing fetch, not verbatim. Pages on complex hierarchies, landing pages and the theory chapter were not read. The join-versus-split rule is a pack convention, not a Diátaxis rule.

## Claims not adopted as fact

- That the author explicitly warns against creating four empty top-level folders: the pages read only imply it through the iterate-from-what-exists workflow; the skill states it as a convention.
- That a tutorial must succeed on the first try with no branching "guaranteed": the source says each step should produce a comprehensible result and side paths should be left out.
- That ADRs belong in explanation: a pack convention, not a source statement.
- Earlier analogy table (driving lesson, recipe, encyclopedia): not re-confirmed on the pages read; removed.

## Merge 51 (added 2026-12-01)

Ideas only, no text copied, from the ECC v2.2.3 (MIT) observation fiche for `docs-governance` (ECC-skills-S01.md, "MERGE / REJECT (resumo)"): opt-in read-only audit over a map of document roles, and a router that picks the smallest existing skill (new section 5). The `update-docs` command had no stated delta (not adopted). Neither idea is part of Diátaxis; both are pack conventions.

## Origin: mattpocock/skills `in-progress/perfect-docs` (merged 2026-12-02)

- Source: [mattpocock/skills](https://github.com/mattpocock/skills), path `skills/in-progress/perfect-docs/` (`SKILL.md`, `learn.md`, `guides.md`, `reference.md`, `examples.md`, `links.md`, `style.md`); MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from an extracted copy of the repository. Upstream marks the skill in progress.
- Taken: the vocabulary, the three-section site (Learn, Guides, Reference) with quick starts, the learning-graph reading order and problem-first arc, the entry shape, and the five automated checks (examples, coverage, cross-links, links, redirects) plus the style review, merged into one file, `references/library-docs-site-target-state.md`, near-verbatim and trimmed (the seven upstream files become its sections).
- Not adopted: `agents/openai.yaml`. The rough mapping from Learn, Guides and Reference to the four Diátaxis forms is this pack's own reading, not a Diátaxis or upstream statement. Upstream's target (hand-written Reference, never generated) is a design choice for library sites, not a general rule; `SKILL.md` keeps "auto-generated output alone is not enough" as the pack's Diátaxis position.

---

## Merged from `writing-workflow` (2026-12-03)

# Sources: Writing Workflow

Retrieved 2026-12-02 from an extracted copy of the upstream repository (not through the live site); no URL was fetched live.

| Source | Status | What it contributed |
|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills), `skills/in-progress/writing-fragments/SKILL.md` | read in the extracted copy, 2026-12-02 | `references/fragments-explore.md` (explore phase) |
| [mattpocock/skills](https://github.com/mattpocock/skills), `skills/in-progress/writing-shape/SKILL.md` | read in the extracted copy, 2026-12-02 | `references/shape-article-by-paragraph.md` (exploit, paragraph by paragraph) |
| [mattpocock/skills](https://github.com/mattpocock/skills), `skills/in-progress/writing-beats/SKILL.md` | read in the extracted copy, 2026-12-02 | `references/beats-journey.md` (exploit, journey of beats) |

## Licence and attribution

The method text is taken from the upstream repository under its MIT License, Copyright (c) 2026 Matt Pocock; the notice is preserved here. Upstream marks all three skills as in progress, so they may change.

## Differences from upstream (`Dev.-DBs-Skills`)

- Three upstream skills merged into one router skill with one method file per phase. The Grounding section was duplicated in upstream `writing-shape` and `writing-beats`; here it is stated once in `SKILL.md` section 2, together with the shared file rules (ask the path once, re-read before every write), the pile-as-quarry rule and the out-of-scope list.
- Frontmatter reduced to `name` and `description`; upstream's `disable-model-invocation` key and `agents/openai.yaml` (display name, `allow_implicit_invocation: false`) are not taken. Upstream descriptions were one-line labels ("Writing, explore: ..."); the router description carries the real user phrasing and the near-miss boundaries.
- XML-style `<what-to-do>` and `<supporting-info>` wrappers dropped in favour of Markdown headings; the "choose between shape and beats" guidance in `SKILL.md` section 1 is this pack's, not upstream's.
- "Grilling session" now names the pack skill `grilling`.

## Reading limits

Only the three upstream `SKILL.md` files were read; no upstream history, issues or examples were consulted.

## Claims not adopted as fact

The upstream claims about the value of leading words and of grounding every concept are the author's craft advice, not measured here.
