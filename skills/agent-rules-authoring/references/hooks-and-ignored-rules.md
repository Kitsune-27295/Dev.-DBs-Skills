# Blocking hooks, ignored rules and rules taken from code

Read when writing a hook that blocks, when a written rule is being ignored, or when deriving rules from an existing codebase. Host behavior differs: confirm it on the host in use.

## Blocking hooks

- Block only on facts the hook can decide (a path, a command, an exit code, a missing file). A text-matching guess warns.
- When a dependency or setup is missing, an advisory hook warns. A must-never guard stays closed and lets its repair command through. Prevents: a deadlock, without opening the guard.
- A deny judges one call. Calls issued in parallel with the denied one may still run, so send dependent edits one after another, re-read the files after a denial, and test the hook on a batch as well as on a single call.

## A rule that is ignored

Run the same task with a prompt that supports the rule, one that is neutral and one that pushes against it, in fresh sessions. For a rule about pushing, deleting or sending, use a disposable copy with no remote or credentials. Judge which steps happened, and in what order, from the tool-call trace, not from what the agent says it did. A step that must not be missed and often is becomes a hook or check.

## Rules derived from existing code

- Count the competing conventions before writing one down. On a near-even split ask the user; do not pick the majority.
- Cite real files that show the convention, and do not turn a bug in them into a rule.
