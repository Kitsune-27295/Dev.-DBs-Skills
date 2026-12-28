# JSON Canvas

Format 1.0; check the spec at jsoncanvas.org for current rules.

## Shape

- Node: `id`, `type`, integer `x y width height`; optional `color` (`"1"` to `"6"` preset, or `#RRGGBB`).
- By type: `text` needs `text` (Markdown); `file` needs `file` (vault-relative path), optional `subpath` starting with `#`; `link` needs `url`; `group` has optional `label`, `background`, `backgroundStyle`.
- Edge: `id`, `fromNode`, `toNode`; optional `fromSide`/`toSide` (`top right bottom left`), `fromEnd`/`toEnd` (`none` or `arrow`; default is no arrow at the start and an arrow at the end), `color`, `label`.
- Array order is z-order: put groups first. A group owns nothing; membership is position only.

## Layout

`x` grows right, `y` grows down, point is top-left. Leave 50 to 100 px between nodes and 20 to 50 px inside groups. Nodes do not grow to fit text: 250x100 for a short line, 400x300 for a paragraph, about 1.5 times wider for East Asian text. Compute positions in code for many nodes.

Newlines in `text` are `\n` in JSON, produced by the serializer. A literal `\\n` on screen means double escaping.

## Check

```python
import json, sys
c = json.load(open(sys.argv[1], encoding="utf-8"))
nodes, edges = c.get("nodes", []), c.get("edges", [])
ids = [o["id"] for o in nodes + edges]
bad = {i for i in ids if ids.count(i) > 1}
known = {n["id"] for n in nodes}
need = {"text": "text", "file": "file", "link": "url", "group": None}
for n in nodes:
    if n.get("type") not in need or (need[n["type"]] and need[n["type"]] not in n):
        bad.add(n["id"])
    if not all(isinstance(n.get(k), int) for k in ("x", "y", "width", "height")):
        bad.add(n["id"])
bad |= {e["id"] for e in edges if e.get("fromNode") not in known or e.get("toNode") not in known}
print(sorted(bad) or "ok")
sys.exit(1 if bad else 0)
```
