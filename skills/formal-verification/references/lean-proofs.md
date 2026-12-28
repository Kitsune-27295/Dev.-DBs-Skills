# Audit and chart a Lean 4 proof

## Input

- Name the theorem by full declaration name or a unique dotted suffix; ambiguity, unsafe declarations and non-theorems are errors.
- Run on a temporary copy of a Lake package: the check writes `.lake/` and may create `lake-manifest.json`, and the user's checkout stays untouched.
- Point `--out` at a scratch folder outside the repository.
- `--tactics` adds raw tactic lines to proof boxes, only on request.

## Outputs

- One run elaborates the file once and writes a lemma graph, a proof tree, a report and a versioned `facts.json`.
- `lemmas.mmd`: theorem dependencies, at most 60 nodes, docstring summary above the short name, a legend saying arrows mean uses.
- Edges through user definitions are dotted, compiler helpers are bridged solid, shortest unproven paths are thick.
- `proof.mmd`: at most 40 blocks, no type preambles or repeated case prefixes, standard case tags in plain words.
- Blocks show claims, new assumptions, lemmas used and outcome (proven, gap, failing step, open goal, depends on gap).
- `report.md`: verdict, shortest unproven paths, full axiom list, untruncated hypotheses, goals, tactics, statements and diagnostics of the target only.

## View module (`--view FILE`)

May give plain-English titles, lemma labels, group names, branch and case descriptions, keyed on stable node ids (`lemma`, `group`, `branch`, `caseLabel`, `title`).

The tool enforces, and an error names the attempt:

- a view never hides the target, a gap, a failing step, a custom axiom, a native computation or anything depending on them;
- a view never changes trust status or turns an unproven branch green; status styling comes only from tool facts;
- hiding a clean supporting lemma bridges its edges, keeps its axioms in the totals and records the hidden count in chart and report.

## Verdict

- Exit 0: closed, using no axiom beyond `propext`, `Classical.choice` and `Quot.sound`.
- Exit 1, an audit finding: `sorry`, a failing step, an open goal, unchecked native code such as `native_decide`, or a custom axiom.
- Exit 2, a tool error, distinct from a finding: invalid input, bad view, unsupported version or a failed internal invariant.
- Extraction executes package code. The charts explain a proof and never replace the standalone build or the axiom verification gate, and code from an untrusted source is not run unasked.
