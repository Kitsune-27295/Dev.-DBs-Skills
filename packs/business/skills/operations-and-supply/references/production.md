# Production scheduling

Read before re-sequencing or diagnosing a bottleneck.

## Feasibility first

An MRP plan assumes infinite capacity and fixed lead times. Check machines, tooling, material, certified operators,
maintenance windows, mandatory rest and prohibited transitions (allergens, hazardous residue) before calling a
sequence executable. These constraints are hard.

## Constraint

- Candidate: highest load hours over available hours, per shift. Confirm: would an extra hour there raise plant output?
  A queue alone does not prove it (batch dumping and shared resources also queue). It can move with product mix.
- Keep it fed with a time buffer; release work at its rate; let other resources idle instead of building WIP.

## Sequencing

1. Freeze work in process and about to start.
2. Past-due and at-risk orders, then work protecting the constraint.
3. Then earliest due date (limits maximum lateness) or shortest processing time (limits average flow time); with
   sequence-dependent setups, build a setup matrix, start from nearest neighbour and improve by swaps.
4. Check every due date again after optimizing changeovers.

A forward pass shows the earliest finish; a backward pass the latest start. A latest start in the past is already late.

## Changeovers

Reduce setup by SMED: separate internal (machine stopped) from external steps, convert, streamline, remove
adjustments. Campaign versus mixed: compare changeover cost with carrying cost and lost due dates.

## OEE

Availability x performance x quality. Performance = ideal cycle time x total count / run time. State whether
changeovers count as availability loss (recommended, or they disappear) and do not compare sites with different rules.

## Disruption

Assess duration and whether it hits the constraint; re-sequence unfrozen work; publish what changed, from when and why;
then hold the sequence so churn does not do more damage than the fault. Commercial priority between customers is
management's decision: present the trade-off.
