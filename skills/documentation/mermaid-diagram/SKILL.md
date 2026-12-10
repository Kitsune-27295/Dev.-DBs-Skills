---
name: mermaid-diagram
description: "Decides whether a Mermaid diagram earns its place beside prose, then drafts, validates, repairs and edits syntax-correct diagrams (flowchart, sequence, state, ER, class, C4, architecture, timeline and more) from requirements or from verified source, with target profiles for portable Markdown, Obsidian and the full engine. Not for statistical or data charts, explorable HTML architecture maps, or the prose around the diagram (`technical-writing`). Use when a doc, spec, ADR, runbook, README or note explains a flow, sequence, lifecycle, schema or decision path in dense prose, when asked to draw, convert or beautify a diagram, or when a Mermaid block fails to render or needs a cleaner layout."
---

# Mermaid Diagram

One idea: **draw a small diagram only when it shows a structure faster than the prose beside it, build it from verified facts, and say which check proved it renders.**

> **Scope boundary:** the surrounding prose: `technical-writing`, `unslop`. Charts of data and standalone explorable architecture maps are other tools. A project's own diagram policy (a docs rule) wins over the defaults here.

## Use cases

| Task or symptom | Go to |
|---|---|
| "Should this be a diagram or a table?" | Step 1 |
| "Draw the flow / sequence / lifecycle / schema" | Steps 2 to 5 and the syntax reference |
| "Make a diagram from this code or schema" | Step 4 and the recipes reference |
| "This Mermaid block does not render" | Step 6 (repair) |
| "Improve or restyle this diagram without changing it" | Step 7 (semantic preservation) |

## 1. Does it earn its place?

Draw only when **both** hold:

1. The content is an **order** (steps, a cycle, a deploy sequence), an **exchange** (who calls whom), a **lifecycle** (states and transitions), a **set of relations** (tables, modules) or a **decision path** (branching rules).
2. Saying it in words takes more than about eight lines, or makes the reader hold the order in memory.

Otherwise use a table (comparisons) or a short list (independent items). Fewer than three relationships, a shallow hierarchy, or a reader who needs exact values all point to prose or a table. A diagram never holds a fact alone: names, numbers, commands and dates stay once in the prose; the diagram shows the shape. If the diagram is not faster to read than the text it accompanies, delete it.

## 2. Pick the target profile

The renderer decides what is safe. When it is unknown, use the first row.

| Profile | When | Constraints |
|---|---|---|
| **Portable Markdown** (GitHub and most docs sites) | default | Fenced block; no HTML, no `click`, no `%%{init}` directive; at most 12 nodes (7 participants); core types only (flowchart, sequence, state, ER, class, timeline); default theme |
| **Obsidian note** | a vault note | An older, stricter engine: no beta types, avoid `<br/>`, no label that starts with a number and a period (reported to fail as a list); check the Obsidian preview |
| **Full engine** (a CLI renderer, the live editor, a site you control) | you set the renderer version | Any type, frontmatter themes, a layout engine only if registered; split past about 30 nodes into subgraphs or several diagrams |

## 3. Pick the type

Keep to what the reader must see; do not default to a flowchart.

| The reader must see | Type |
|---|---|
| Who calls whom, in order | `sequenceDiagram` |
| A pipeline, cycle or step order | `flowchart LR` (time) or `TD` (hierarchy) |
| States and the events between them | `stateDiagram-v2` |
| Tables and their relations | `erDiagram` |
| Modules, classes, interfaces | `classDiagram` |
| A choice that branches | `flowchart TD` with `{decision}` nodes |
| Few dated events in order | `timeline` (a table if fewer than four) |

The full list (C4, architecture, block, gantt, git graph, mindmap, journey, quadrant, sankey and others) and the per-type syntax are in [references/syntax-by-type.md](references/syntax-by-type.md) (read when the type is not in this table or the syntax is in doubt). Avoid mindmap, gantt and pie unless there is a clear reason.

## 4. Draft from verified facts

1. **Inventory first:** list every entity, actor, state or step and every relationship before writing syntax. For code or a schema, read the real files and grep every identifier; recipes by source: [references/source-recipes-and-validation.md](references/source-recipes-and-validation.md) (read for diagrams from code, IaC, schemas or manifests).
2. Every node must trace to a file, a config key or a documented fact. Mark inferences in a `%%` comment, label prospective designs as proposals, and say so when a source is missing instead of filling the gap.
3. Use placeholders for real values (`<tenant-id>`), never secrets, customer names or addresses.
4. Place the block right after a lead-in sentence that says what the reader will see; do not repeat the diagram in words below it. Match the page's language and keep identifiers, paths and commands in English.
5. Edit an existing source rather than forking a second copy.

## 5. Drawing rules

