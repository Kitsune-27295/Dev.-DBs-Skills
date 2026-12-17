# Layout and sizing

Read when placing or sizing many nodes.

## Coordinates

- `x` grows to the right, `y` grows downward; the point is the node's top-left corner.
- Negative values are fine; the canvas has no edge.
- Use whole numbers, and multiples of 10 or 20 for a tidy grid.

## Spacing

- 50 to 100 px between nodes that are not connected.
- 20 to 50 px of padding between a group's border and the nodes inside it.
- Put the group first in `nodes` so it sits behind its contents.

## Suggested sizes

| Content | Width | Height | Width for East Asian text |
|---|---|---|---|
| Short text | 200 to 300 | 80 to 150 | 300 to 450 |
| Medium text | 300 to 450 | 150 to 300 | 450 to 675 |
| Long text | 400 to 600 | 300 to 500 | 600 to 900 |
| File preview | 300 to 500 | 200 to 400 | 450 to 750 |
| Link preview | 250 to 400 | 100 to 200 | 375 to 600 |

These are starting points: Obsidian does not resize a node to fit its text, so a node too small hides the end of its content.

## Patterns

- **Left to right flow:** columns 400 px apart, rows 150 px apart; edges from `right` to `left`.
- **Mind map:** center node at (0, 0); children on a ring or on two sides, about 400 px away; edges from the center's matching side.
- **Board:** one tall group per column, groups 50 px apart, cards inside with 20 px padding.
- **Many nodes:** compute positions in code from a row and column index rather than typing them.
