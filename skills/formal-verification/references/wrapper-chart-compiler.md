# Checker wrappers: state charts and reports

## Marks and graph

- Compare state values by meaning (set order, interval against set, tuple against function), while labels keep distinct values visibly distinct.
- Infer deadlock marks on dead-end states only when the graph is complete and unconstrained.
- States or steps beyond the constraints are added only as ends of bug paths, marked as past the bound.
- Above the budget, build the graph from the bug traces only.
- Report the shortest path per broken rule by breadth-first search, ordered independently of dump order and ids.

## Labels and views

- Reject labels that are empty or contain `undefined`, `NaN` or `[object Object]`.
- Every state must return the same region names.
- Refuse a view that hides any step on a bug path or a step leaving its loop, naming the step and what it changes.
- Refuse a chart that draws an exit from a liveness loop that the loop cannot take; require a label showing what blocks it.

## Shape

- Merge an identical step leaving every child into one arrow from the parent; merge parallel labels with "or".
- A parent's single way in ends at the parent and continues from its start marker.
- Verify a parallel-region diagram admits exactly the model's starts and moves; otherwise draw parent states and say why.
- Put a per-rule always or sometimes flag on each state; mark a combination's states when one state cannot show the breaking combination.
- Note whether a shared step changes several regions at once or one at a time.
- Express cross-region conditions as one and/or clause, preferring the shorter positive or negative wording.
- Escape every label, title and name for the diagram language (syntax, directives, controls, surrogates, double decoding) so user text cannot change the structure.
- The legend lists only marks actually used and names the rules.

## Report

- Emit a chart only when there is something to draw; always emit the report and raw output.
- State how many states and steps were reached against drawn, and why something is not drawn.
- When no initial state satisfies `Init`, or all lie outside constraints, say that a passing result is vacuous.
- Say when deadlock marking is partial (drawing stopped early, or constraints present).
- Each bug section numbers the states from the start and, for loops, says whether the run stutters or cycles.
- End with the rules that hold and the rules not checked, with the stop reason.
