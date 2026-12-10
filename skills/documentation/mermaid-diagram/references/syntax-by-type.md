# Mermaid syntax by diagram type

Read in step 3 of `SKILL.md` when the type is not in its table, and whenever syntax is in doubt. These are working notes adapted from a Mermaid method skill that the owner derived from the official Mermaid Chart VS Code extension (MIT); they were **not rendered against a specific Mermaid version here**. When a keyword fails, check the renderer's version and the official page for that type before assuming the note is wrong.

## Contents
- 1. Other types and keywords
- 2. Flowchart
- 3. Sequence
- 4. Class
- 5. ER
- 6. State
- 7. Frontmatter, themes and a contrast palette
- 8. Size limits

## 1. Other types and keywords

The first line after any frontmatter and `%%` comments is the type keyword; keep it exact and never convert one type into another when editing. The seven common types (flowchart, sequence, state, ER, class, timeline and the decision flowchart) are chosen in `SKILL.md` step 3 and detailed in sections 2 to 6; this table lists the others (the legacy keyword `graph` still means a flowchart).

| Need | Type | Keyword |
|---|---|---|
| System context, containers, components | C4 | `C4Context`, `C4Container`, `C4Component`, `C4Dynamic`, `C4Deployment` |
| Cloud or CI/CD infrastructure with icons | Architecture | `architecture-beta` |
| Grid-style layered blocks | Block | `block-beta` |
| Schedules and dependencies | Gantt | `gantt` |
| Branching history | Git graph | `gitGraph` |
| Hierarchical decomposition | Mindmap | `mindmap` |
| Task board | Kanban | `kanban` |
| User experience scoring | Journey | `journey` |
| Proportions | Pie | `pie` |
| Prioritisation 2x2 | Quadrant | `quadrantChart` |
| Numeric series | XY chart | `xychart-beta` |
| Flow volumes | Sankey | `sankey-beta` |
| Requirements traceability | Requirement | `requirementDiagram` |
| Wire or binary formats | Packet | `packet-beta` |
| Multi-axis comparison | Radar | `radar-beta` |

Keywords ending in `-beta` change between releases. On 2026-12-10 every keyword in the table above, the beta ones included, parsed on Mermaid 12.4.1 (parser only; see `sources.md`); a host with an older engine may not know them. `zenuml` also exists in the official extension but needs a separate plugin. For a type not detailed below, read the official syntax page for that type before writing; do not guess keywords.

## 2. Flowchart

- Direction: `TB`, `TD`, `BT`, `LR`, `RL`; `TD` for hierarchies, `LR` for time or flow.
- Shapes: `[rect]`, `(rounded)`, `((circle))`, `{decision}`, `[(database)]`, `[[subroutine]]`, `{{hexagon}}`, `[/io/]`. Newer releases (11.3 or later, per the source) add semantic shapes such as `A@{ shape: db }` (parsed on 12.4.1); an older host rejects them.
- Edges: `-->`, `---`, `-.->`, `==>`, `--o`, `--x`, `<-->`; label with `A -->|text| B`; extra dashes span more ranks.
- Group with `subgraph id ["Title"] ... end`; a per-subgraph `direction` is ignored when a node inside links outside it.
- Style roles with `classDef` plus `class a,b role` or `a:::role`; escape commas in CSS values inside `classDef` (`stroke-dasharray:5\,5`).
- Crossing-heavy graphs (15 or more nodes, many back-edges): a layout engine can help, but only where the renderer has it registered; otherwise split the graph.

## 3. Sequence

- `participant A as Display Name` and `actor U as User` (no quotes around the alias); group with `box ... end`.
- Arrows: `->>` synchronous, `-->>` reply, `-)` asynchronous, `-x` lost; `->>+B` and `-->>-A` activate and deactivate.
- Blocks: `loop`, `alt` / `else`, `opt`, `par` / `and`, `critical` / `option`, `break`; `autonumber`; `note over A,B: text`.
- Add control-flow blocks only when they reflect real logic.

## 4. Class

- Visibility `+ - # ~`; stereotypes `<<interface>>`, `<<abstract>>`, `<<enum>>`; generics `List~String~`; `namespace X { class A }`.
- Relations: `<|--` inheritance, `*--` composition, `o--` aggregation, `-->` association, `..|>` realization; cardinality in quotes, `"1" --> "many"`.

## 5. ER

- Entity bodies `ENTITY { type name PK }`; keys `PK`, `FK`, `UK`; cardinalities such as `||--o{`, `}|--|{`, `|o--o|`.
- A solid `--` is an identifying relationship, a dashed `..` a non-identifying one. Copy cardinality markers character for character.

## 6. State

- Prefer `stateDiagram-v2`; composite `state X { ... }`, `<<choice>>`, `<<fork>>` and `<<join>>`, a concurrency separator `--`, and `[*]` for start and end.
- `classDef` cannot style `[*]` or the boundary of a composite state.

## 7. Frontmatter, themes and a contrast palette

Frontmatter must be the first lines, before the type keyword:

```mermaid
---
title: Order Service
config:
  theme: base
  themeVariables:
    primaryColor: "#dae8fc"
    primaryBorderColor: "#6c8ebf"
    lineColor: "#555555"
---
flowchart LR
    a["Client"] --> b["API"]
```

- `themeVariables` work only with `theme: base`; the named themes (`default`, `neutral`, `dark`, `forest`) take no variables.
- Colours must be hex; CSS colour names are ignored by the theming engine.
- A diagram title goes in frontmatter, not in a node. When a host has its own theme setting, the theme in the diagram's frontmatter wins. A frontmatter `id:` is only a cloud-sync link of one vendor extension: do not add it.
- The official extension also ships its own themes (`mc`, `neo`, `redux` families); they are **not stock Mermaid**, so do not use them in a portable diagram. The legacy `%%{init: ...}%%` directive is superseded by frontmatter.
- For the **full-engine profile** only (the portable profile keeps `SKILL.md` rule 5: stroke only, at most three classes), a palette that reads in light and dark themes (dark fill, coloured stroke, light text), used only for meaning such as status or risk, never decoration:

```mermaid
flowchart TD
    classDef primary fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#f8fafc;
    classDef success fill:#1e293b,stroke:#10b981,stroke-width:2px,color:#f8fafc;
    classDef warning fill:#1e293b,stroke:#f59e0b,stroke-width:2px,color:#f8fafc;
    classDef danger fill:#1e293b,stroke:#ef4444,stroke-width:2px,color:#f8fafc;

    input["Input"]:::primary --> check["Validate"]:::warning
    check --> ok["Done"]:::success
    check --> err["Failure handling"]:::danger
```

## 8. Size limits

Stock Mermaid and its CLI default to a text size of 50,000 characters and 500 edges; the official editor extension sets 90,000 characters and 1,000 edges as its own defaults, and its markdown preview falls back to 50,000 when the setting is absent. The viewer reports an oversized diagram with errors like "Maximum text size in diagram exceeded" or "Edge limit exceeded". Stay under them unless the renderer configuration raises them. Past about 30 nodes split by domain into subgraphs or several diagrams; do not ship a hairball. The portable profile in `SKILL.md` is stricter (12 nodes).
