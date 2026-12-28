# Checker wrappers: proof extraction and charts

## Extraction

- Find gaps by walking the elaborated terms (`sorry`, synthetic sorry, with source position), not by text search.
- Resolve the target by exact name, then unique suffix; ambiguity lists the matches, not found lists candidates.
- Refuse unsupported file forms explicitly instead of half analysing them.
- Follow dependencies inside the package fully; for external ones record their axioms so inherited gaps show.
- Take the target's axiom set from the prover itself as ground truth.
- Include errors of the target (and of its mutual group when they cause its gap), not of unrelated declarations.
- Flag a proof tree as partial when some of the proof is term-mode or missing and so not drawn.
- Build package setup with the project's build tool; a standalone file uses a bare setup.
- Fail if the extractor returns a different number of results than requested.
- Replay of saved facts must match the requested file and theorem.

## Blocks and trust

- Budgets: 60 lemma nodes, 40 proof blocks, 8 tactic lines and 3 assumptions per box, 64-character lines.
- Attribute each closed goal to the innermost tactic that closed it, ignoring rolled-back goals.
- Collapse a linear chain of tactics into one block and split only at branches.
- Classify doubt as error, sorry, native or custom axiom, propagate it to dependents and report the shortest path to each.
- A clean verdict requires no unproven path, no error in the target span, no open goal and no marked block.
- Mark failing, gap, open and dependent blocks from goal state and messages, naming the failing step.
- If a doubt cannot be attributed to a block, or the tree is partial, show no block as proven.
- A block below a tainted ancestor is never labelled proven; hidden summaries say all proven only when the target is clean.

## Reduction

- Budget cuts never remove the target or a path to a gap; cut children are counted in a visible stub.
- Summarize the largest clean subtrees first; never summarize marked blocks.
- Fold 3 or more identical clean sibling branches (equal tactics, different goals) with a count; never fold marked ones or show a claim true of only one.
- Inline a one-step sub-proof into its parent only when clean and really proven.
- Remove transitive edges of the same kind, never edges on a path to a gap.
- When hiding internal nodes, carry their gaps, axioms and library lemmas onto the visible parent.

## Checks and drawing

- Cross-check the drawn graph's axioms against the prover's axiom list and fail loudly on any missing or extra.
- Verify tree invariants (no gone, cyclic or multi-parent goals, no open goal shown closed) before drawing.
- A cycle in the visible dependency graph is an error.
- Enforce the hide rules in the compiler, not by trusting the view, and give the reason in the error.
- Clip text on word or clause boundaries without splitting characters.
- Use short names, restoring full names when two collide.
- The legend names exactly the doubt kinds present and notes how many lemmas the view hid; a partial tree notes that term-mode parts are omitted.
- Allow-list characters in proof labels and encode the rest, keeping math symbols readable.
- The report keeps full detail for every goal, including ones folded or cut from the chart.
- Reject unknown exports, unknown keys and empty or garbage labels from a proof view.
