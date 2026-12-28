# Standalone HTML explainer: composition and layout rules

Contents: what to show, where to put it, how to check it after rendering.

Read when placing nodes by hand, or when a rendered diagram has an overlapping label, a crossing connector or a canvas that is too wide to read.

## 1. What to show

- Lead with the main journey a reader follows, unless the request names a narrower mechanism, a module map or a deployment topology. Group cooperating roles into an accurately named subsystem when that still explains the interaction.
- Keep every requested responsibility, direction, protocol and behavior-changing condition. Put an approval, authorization or state-transition gate on the node or the connector it affects; a card next to an unconditional arrow does not qualify it.
- A connector label carries meaning (action, protocol, direction, async or cross-boundary). Give it room. Omit a label only when both endpoints already imply it.
- One language for the whole diagram, chosen by the user or the request. Rename a legend entry when color means something other than the software roles it is named for by default.

## 2. Where to put it

Choose positions from the real relationships, not from a grid of equal slots.

| Element | Rule | Why |
|---|---|---|
| Main path | Neighbors stay adjacent in reading order. Step down through rows instead of drawing one long shallow strip. | The eye follows the journey without searching |
| Branch or store | Directly above or below the node that owns, reads or writes it, centered on it. All branches of one row go on the same side. | The connector is one straight segment |
| Return to an earlier main-path node | Put its source on the side of the main path that has no branches or stores. | It runs through an empty corridor instead of crossing them |
| Second entrance into a node that already has an incoming connector | Place the new source so it arrives from another side, usually directly above or below. | Two arrows never share an arrival point |
| Fan-out | A side with `k` connectors needs at least `32 + 14 * (k - 1)` px (four need 74 px). Spread a hub's counterparts over two or three sides, or enlarge the hub. | Labels and arrowheads stay apart |
| Parent and children | Center a parent over its children; align a child with its only parent. | Straight lines read as hierarchy |

After placing by hand, trace every connector that is not on the main path. A straight or one-bend route must not pass through another node or cross another connector. When it does, move the endpoint that is off the main path, not the main path itself.

## 3. Check after rendering

1. Open the result at the width it will be read at (a README column is narrower than a desktop window) and follow the requested path with your eyes. A wide canvas shrinks every label: compare two passing layouts at the same column width before choosing one.
2. Zero horizontal overflow. Use more rows and normal page scroll rather than a wider canvas.
3. Text that is too small to read is a failure, not a style choice: re-layout instead of shrinking the font.
4. Count the connectors on each side of every hub against the fan-out rule above.

Done when the main path reads in order, no connector crosses a node, and every label is legible at the final width.

## Not covered here

`.drawio` XML structure and styles: [drawio-xml-and-styles.md](drawio-xml-and-styles.md). Inline Markdown diagrams: `mermaid-diagram`.
