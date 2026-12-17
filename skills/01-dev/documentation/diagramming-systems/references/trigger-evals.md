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