1. **A fenced `mermaid` block only.** Never box-drawing or ASCII art, and never an image whose source is lost.
2. **One idea per diagram**, within the profile's size limit; a larger scope becomes two diagrams joined by a sentence.
3. **Short ASCII ids, quoted labels:** `close_day["Close yesterday (per company)"]`. Quote any label with spaces, parentheses, brackets, colons, slashes or accents.
4. **Reserved words:** an id `end` breaks flowcharts (use `done` or `End`); an id that starts with `o` or `x` right after `---` can read as an edge marker.
5. **Colour never carries meaning alone.** At most three semantic classes, stroke only, and the label says the same thing:

   ```mermaid
   flowchart LR
       classDef ok stroke:#16a34a,stroke-width:2px;
       classDef bad stroke:#dc2626,stroke-width:2px;
       closed["Day closed"]:::ok --> shown["Shown in the report"]:::ok
       failed["Close failed (retry)"]:::bad
   ```

6. **Stable ids, human labels:** keep existing ids when editing; display text lives in the label.
7. Comments use `%% text` on their own line.

## 6. Validate and repair

Run the strongest check available and **say which one ran**:

1. A real parser or renderer (a Mermaid CLI, the project's linter or preview, the live editor): a non-zero exit or an error message is the result. Nothing is verified until a command has run.
2. Otherwise the manual checklist in [references/source-recipes-and-validation.md](references/source-recipes-and-validation.md), stated plainly as "not rendered".

A parse check does not catch failures that only appear when the diagram is drawn (the official editor extension's own validator is parse-only), so say "parsed" and "rendered" as two different results.

To repair: reproduce the first reported error, fix the smallest cause (unquoted label, reserved `end`, wrong arrow for the type, unbalanced block, frontmatter not first), validate again, repeat, for at most three attempts; then report the last error and the last version that parsed instead of looping. Do not rewrite the diagram to fix one line. A fenced block renders in Markdown viewers but an HTML page draws nothing unless Mermaid is loaded: check the page, not only the source.

## 7. Edit without changing meaning

When improving layout or style, keep the diagram type and every node, participant, state, class and edge, plus labels, multiplicity, transition text and message order. Omit something only to fix an obvious duplicate or a syntax error, and say so. Do not merge distinct concepts, split one, or flatten a hierarchy. ER (the highest risk): never change cardinality markers, line style or relationship labels; only direction and spacing may change. Class: keep members, visibility, stereotypes and multiplicity. Flowchart: never rewire an edge. Sequence: never reorder messages. State: keep composite states and separators. Do layout and styling in two separate passes with **disjoint toolsets**: a layout pass changes structure (subgraphs, direction, shapes, edge spans, a layout engine) and touches no class, style or theme; a styling pass changes colour only (theme variables, class roles, link styles) and touches no structure. Compare node and edge counts with the original after each. The extension that popularized this flow enforces preservation by prompt only, so do the count comparison yourself.

## Gotchas

- A label that starts with a number and a period (`[1. Prologue]`) was reported in the owner's Obsidian projects to fail with an "Unsupported markdown: list" error; the Mermaid 12.4.1 parser accepts it and the render-time behavior was not reproduced here. Where the viewer matters, write `[1.Prologue]`, `[(1) Prologue]` or `[Chapter 1: Prologue]`.
- Beta keywords change between releases; if a beta type fails, check the renderer version before assuming the syntax is wrong.
- Obsidian ships an older Mermaid than the live editor: a diagram that renders in a CLI can fail there.
- `themeVariables` only apply with the `base` theme, and colours must be hex.
- A semantic-shape or layout-engine option that works in one renderer can be ignored or fail in another.

## Quick Decision Checklist

- [ ] Both conditions of step 1 hold, otherwise a table or list was used instead?
- [ ] Profile chosen, type chosen by what the reader must see, within the profile's size limit?
- [ ] Every identifier traced to a source, and every fact the reader needs also in the prose?
- [ ] Syntax checked with the manual checklist in the recipes reference (or a parser), and I said which check ran?

## Mistakes to Catch

- A diagram that repeats the prose beside it, or carries a fact the prose lacks.
- Drawing from memory instead of from the code, so a node names something that does not exist.
- Reporting "valid" after only reading the syntax.
- Rewriting a whole diagram to fix one parse error, or "improving" one by dropping nodes.
- Colour as the only difference between two states.

## Deep references

- [references/syntax-by-type.md](references/syntax-by-type.md): every diagram type with its keyword, per-type syntax, frontmatter and themes, a contrast palette, size limits. Read in step 3 and when syntax is in doubt.
- [references/source-recipes-and-validation.md](references/source-recipes-and-validation.md): what to read and what to draw for code, schemas, IaC, containers and dependencies; validation commands and the repair loop. Read in steps 4 and 6.
- [references/sources.md](references/sources.md): provenance, licences, what was kept out and what was not verified. Read before reusing text from here.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss prompts. Read when editing the description.
