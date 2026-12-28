---
name: json-canvas
description: "Creates, edits, and validates JSON Canvas 1.0 files (.canvas, used by Obsidian): text, file, link, and group nodes, directed edges, preset/hex colors, coordinate layout, and read-only id/reference checking. Not for Markdown notes or Mermaid diagrams inside notes (use obsidian-markdown), .base database views (use obsidian-bases), or vault sb CLI/MCP operations (use second-brain-harness). Use when the user asks for a canvas, mind map, flowchart, kanban-style board, or visual map of notes, wants to add, connect, or reposition nodes in an existing .canvas file, or reports a canvas that fails to open or lost edges."
---

# JSON Canvas

One idea: **a `.canvas` file is plain JSON with `nodes` and `edges`; build it with a serializer, keep every `id` unique across both arrays, and validate references before saving.** Uses the open JSON Canvas 1.0 spec supported by Obsidian's Canvas core plugin.

## Procedure

1. **Read before editing.** Parse any existing `.canvas` file first; record all existing `id` values (nodes and edges share one namespace) and current node coordinates.
2. **Plan the graph.** Keep one idea per node; move long prose into a Markdown note and reference it with a `file` node.
3. **Serialize with a JSON library** (Python `json.dump`, JavaScript `JSON.stringify`), never string concatenation, so quotes and `\n` line breaks escape safely.
4. **Assign unique ids:** 16 lowercase hex characters (e.g., `6f0ad84f44ce9c17`) unused by any node or edge.
5. **Place and size nodes:** integer top-left `x`, `y`, `width`, `height`; leave 50–100 px gaps; place group children inside the group's bounding box with padding. Read [references/layout-and-sizing.md](references/layout-and-sizing.md) when placing or sizing multi-node layouts.
6. **Write UTF-8 with LF endings** directly with file tools (never via a CLI flag that expands `\n` into raw newlines).
7. **Validate:** run `sb audit` inside the vault (`cap_vault.validate_canvas` checks codes `CV001`–`CV008`). Fix every finding and state whether the file was also opened in Obsidian.

## File shape

```json
{ "nodes": [], "edges": [] }
```

Both arrays are optional. Array order sets z-order (first = back, last = front), so emit `group` nodes before their children.

### Common node fields

| Field | Required | Value |
|---|---|---|
| `id` | yes | unique string across nodes and edges |
| `type` | yes | `text`, `file`, `link`, or `group` |
| `x`, `y` | yes | integer top-left coordinates (may be negative) |
| `width`, `height` | yes | integer dimensions in pixels |
| `color` | no | preset `"1"`–`"6"` or `#RRGGBB` hex |

### Node types

| Type | Extra fields | Notes |
|---|---|---|
| `text` | `text` (required) | Markdown string; encode newlines as `\n` |
| `file` | `file` (required), `subpath` (optional) | Vault-relative path; `subpath` starts with `#` (heading or block) |
| `link` | `url` (required) | External URL |
| `group` | `label`, `background` (image path), `backgroundStyle` (`cover`, `ratio`, `repeat`) | Visual container; membership is positional only |

### Edge fields

| Field | Required | Value |
|---|---|---|
| `id` | yes | unique string across nodes and edges |
| `fromNode`, `toNode` | yes | ids of existing nodes |
| `fromSide`, `toSide` | no | `top`, `right`, `bottom`, `left` |
| `fromEnd` / `toEnd` | no | `none` or `arrow` (defaults: `fromEnd: "none"`, `toEnd: "arrow"`) |
| `color`, `label` | no | preset/hex color; text label on edge |

### Colors

Presets: `"1"` red, `"2"` orange, `"3"` yellow, `"4"` green, `"5"` cyan, `"6"` purple. Custom colors must be 6-digit `#RRGGBB` (no 3-digit hex).

## Vault boundary

- `sb audit` validates `.canvas` files under `format_issues` via upstream `cap_vault.validate_canvas` (engine rules: `second-brain-harness`).
- `file` nodes should target existing vault notes; link and naming rules belong to `obsidian-markdown`.
- Agents write only in `02_Wiki/` and `04_Memory/` (`vault.map.yaml`). For canvases elsewhere, hand the JSON to the curator.

## Gotchas

- **Double-escaped newlines (`\\n`):** displays literal `\n`; JSON needs single `\n` produced by a serializer.
- **CLI newline expansion:** never pass canvas JSON through a command that expands `\n` into raw newlines inside strings.
- **Shared id space:** reusing a node `id` on an edge fails spec and `sb audit`.
- **Dangling edges:** every `fromNode` and `toNode` must match an existing node `id`.
- **Default arrowhead:** omitting `toEnd` draws an arrow; set `"toEnd": "none"` for an undirected line.
- **Positional groups:** groups do not own children in JSON; keep child coordinates inside the group rectangle.
- **CJK text width:** widen East Asian text nodes by ~1.5x to prevent cramped wrapping.

## Quick Decision Checklist

- [ ] Existing canvas parsed first and serialized with a JSON library?
- [ ] Every `id` unique across all nodes and edges?
- [ ] Every `fromNode`/`toNode` resolves; sides and ends use allowed values?
- [ ] Every node has its type-required field and integer geometry?
- [ ] Colors are `"1"`–`"6"` or `#RRGGBB`?
- [ ] Ran `sb audit` (`cap_vault.validate_canvas`) and reported whether Obsidian opened it?

## Deep references

- [references/examples.md](references/examples.md) — read when adapting a worked canvas (mind map, grouped board, research map, flowchart).
- [references/layout-and-sizing.md](references/layout-and-sizing.md) — read when sizing or spacing multi-node layouts.
- Validation implementation lives in upstream `cap_vault.validate_canvas` (`CV001`–`CV008`), run via `sb audit` and `99_System/scripts/verify.py`.
- [references/trigger-evals.md](references/trigger-evals.md) — read when tuning this skill's description.
- [references/sources.md](references/sources.md) — read when checking provenance, attribution, or unverified claims.
