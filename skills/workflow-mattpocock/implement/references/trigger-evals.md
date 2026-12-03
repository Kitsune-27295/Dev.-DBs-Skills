# Trigger-Evals

---

## Merged from `implement-spec` (2026-12-03)

# Trigger evals: Implement Spec (`implement-spec`)

## Should trigger

1. "Implement the whole spec and all its tickets in one run with parallel subagents on an integration branch." Expected: `implement-spec`.
2. "The tickets are done being written: orchestrate the build across the ready frontier." Expected: `implement-spec`.
3. "Run implementer subagents in worktrees for every unblocked ticket and merge them onto one branch." Expected: `implement-spec`.

## Near-miss (should not trigger)

1. "Implement ticket 7 here, in this context window." Expected neighbour: `implement`.
2. "Turn this conversation into a spec and then tickets." Expected neighbour: `to-spec`.
3. "Review this branch against the spec." Expected neighbour: `code-review`.
