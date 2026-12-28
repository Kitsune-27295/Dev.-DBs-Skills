# Evidence, undo and pictures in the request text

Read when writing the body of a request whose behavior, screen, data or contract changes.
The project's template wins; fit these into it.

## Before and after

- Show the pair, under **Verification**: the same command, request, test or screen, first on the base, then on the
  branch. A passing run alone does not show the change did anything. For a fix, the before is the failing test or the
  reproduced error.
- A visual change takes screenshots when the environment can capture them; otherwise console or test output.
- Capture the before from the unchanged base. If there is none, say so; do not reconstruct it from memory.
- Redact secrets and personal data from output and screenshots.

## Can it be undone

One line under **Blast radius**: "reversible" or "one-way", and why.

- Reversible: reverting the merge restores the previous behavior at low cost.
- One-way: destructive or hard to reverse. Name what a revert would not restore (deleted or rewritten data, an applied
  migration, sent messages, a contract consumers already use) and what recovery exists.

Prevents: a reviewer approving an irreversible change at the speed of a cheap one.

## Diagram or diff sketch

Add one only when it makes the point faster than a sentence, and keep it to the smallest view: pseudocode or a `diff`
block for changed logic, a call tree for control flow, a shallow file tree for a move or split, a sequence diagram for
a changed interaction between components. Show only the names the reviewer needs. A small, obvious change needs none.
