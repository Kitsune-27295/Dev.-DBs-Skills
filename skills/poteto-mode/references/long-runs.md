# Long runs

Read when work is unattended, spans sessions or phases, is paused or picked up, or fits no stage skill.

## Contents

- Design the phases
- Loop until the predicate holds
- Decision log
- Queues and ticks
- Waiting on events
- Pause
- Pick up
- Hand back

## Design the phases

For a task no stage skill fits, the first deliverable is the workflow. The first task-list item is reading `engineering-principles`; the phases follow as items.

1. Frame: the done predicate, the scope counted in rough units, the blockers found while looking, and the rigor level. Irreversible steps and wide blast radius get more gates and artifacts; cheap reversible steps get fewer. When unsure of the rigor level, choose the higher. For a run of hours, present this framing and its tradeoffs once before committing.
2. Build the check before the work and capture the baseline from the unchanged state, so results read as old value against new value.
3. Split into small units that can land alone, riskiest unknown first. Design one-way doors with `designing-changes`.
4. Parallelize only across real seams, one writer per file or branch (`delegating-work`).
5. Write the phase list down. It is what a person reviews.
6. Size each phase: cap the files it touches and set a turn budget.

Then add the steps to the task list and run them under the loop below; a design left as prose is not done. Add each decision-log row as its step lands, not the whole trail at the end.

## Loop until the predicate holds

Each iteration is an experiment: state the hypothesis, make the smallest change, measure on the real artifact, keep it if it advanced, otherwise take your own edit back out. Undo only the lines you added, never with a checkout, restore or stash of files that may hold the user's edits. Commit kept work only where the project's rules allow it. Changes that "might help" do not stay.

The done predicate of an unattended loop must be able to pass or fail and be runnable at every iteration; "make it better" or a duration is not one.

Before an unattended loop, set a hard cap on iterations, wall clock and spend, stop on whichever comes first and hand back. Keep the counters in a file, so a rerun or "try again" does not reset them; if a spend cap was set and spend cannot be read, say so before starting and bound the run by iterations and wall clock. Write into the predicate the moves that do not count, such as deleting or weakening a test, or a loop will find them.

A verdict is verified, not verified or inconclusive, and inconclusive is not a pass. When something passes too easily, suspect the way it was observed. Report a negative result as plainly as a pass; never hide one. A plateau is a reason to change approach. A hypothesis that was measured and taken back out under a fixed stop condition is an experiment, not one of the failed fixes that trigger the retry limit.

Problems found mid-run that block the goal are yours to fix, as separate changes. Return to the predicate after each. So are reversible problems that only support it, such as a broken tool, a related bug or a flaky check. If the gate itself is wrong, fix the gate in its own change instead of routing around it. A correction that recurs becomes a test, lint rule or script.

## Decision log

Read [decision-log.md](decision-log.md) for the helper script, runs that share a log, the audit and the review.

Any work that needs an audit trail uses this one format instead of inventing another. One append-only tab-separated file, one row per decision or checkpoint, with the header:

`ts	phase	decision	why	evidence	result`

- `ts` is ISO 8601. Cells are one line. `evidence` is a pointer (file and line, commit, artifact path), not prose.
- Log forks chosen, units completed with their check result, pivots and reverts with the trigger, blockers, fixed gates. Skip routine actions.
- A wrong row is superseded by a new one, never edited, so the history stays honest.
- Strip tabs and newlines from cells. Prefix a cell that starts with `=`, `+`, `-` or `@` with a single quote, because a spreadsheet would run it as a formula.
- A run that adds to a log written by another run starts with a row whose phase is `start`.
- Start it soon after the run starts, on storage that survives the session or machine dying.
- Keep it out of version control unless a reviewer needs it to trust the result.

Before handing back, compare each row of this run with what actually happened: evidence resolves and shows what the row claims, no decision that shaped the work is missing. Then have the log reviewed as [decision-log.md](decision-log.md) describes.

## Queues and ticks

- A grant to run a queue covers only its items. Items the user reserved, and pull requests outside the queue, stop at merge-ready.
- A periodic check that changed something for the user ends with a catch-up; one that changed nothing stays silent.

## Waiting on events

To wait on CI, a merge or a long job, watch for the event where the host allows it, with a long timed fallback. With no event, check at an interval matched to how fast the result can change. Bound the wait and say what happens when it expires.

## Pause

Only on an explicit request to stop. "Keep going" is not one.

1. Finish the current atomic step or back out of it. Start nothing new and stop running subagents.
2. Take no irreversible or external action in order to pause.
3. Make the work durable as the project's rules allow: a clearly marked work-in-progress commit, or else leave the files and say they are uncommitted. Note a broken tree.
4. Write the resume note to a durable file: goal, progress, what is verified, current state, next step, key files, traps. Point to the decision log instead of copying it.

The reply states where the loop stands, what is on disk and what is only in your head, the commits you made, whether the tree is clean, and the first action on resume.

## Pick up

1. Find the prior trail: the resume note, decision log, plan, branch. Read only this project's records. Read summaries and the last entries first; give a long transcript to a subagent in a fresh context and keep its timeline. One transcript line can be enormous: check file size and line lengths before reading, and take small fields. Never print the whole file: get match counts and line numbers first, then read fields from those lines. A session transcript or a cloud run's link counts as a trail too.
2. Rebuild the state: branch and workspace, what landed, open items, decisions made. Treat decisions as settled unless new evidence contradicts them.
3. Compare done with planned, name the resume point, and do not redo finished work. Choose the verdict (continue the execution, ship a finished recommendation, ratify or override a prior conclusion, or postmortem a failed run), then route to that stage.
4. Check the inherited claims that the goal depends on against the real artifact. A prior self-report is not proof.

The reply states where the earlier work stopped, what was inherited and what was redone, and the outcome.

## Hand back

Check the whole against the predicate on the real product, not only the harness built for it. For a designed run, report the phases designed, the rigor level and why. Report the predicate, iterations, what landed, what was discarded, which condition ended the run, what is verified against the predicate, the log path, and what is still open.
