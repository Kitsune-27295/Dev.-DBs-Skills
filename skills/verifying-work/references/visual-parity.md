# Visual parity

For a migration or rewrite that must look exactly like the original. The baseline is the specification.

1. Before changing anything, build a screenshot harness of the component across its states, plus the target when two implementations must match. No baseline, no parity claim.
2. Judge equivalence by image diff, not by eye. Never edit the baseline, change the harness or restructure the component to make a diff pass. If the baseline looks wrong, stop and ask.
3. Migrate one component at a time, shared primitives first. In parallel work each component has one owner and its own worktree.
4. Verify each component by image diff. Any nonzero diff fails: investigate the pixel delta and repeat until it is zero. If it cannot reach zero, report the remaining delta and its cause instead of loosening the check.
5. Report the components migrated, the diff result of each, the harness location and what is left.
