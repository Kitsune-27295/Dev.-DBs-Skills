# Trigger evals for `diagramming-systems`

## Should trigger
1. "Create a .drawio system architecture diagram showing our API gateway, workers, and PostgreSQL tiers."
2. "Generate an editable Draw.io ER diagram for users, orders, and line items."
3. "Build a standalone offline HTML architecture explainer summarizing this multi-stage pipeline."
4. "Fix broken source/target connector edges in my architecture.drawio XML file."

## Should NOT trigger (near-miss)
1. "Add a small Mermaid sequence diagram inside README.md." -> `mermaid-diagram`
2. "Build an interactive KPI dashboard or PowerPoint slide deck." -> `deliverable-formats` or `pptx`
3. "Analyze coupling and hotspots in this repository without drawing files." -> `architect` or `knowledge-map`

## Output eval of `html-explainer-layout.md` (2026-12-18, smoke test)

Description unchanged, so no trigger eval was rerun. One realistic prompt (an order-processing system with two data stores, a queue, a payment return and a webhook), two isolated runs without tools, one without the reference and one reading it.

Assertions both runs met or both missed were dropped (stores on the same side of their owner; second entrance from another side; neither run centered all three stores). Two assertions separated them:

| Assertion | Without | With |
|---|---|---|
| The return connector runs through the side of the main path that has no branches | No: parallel line 20 px under the forward connector on the same side | Yes: top to top through the empty corridor |
| A side with `k` connectors has at least `32 + 14 * (k - 1)` px | No: two anchors 20 px apart, 46 px needed | Yes: three anchors 40 px apart, 60 px needed, formula stated |

Limits: one run per arm, a prompt written by the same author, layouts computed by hand and never rendered, graded by the author. Read it as an indication, not proof.

