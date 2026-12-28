---
name: diagramming-systems
description: "Author, lay out, and validate standalone editable system diagrams (.drawio mxGraph XML and explorable single-file HTML architecture/sequence/ERD/timeline/explainer views): pick the right representation (architecture tiers/swimlanes, sequence lifelines, ER tables with PK/FK keys, UML class, flowchart), apply semantic colors, non-overlapping orthogonal routing, escaped XML labels, and grid/SVG validation. Not for inline Markdown Mermaid blocks (`mermaid-diagram`), charts/dashboards (`deliverable-formats`), or prose narrative (`technical-writing`). Use when asked for a .drawio file, VS Code Draw.io diagram, editable ER/sequence/UML XML diagram, or standalone explorable HTML architecture explainer."
---

# Diagramming Systems (.drawio & Standalone Explorable Views)

One idea: **trace verified codebase entities before drawing, keep one semantic color/grid convention, and validate XML/geometry integrity before delivering any `.drawio` or HTML artifact.**

> **Scope boundaries:** inline Markdown diagrams: `mermaid-diagram`. Slide decks, reports, dashboards: `deliverable-formats`. Evidence tracing for codebases: `knowledge-map` or `how`.

## 1. Choose the format

| User asks for | Produce |
|---|---|
| `.drawio`, `.drawio.svg`, `.drawio.png`, VS Code Draw.io editability | Valid mxGraph XML file (`<mxfile><diagram><mxGraphModel><root>...`) |
| Standalone offline interactive HTML explainer or architecture map | Single self-contained HTML artifact (dark/light theme, keyboard nav, conclusion-first panels, inline SVG/diagram export) |
| Inline README / ADR / Markdown flow | Call the `mermaid-diagram` skill instead |

Done when target format and diagram type (flowchart, 3-tier architecture, sequence, ERD, UML class, timeline) are confirmed.

## 2. Ground every node in real evidence

Before writing XML or HTML:
1. For a real codebase, read the actual modules, schemas, or workflows (`file:line` or config key); mark any inferred edge clearly rather than inventing components.
2. Size layout cleanly before generating coordinates: snap coordinates to a consistent grid (e.g., 20 px), default canvas A4 landscape (`1169 x 827`), standard process boxes (`120x60`), swimlanes (`160+` height with generous margin), and keep `>= 40 px` clear lanes between boxes so orthogonal connectors never cross through labels.

Done when every node, relationship, and group/tier is inventoried.

## 3. Author valid mxGraph XML (`.drawio`)

Every `.drawio` file must satisfy these structural invariants (details and semantic palette in [references/drawio-xml-and-styles.md](references/drawio-xml-and-styles.md)):

- Root skeleton contains `<mxCell id="0"/>` and `<mxCell id="1" parent="0"/>`.
- **Unique IDs:** every `mxCell` has a globally unique `id`, and every `parent`, `source`, and `target` points to an existing `id` in the same `<root>`.
- **Vertex vs Edge geometry:** every vertex (`vertex="1"`) contains `<mxGeometry x="..." y="..." width="..." height="..." as="geometry"/>`; every edge (`edge="1"`) uses `parent="1"` (or ancestor group) and `<mxGeometry relative="1" as="geometry"/>` (or explicit `sourcePoint`/`targetPoint` for floating sequence messages).
- **XML escaping & HTML labels:** escape `&`, `<`, `>` in XML attribute values (`&amp;`, `&lt;`, `&gt;`); set `html=1` inside `style` whenever labels contain `<br>` or `<b>`.

## 4. Author standalone HTML explainers (when requested)

When the user asks for an offline interactive one-page architecture/flow explainer:
- Put the conclusion and executive takeaway in the top panel; group supporting diagrams, trade-offs, and evidence traces into scannable collapsible/tabbed panels.
- Inline clean SVG/CSS with zero reliance on external CDN fonts or unpinned JS so the file opens offline cleanly.
- Never silently generate an HTML explainer for trivial edits, raw logs, or requests asking for text-only output.
- Place nodes and connectors with [references/html-explainer-layout.md](references/html-explainer-layout.md). Read it when positioning by hand, or when a render has crossing connectors, overlapping labels or a canvas too wide to read.

## 5. Validate before handoff

1. Parse any generated `.drawio` with an XML parser (`python -c "import xml.etree.ElementTree as ET; ET.parse('file.drawio')"`), verifying unique `id`s, valid `source`/`target`/`parent` refs, non-overlapping coordinates, and escaped attributes.
2. Tell the user how to open `.drawio` (VS Code `hediet.vscode-drawio`, draw.io web/desktop) or `.html` (browser), plus a concise inventory of what the diagram depicts.

## Quick Decision Checklist

- [ ] Format matches request (`.drawio` vs standalone HTML explainer vs handoff to `mermaid-diagram`)?
- [ ] Codebase nodes backed by real files/schemas rather than guesses?
- [ ] XML parsed cleanly with unique cell IDs, valid parent/source/target links, and semantic stroke/fill contrast?

## Deep references

- [references/drawio-xml-and-styles.md](references/drawio-xml-and-styles.md): mxGraph skeleton, semantic color palette, style strings for flowchart/swimlane/UML/ERD/sequence diagrams, and XML checklist. Read before generating `.drawio` XML. Read when applying those detailed rules.
- [references/html-explainer-layout.md](references/html-explainer-layout.md): what to show, placement rules (main path, branch, return, fan-out spacing) and the after-render reading check for HTML explainers. Read when placing nodes by hand or fixing a crossing or cramped diagram.
- [references/sources.md](references/sources.md): origin notes and boundary decisions. Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
