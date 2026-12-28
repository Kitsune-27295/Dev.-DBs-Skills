# Write a TLA+ model and its chart view

## Spec

- Write each rule the user agrees to as an `INVARIANT`; a rule can check a screen, result, stored value or message, so add the variables it needs.
- Write `Next` as a disjunction of named actions so counterexample steps have names; otherwise every step is called `Next`.
- A state with no outgoing step counts as deadlock even if it is a valid end: add a labelled no-op end action, or disable deadlock checking deliberately.
- If a user rule is already named `NoDeadlock`, the built-in deadlock check is reported as `CHECK_DEADLOCK` so the two stay separate.
- The checker explores past broken states; bound an unbounded model with small constants or a `CONSTRAINT`.

## Words

Labels and explanations use the user's own words, never variable or action names from the code or spec.

## View module (`--view FILE`)

- `state(vars)` picks the chart shape: a string is a flat chart, an array gives parent states, an object gives one parallel region per key.
- State labels say what the user sees or cares about. In `vars`, a TLA+ sequence is an object keyed from 1 and a set is an array.
- `step(action, from, to)` labels arrows with what the user sees happen; actions with the same transition share one label and one arrow.
- A step that needs a condition carries it in brackets in the user's words; when a hidden value decides the target, name the outcome in the label.
- In a regions chart do not write other-region conditions by hand: the tool adds them, and a custom bracket overwrites them.
- `group(vars)` with `colors` (`blue`, `orange`, `purple`, `yellow`, `teal`, `tan`, `pink`) colors states by phase; a chart state whose model states fall in different groups gets no color. `title` sets the heading.
- `state`, `group` and `step` depend only on their arguments; each is called once per state or step and the answer is reused by chart and report.

## Keep it readable

- Steps that stay inside one state label are omitted, so split a label when the user must see such a step.
- Aim for at most 20 arrows: coarsen labels first, merge values that behave alike, drop details the user does not need.
- When simplifying, keep every bug-path state and mark; never turn always-breaks into may-break or merge states that break different rules.
- Only if still too busy, return `null` from `step()` for unneeded steps (a universal reset, a duplicate arrow), and then:
  - keep every chart state reachable by arrows from a start state;
  - keep at least one outgoing arrow from every state that can step in the model;
  - hide all steps behind an arrow or none, so hiding never narrows its condition;
  - list the hidden steps in the hand-off.

## Reading marks and limits

- A state is marked `breaks` when all model states behind it break a rule, `mayBreak` when only some do; the hand-off says which state breaks which rule.
- With `VIEW` or `SYMMETRY` an arrow can point to a representative state; say so in the report.
- Rules are checked on states beyond constraints, but those are not explored or deadlock-checked; they are drawn only where a shortest bug path ends there.
- After a rule breaks, it is dropped and the run repeated until no more break, so every broken rule is found, on a fixed single-worker config.
- Reruns are capped at 100,000 distinct states; rules that hit the cap or an error are listed as not checked, never as holding. Shrink the model to check them.
- The raw checker output of the config as written is kept (`tlc.out`), plus `tlc-RULE.out` for each broken rule whose trace the chart does not draw.
- Above 500 states only bug paths are drawn (no chart if nothing breaks); every rule is still checked and the report states the state count. Shrink the model to draw all.
