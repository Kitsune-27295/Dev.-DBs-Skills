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
