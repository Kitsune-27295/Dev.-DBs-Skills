# Plan template

Save the plan where the project keeps plans; the user's preference wins. With no convention, use a dated file name: `docs/plans/YYYY-MM-DD-<feature>.md`.

## Header

The title names the feature the plan delivers.

```markdown
# <Feature> plan

> **For agentic workers:** run this plan with the `executing-plans` skill.

Goal: <one sentence>
Architecture: <two or three sentences>
Stack: <key technologies>
Design: <path to the design; implementers read both>

## Global constraints
<one line each, exact values copied from the design; every task inherits them>

## Review focus
<up to five inputs or failure modes and the expected behavior, most likely first; or "checked, found none">

## Order
<task or pull request ids, what each waits for, which run in parallel>
```

## Task block

```markdown
### Task N: <deliverable>

Files: create <path>; modify <path>; test <path>
Consumes: <exact signatures from earlier tasks>
Produces: <names, parameter and return types later tasks rely on>

- [ ] Write test <name>: <assertions>
- [ ] Run <command>; expect failure: <reason>
- [ ] Implement <signature> in <path> <one line on the approach if open>
- [ ] Run <command>; expect pass
- [ ] Commit <paths>   (only where project rules allow it)
```

Where no cheap test exists, replace the first two boxes with the substitute check and its pass condition.

## Plans delivered as several pull requests

Open with what changes, the pull request ids in landing order and the dependency graph: which branch from the main line, which wait, and the files each may touch. One pull request is one change with its own evidence. Independent ones run in parallel from the main line, not stacked, so each lands on its own. Each section has boxes for:

- what it depends on, files edited, the one change, the result you can see
- unit check
- live check: a concrete scenario on the real surface and its pass condition
- performance check, when it can matter: metric, how it is probed, baseline measured first, the number that fails
- human review before merge, for a change to an interaction

A pull request counts as verified when all its check boxes are ticked. Opening and merging need the user's authorization.
