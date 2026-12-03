# Lanes, pipelines, loops and evaluator pairs

Read when you plan the split of a large task, run a merge queue, operate a long loop, or pair a generator with a strict evaluator. Roles, board, ownership table, stall and stop rules stay in `SKILL.md`; model tier, effort and cap numbers stay in `model-effort-routing`. Multi-voice decision support is `multi-agent-coordination`, not this file.

## 1. Lane matrix

Before launch, give every lane one row: **parallel** (no shared input or output with another lane), **sequential** (needs an earlier lane's result) or **gated** (waits for a named check or a human yes). Write the matrix next to the ownership table.

- **Isolated writes:** each lane writes to its own file, worktree, branch or service. Merge only after compatibility between lanes is proven (the check after each merge in `SKILL.md` section 9).
- **Bounded homogeneous work** (the same operation over many records): prepare the invariant inputs once; revalidate version and permissions right before each effect; keep evidence per record, not one summary for the batch.
- **Close with a verification table** (lane, check run, quoted result, verdict), never with a speed claim. Fast and unverified is not a result.

## 2. RFC pipeline and merge queue

1. Split a large RFC into **units**, each with its dependencies and its own acceptance tests; a unit without a test is not ready to hand out.
2. Run units in dependency order through a **merge queue**: each unit's branch is rebased on the current head just before it merges.
3. After the last merge run one **whole-system verification**; per-unit green is not system green.

## 3. Work card and single integrator

Each unit travels on a card: owner, file scope, state (backlog, claimed, in progress, in review, merged), evidence, merge condition.

- **Claim** a unit with a stamp (who, when) and an audit comment on the card; an unstamped unit is unclaimed.
- **Unblock sweep:** periodically list blocked units and reopen those whose dependencies have closed.
- **One integrator** resolves conflicts and performs merges; no two writers overlap. When several models take part, only one writes to the filesystem; the others return **proposals** (diffs or text) and never edit.

## 4. Loops that run unattended

- An **explicit stop condition is mandatory** and written first, and the tests are green before the first iteration, so a failure means something the loop did.
- Choose **safe mode** (small steps, a check after each, confirmation on risky actions) or **fast mode** (larger steps, checks at checkpoints) and write the runbook for it: start, what to watch, when to stop.
- **Intervene when the loop stalls** (no progress across the agreed number of iterations): stop it, read the last evidence, re-brief or end it; do not let it burn budget.

## 5. Generator and strict evaluator (large tasks only)

- The evaluator is a **separate agent, deliberately strict**, with a written rubric, and it tests the **running** result (the app, the endpoint), not the diff.
- Before any code, generator and evaluator agree a **sprint contract**: what will be built and what passing means.
- Budget **5 to 15 iterations** with an explicit cap. Use it only for large, ambiguous builds; a simple fix does not earn two agents.

## 6. Completion contract

The final message of any agent is its deliverable. No fire-and-forget at any depth: whoever delegates owns collecting the result. Do not re-delegate a task that was already sized for one agent; hand it down once.
