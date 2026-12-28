# Flowcharts in a skill

Read before adding or changing a flowchart in a skill. Source: `obra/superpowers` `writing-skills` (MIT), restated;
see [sources.md](sources.md).

## When a flowchart earns its place

- Only for a non-obvious decision, a process loop where the agent might stop early, or a choice between A and B.
- Keep it small and inline.
- Reference material goes in tables or lists, linear instructions in numbered lists, code in code blocks.
- Never put code inside flowchart nodes: it cannot be copied and reads badly.
- Never draw a flowchart whose labels have no meaning.

## Graphviz conventions (`dot` blocks)

| Thing | Shape or rule | Node text |
|---|---|---|
| Question | `diamond` | Ends with `?` |
| Action | `box` (default) | Starts with a verb |
| Literal command | `plaintext` | The literal command |
| State | `ellipse` | Describes the situation |
| Warning or NEVER rule | `octagon`, filled red | Says what not to do |
| Entry and exit | `doublecircle` | Names the start or end |

- Label binary decision edges `yes` and `no`.
- Label multi-way edges with their condition, the last one `otherwise`.
- A trigger across processes is a dotted edge labelled `triggers`.
- Process skeleton: trigger ellipse, check diamond, action, command, check, then an end node or a STOP octagon.
- Reject vague or wrong-shaped nodes: "Fix it", a check drawn as a box, "Run command" without the command.

## Render for the human

Offer a rendered SVG of the flowcharts. Run the bundled script (needs Node and Graphviz `dot` on the path):

```bash
node <skill-dir>/scripts/render-graphs.mjs <other-skill-dir>            # one SVG per diagram
node <skill-dir>/scripts/render-graphs.mjs <other-skill-dir> --combine  # one SVG, plus its combined .dot
```

It reads every `dot` block of that skill's `SKILL.md`, names each file from its `digraph` name (else `graph_N`), writes
to `<other-skill-dir>/diagrams/`, and prints lines such as `Rendered: review_flow.svg`. It exits 1 on a missing
argument, a missing `SKILL.md`, a missing `dot` or any failed diagram (after trying the rest), and 0 when there is no
diagram. Do not ship the `diagrams/` folder.
