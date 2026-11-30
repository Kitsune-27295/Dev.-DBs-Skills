# Workflow recipes

Six reusable prompts for a coding agent with evidence tools. Fill the brackets; each ends with what the answer may not claim.

1. **Explain a feature**: "Find where [feature] lives in [target], following one trigger to its effect. Cite each step with evidence; label every step observed, derived or inferred; list what could not be seen." Not allowed: naming a purpose the evidence does not show.
2. **Compare two versions**: "Compare [old] and [new] at the level of modules, exports, resources and behaviour. List added, removed, changed and unmatched, with totals beside any capped list." Not allowed: calling unmatched items removed when either inventory was cut.
3. **Check a rebuild claim**: "For each claim in [list], find the evidence that supports it, or mark it a hypothesis. Report coverage of the rebuild obligations." Not allowed: a claim with no evidence marked done.
4. **Explain a crash record**: "From [crash record], state the faulting location, the call path and what is known about the cause; separate fact from guess." Not allowed: a root cause without a reproduction.
5. **Review open unknowns**: "Go through the unknowns; for each say what would settle it, whether it can be settled at the current effects rung, and the cheapest safe next step." Not allowed: closing an unknown by assertion.
6. **Plan a run**: "Plan one run of [target] that answers [question]: environment, inputs, expected result, failure signal, stop condition, cleanup, what the result will not prove." Not allowed: running before approval.
