# Refactoring with behavior pinned

The structure changes and the behavior does not. A missing feature or real bug found along the way is split out; ship the structural change against the pinned behavior first. A redesign that changes behavior goes to `designing-changes`.

1. **Pin the behavior.** Learn the contract of the area, then capture it with a characterization test, snapshot or old-versus-new comparison before moving anything. Where there is no coverage, write the pin first. Type checks and lint are not a pin. Confirm the pin fails when behavior is altered.
2. **Name the target.** State the module layout, types and call graph you would build today, and which branches or invalid states the reshape removes.
3. **Subtract first.** Delete dead code, one-caller wrappers, duplicate validators and orphan references.
4. **Move in small steps,** each keeping the pin green. Change an interface and all its callers in the same wave (`principle-migrate-callers-then-delete-legacy-apis`). Check renames against the files: usages in strings, configuration and docs are easy to miss. Mechanical edits may go to a subagent in a fresh context, briefed with the file paths, the names being moved and the behavior to hold; review its diff.
5. **Prove equivalence on the real artifact:** run it, and for larger reshapes replay a recorded baseline or diff old and new outputs.
6. **Keep it only if reader load fell.** Otherwise undo your own edits. Undo only the lines you added, never with a checkout, restore or stash of files that may hold the user's edits.
7. **Order the history** as removal, reshape, follow-on, each green on its own, committing only where the project's rules allow it.

Report the structure that changed, the pin used, the evidence of equivalence, what reads more easily now and what was reverted.
