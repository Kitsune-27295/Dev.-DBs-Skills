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
