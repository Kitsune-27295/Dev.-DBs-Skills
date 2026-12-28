# Checker wrappers: config, runs and verdicts

## Before running

- Parse the checker config strictly, as the checker does (comments, strings, escapes); refuse what cannot be read rather than guess.
- Reject a byte order mark, non-ASCII spaces or line separators and unterminated comments or strings, naming file and line.
- Error messages separate "the tool itself would refuse this" from "this wrapper cannot read it".
- Reject duplicated single-value keywords and a non-boolean `CHECK_DEADLOCK`.
- Require exactly one of `SPECIFICATION` or `INIT`/`NEXT`.
- Parse-check the spec first and report parser line and column errors before model checking.
- Read spec variables from the parser's structured XML export, not by scanning source text; resolve constant substitutions when deciding a property's level.
- Reject unknown view exports and wrong types before running the checker, naming the allowed ones.
- Grouping requires a color for every group, from a fixed theme list; read colors once.
- Give user view code plain JSON copies of state, never internal objects.

## Runs

- Run deterministically: one worker, fixed fingerprint, final liveness check.
- Never edit the user's spec or config: instrumentation goes in a generated wrapper module.
- The drawing run is separate, instruments broken invariants with an unguessable per-run tag, and caps explored states.
- Keep budgets as named constants (500 chart states, 100,000 rerun states).
- When several properties share a violation the output cannot attribute, rerun them one by one so each rule gets its own verdict.
- Runs after the first violation are bounded unless the state space was already explored completely.
- If the first run cannot check at all, fail; if a later run fails, keep the findings and mark the rest not checked with the reason.
- A property without temporal operators is checked only in initial states: warn and suggest an invariant.

## Reading output

- Classify each run from structured message codes (which rule broke, state counts), not from free text.
- Parse the machine-readable message framing, including nested, inline and truncated messages from a crashed run.
- Read counterexample traces including stuttering and back-to-state loops.
- Parse tool values with a strict grammar; anything outside it is an error, never a guess.
- Parse the state dump into states and deduplicated steps, keeping no reference to the raw text.
- Only lines carrying this run's tag are instrumentation; similar lines printed by the spec are ignored.
- An unreadable or truncated instrumentation record stops the run instead of being skipped.
- Turn the machine-framed output back into the tool's normal human format in saved logs.
