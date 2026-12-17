# Sources: mermaid-diagram

Read before reusing text from this skill or changing what it claims.

| Source | Read | Contributed | Kept out |
|---|---|---|---|
| A workspace skill `mermaid-diagram` written by the owner for an engineering documentation workspace (one SKILL.md plus a sources note) | 2026-12-10, in full | The "does it earn its place" gate (order, exchange, lifecycle, relations, decision path; more than about eight lines of prose), type choice by what the reader must see, drawing rules (fence only, one idea, short ids, quoted labels, no HTML or init or click, colour never alone, lead-in sentence, verified facts only, placeholders, edit instead of fork), "say which check ran" | Everything specific to that workspace: its documentation rule numbers, its tooling and render scripts, its page-language policy, its product names and diagram catalog |
| Two project copies of a skill `mermaid` written by the owner (one a strict superset of the other), adapted by the owner from the official Mermaid Chart VS Code extension, which the source states is MIT-licensed | 2026-12-10, in full; the two copies differ by two checklist lines | Per-type keyword table and syntax notes, frontmatter and theme rules, recipes by source, validation ladder, repair loop, semantic-preservation rules, two gotchas (a label that starts with a number and a period was reported to fail as a Markdown list; Obsidian ships an older engine) | The extension's account-bound features (the source already left them out); all project-specific content of the two source projects; no creative-writing material was used |
| The official Mermaid Chart VS Code extension, `vscode-mermaid-chart` v2.8.4, an archive from the owner (repository snapshot `3ee25ed`, 200 files; MIT, **LICENSE read**: "MIT License", "Copyright (c) 2023 Mermaid Chart") | 2026-12-10, key files by a subagent (package.json, the AI tools and validator, the repair and improvement flows, frontmatter, constants, preview, README, changelog); nothing was run | The loop of tools (syntax docs, validator, preview) as advisory text, the validator being **parse-only**, the improve flow's two variants with disjoint toolsets, the mandatory semantic-preservation list, theme-variable rules (`base` only, hex only), extension defaults for size and edge limits, the viewer's error strings, the type keyword list | Login gating, cloud sync, AI credits and telemetry (account-bound), its own themes (`mc`, `neo`, `redux`), the vendor fork of the engine, its embedded prompts and syntax reference (text not copied; parts may be fork-specific), the server-side repair and generation prompts (not in the archive) |

## Licences and attribution

The owner's own skills are integrated with the owner's consent. The method they adapt comes from the official Mermaid Chart VS Code extension, whose `LICENSE` was read on 2026-12-10: "MIT License", "Copyright (c) 2023 Mermaid Chart". This pack restates ideas and syntax facts in its own words (no file or prompt text of the extension is bundled) and lists the upstream in `NOTICE.md`.

## Verification, 2026-12-10

Mermaid 12.4.1 installed in a throwaway folder outside the repository and run headless under jsdom (parser only, `mermaid.parse`; nothing was rendered, so layout, theme and `<br/>` rendering are untested):

- A smoke test of 33 snippets (every type keyword of the syntax reference, the beta ones, semantic shapes, a layout-engine frontmatter, sequence blocks and arrows, class, ER and state syntax, frontmatter theming, a legacy init directive) all **parse** on 12.4.1; the negative control (a subgraph never closed) fails as it should. A parse is not a render: an `a---oops` style edge-marker misread is silent at parse level.
- The three fenced examples of this skill (the class-role flowchart, the themed frontmatter flowchart, the contrast palette) **parse**.
- A flowchart node with the bare id `end` **fails to parse**; the same word inside a quoted label parses. This confirms the reserved-word rule.
- `[1. Prologue]` (bare or quoted), `[1.Prologue]`, a quoted `(1) Prologue` and a quoted `<br/>` label all **parse**: the numbered-label failure reported in the source projects was **not reproduced** at parse level, so `SKILL.md` words it as a report, not a fact.

## Claims to treat with caution

- The syntax notes (keywords, semantic shapes, beta types, size limits, theme names) come from the source skills and were **not rendered here against a pinned Mermaid version**; confirm against the renderer in use.
- The size figures (a text size of 50,000 characters and 500 edges as stock defaults; larger limits in the extension) are the source's statements.
- The extension does not mention the numbered-label failure, label markdown or older engines in any host (a search of its README, changelog and source found nothing), so that gotcha rests on the owner's Obsidian projects alone. The extension's validator is parse-only, its generate-validate-preview loop is enforced only by the wording of its tool descriptions (no retry cap in the repository), and its embedded syntax reference may contain fork-specific or wrong spellings (for example a bidirectional arrow written differently from stock), which is one reason it was not copied.
- The 12-node and 7-participant limit of the portable profile and the "more than about eight lines of prose" gate are the owner's conventions, not Mermaid rules.

## Reading limits

Nothing from the two source projects other than their `mermaid` skill folders was opened.
