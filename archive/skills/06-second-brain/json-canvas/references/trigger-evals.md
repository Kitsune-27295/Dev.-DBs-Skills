# Trigger evals: json-canvas

Read when editing the description. Status: written and split, not run against a host (no automated trigger harness available in this session). Run each prompt about 3 times in a clean session; a should-trigger prompt passes above 0.5, a should-not-trigger below it. Edit from train failures only; pick the iteration by validation rate; check the held-out prompts once at the end.

| id | prompt | expected | split |
|---|---|---|---|
| C1 | make me a canvas mapping how these five services call each other | trigger | train |
| C2 | add a node for "Billing" to Architecture.canvas and connect it to Orders | trigger | train |
| C3 | my .canvas file won't open in Obsidian after I edited it by hand | trigger | train |
| C4 | turn my project notes into a kanban-style board on a canvas | trigger | validation |
| C5 | arrows disappeared from my canvas edges, how do I get them back? | trigger | validation |
| C6 | lay out a mind map of this chapter as an Obsidian canvas with colored groups | trigger | validation |
| C7 | write a Mermaid flowchart inside my note | not trigger (obsidian-markdown) | train |
| C8 | build a table view of my notes filtered by tag | not trigger (obsidian-bases) | train |
| C9 | search my vault for notes about the architecture and list them | not trigger (second-brain-harness) | validation |
| C10 | draw a flowchart in draw.io or Excalidraw | not trigger (other tools) | train |
| C11 | what is JSON and how do I parse it in Python? | not trigger (generic JSON) | validation |
| C12 | create an SVG diagram of my network for a slide | not trigger (graphics, not canvas) | validation |
| C13 | I want to see my notes laid out spatially with lines between them, like a whiteboard, in Obsidian | trigger | held-out |
| C14 | add a callout to the top of my canvas note | not trigger (obsidian-markdown) | held-out |

Design notes:

- C7 to C10 are near-misses from neighbours or other diagram tools; C11 and C12 share a word (JSON, diagram) without the task.
- C13 does not name canvas.
- Train: C1 to C3, C7, C8, C10. Validation: C4 to C6, C9, C11, C12. Held-out: C13, C14.
