# Canvas examples

Read when you need a worked canvas to adapt. Each block is a complete file that passes `scripts/check_canvas.py`. Ids are made up; generate fresh ones.

## 1. Mind map: one idea, two branches

```json
{
  "nodes": [
    { "id": "1000000000000001", "type": "text", "x": 0, "y": 0, "width": 300, "height": 150, "text": "# Main idea\n\nThe central concept." },
    { "id": "1000000000000002", "type": "text", "x": 400, "y": -100, "width": 250, "height": 100, "text": "## Branch A\n\nDetail." },
    { "id": "1000000000000003", "type": "text", "x": 400, "y": 100, "width": 250, "height": 100, "text": "## Branch B\n\nDetail." }
  ],
  "edges": [
    { "id": "2000000000000001", "fromNode": "1000000000000001", "fromSide": "right", "toNode": "1000000000000002", "toSide": "left" },
    { "id": "2000000000000002", "fromNode": "1000000000000001", "fromSide": "right", "toNode": "1000000000000003", "toSide": "left" }
  ]
}
```

## 2. Board: three groups and cards

Groups come first so they sit behind the cards; each card lies inside its group.

```json
{
  "nodes": [
    { "id": "3000000000000001", "type": "group", "x": 0, "y": 0, "width": 300, "height": 400, "label": "To do", "color": "1" },
    { "id": "3000000000000002", "type": "group", "x": 350, "y": 0, "width": 300, "height": 400, "label": "Doing", "color": "3" },
    { "id": "3000000000000003", "type": "group", "x": 700, "y": 0, "width": 300, "height": 400, "label": "Done", "color": "4" },
    { "id": "3000000000000004", "type": "text", "x": 20, "y": 50, "width": 260, "height": 80, "text": "Write the spec" },
    { "id": "3000000000000005", "type": "text", "x": 370, "y": 50, "width": 260, "height": 80, "text": "Review the draft", "color": "2" },
    { "id": "3000000000000006", "type": "text", "x": 720, "y": 50, "width": 260, "height": 80, "text": "~~Set up the repo~~" }
  ],
  "edges": []
}
```

## 3. Research map: notes, a link and labelled edges

```json
{
  "nodes": [
    { "id": "4000000000000001", "type": "text", "x": 300, "y": 200, "width": 400, "height": 160, "text": "# Question\n\nWhy does the restore fail?" },
    { "id": "4000000000000002", "type": "file", "x": 0, "y": 0, "width": 300, "height": 200, "file": "02_Wiki/Restore a database backup.md" },
    { "id": "4000000000000003", "type": "file", "x": 0, "y": 300, "width": 300, "height": 200, "file": "02_Wiki/SQLite.md", "subpath": "#Integrity checks" },
    { "id": "4000000000000004", "type": "link", "x": 800, "y": 200, "width": 300, "height": 160, "url": "https://www.sqlite.org/backup.html" }
  ],
  "edges": [
    { "id": "5000000000000001", "fromNode": "4000000000000002", "fromSide": "right", "toNode": "4000000000000001", "toSide": "left", "label": "context" },
    { "id": "5000000000000002", "fromNode": "4000000000000003", "fromSide": "right", "toNode": "4000000000000001", "toSide": "left", "toEnd": "none" },
    { "id": "5000000000000003", "fromNode": "4000000000000001", "fromSide": "right", "toNode": "4000000000000004", "toSide": "left", "label": "reference", "color": "5" }
  ]
}
```

A `file` node points at a path that exists in the vault; replace the two paths above with real ones.

## 4. Flowchart: decision with two outcomes

```json
{
  "nodes": [
    { "id": "6000000000000001", "type": "text", "x": 0, "y": 100, "width": 200, "height": 80, "text": "Start" },
    { "id": "6000000000000002", "type": "text", "x": 300, "y": 100, "width": 200, "height": 80, "text": "Is the index fresh?", "color": "3" },
    { "id": "6000000000000003", "type": "text", "x": 600, "y": 0, "width": 200, "height": 80, "text": "Search" },
    { "id": "6000000000000004", "type": "text", "x": 600, "y": 200, "width": 200, "height": 80, "text": "Rebuild the index" }
  ],
  "edges": [
    { "id": "7000000000000001", "fromNode": "6000000000000001", "fromSide": "right", "toNode": "6000000000000002", "toSide": "left" },
    { "id": "7000000000000002", "fromNode": "6000000000000002", "fromSide": "right", "toNode": "6000000000000003", "toSide": "left", "label": "yes" },
    { "id": "7000000000000003", "fromNode": "6000000000000002", "fromSide": "right", "toNode": "6000000000000004", "toSide": "left", "label": "no" },
    { "id": "7000000000000004", "fromNode": "6000000000000004", "fromSide": "top", "toNode": "6000000000000003", "toSide": "bottom" }
  ]
}
```
