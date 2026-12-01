# Trigger Evals: change-impact

Last verified 2026-12-01. Check the description against these before editing it. Held-out near-misses are marked.

## Should trigger

1. "What is the blast radius of renaming this public API field?" -> `change-impact`
2. "Review this migration plan: can it be rolled back?" -> `change-impact`
3. "Did what we implemented stay inside the planned scope?" -> `change-impact`
4. "Before I refactor the auth middleware, list everything it could affect." -> `change-impact`

## Near misses (another skill owns it)

1. "How do I roll out a column rename with no downtime, in phases?" -> `parallel-change-expand-contract`
2. "Prove this fix meets its acceptance criteria before I say done." -> `verification-loop`
3. "Write an ADR for choosing this queue." -> `adr-architecture`
4. (held out) "Review this diff for bugs." -> `code-review`
5. (held out) "Which tables are slow in this database?" -> `postgres-diagnostics`
