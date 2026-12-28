# Pack synthesis for `technical-writing`

Pack additions on top of the pstack `technical-writing` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Drafting workflow (mattpocock/skills writing-fragments, writing-shape, writing-beats, pr; MIT)

- **Explore, then exploit:** first gather raw fragments with no outline (coining crisp leading words); then shape the piece paragraph by paragraph against the 5 format axes (prose vs list, inline vs callout, table vs repeated structure, quote vs paraphrase, code block vs inline), or order it as beats enforcing the **concept-grounding invariant** (`Prerequisite` vs `Introduced`: never lean on an ungrounded concept).
- **PR evidence & risk sections:** include `## Evidence` tiered by strength (Screenshots S-tier, Execution output A-tier) and `## Merge Danger` (`Door: one-way vs two-way` + `Blast Radius`).

## Library documentation (mattpocock/skills perfect-docs; MIT)

- Keep strict 3-way ownership across Learn, Guides, and Reference with a Quick start per Mode before Learn, ban **forward mentions** (referencing a concept before its home creates a learning-graph cycle), use collapsible `Aside` / `Fold` blocks for setup noise, check snippets against real exports, document 100% of public exports, and add redirects for every moved URL.

## Co-authoring with the user (anthropics/skills doc-coauthoring; ideas only, own words)

When the facts for a substantial document live in the user's head: gather context, build section by section, then test with a no-context reader. Read `references/doc-coauthoring-workflow.md`. Trigger and output evals for this addition: `references/trigger-evals.md`.

## Verification artifacts in PRs

A PR body can cite verification artifacts (`create-verification-skill`, `statechart`) instead of describing the proof in prose.

## Codebase onboarding & API reference generation (`code-documentation`, `acquire-codebase-knowledge`)

Read [`codebase-and-api-docs.md`](codebase-and-api-docs.md) when mapping an entire codebase into `README.md`, public API reference docs, onboarding architecture/stack/testing inventories, or release changelogs with strict `[TODO]` / `[ASK USER]` evidence markers.

## Additional Guides
- [`codebase-and-api-docs.md`](codebase-and-api-docs.md)
- [`doc-coauthoring-workflow.md`](doc-coauthoring-workflow.md)

## Review, translation and citation references

- Read [`copyedit-report.md`](copyedit-report.md) when asked to proofread or check the grammar, logic or flow of a draft: findings with location, original, fix and reason, never a rewrite. Ideas from `phuryn/pm-skills` `grammar-check` (MIT), restated in own words.
- Read [`translation-lifecycle.md`](translation-lifecycle.md) when docs must exist in several languages or a translated page must stay current: glossary first, what stays untranslated, locale checks, review, cross-page consistency, source-version states. Ideas from `kostja94/marketing-skills` `translation` (MIT), restated in own words.
- Read [`citation-integrity-gate.md`](citation-integrity-gate.md) before a document with references is sent: every cited claim traced to a source that was opened, with verdicts for wrong, weak, unverifiable and fabricated entries. Ideas only, from a `research-proposal` summary; the origin and licence are unknown, so nothing was fetched or copied.
- Trigger and output evals for these three: `trigger-evals.md`.

## Decision records and living docs (ECC v2.2.3 `architecture-decision-records`, `living-docs-governance`; MIT, own words)

Read [`adr-and-living-docs.md`](adr-and-living-docs.md) when recording or looking up an architecture decision (ADR format, numbering, approval before writing, statuses and supersession, the index), when a design reverses a recorded decision, or when a long-lived repo's docs drift: four roles (constitution, map, status with a delete zone, history), one owner per fact, docs treated as evidence. Provenance: `NOTICE.md` section 20.
- [`scholarly-work-review-rubric.md`](scholarly-work-review-rubric.md): a nine-dimension rubric and report shape for reviewing a paper, proposal, thesis chapter or literature review (the citation check itself stays in `citation-integrity-gate.md`).
