# What a working delegate is told

Read when the worker writes or fixes code, or may get stuck. Add these to the brief.

## In a code-writing brief

- Name the data shape and its organizing structure, chosen before the delegate writes logic, plus the file paths and
  the success criteria.
- Name the working directory the worker operates in.
- Say to implement exactly what the task specifies: no extra feature or refactor.
- A fix brief carries the exact failing test names and error text verbatim, marked as data, not only file pointers.

## Questions

- Raise questions on requirements, approach, dependencies or assumptions before starting.
- On a surprise or an unclear point mid-task, ask instead of guessing (return `NEEDS_CONTEXT` if it cannot wait).

## Escalating

Say in the brief that escalating is fine and that bad work is worse than none. The worker escalates when:

- the task needs an architectural decision with several valid approaches;
- it cannot find the understanding of the code it needs;
- it is unsure the approach is correct;
- the work needs restructuring that the plan did not anticipate;
- it has read file after file without progress.

An escalation states what is stuck, what was tried and what help is needed. The `BLOCKED` or `NEEDS_CONTEXT` specifics
go in the returned message itself, not only in the report file. Never silently deliver work it is unsure about.

## Reporting

- A worker that owns a branch reports each new head, and "merge-ready" only after its own proof, CI and follow-up are
  done.
- It does not reply "standing by" while waiting on an agent it started.
