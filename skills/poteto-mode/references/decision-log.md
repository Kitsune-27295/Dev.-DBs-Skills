# Decision log: helper, runs, audit, review

Read when writing to or auditing a decision log. The columns and row rules are in [long-runs.md](long-runs.md).

## Writing

- Keep exactly one canonical log per run. Default path: `decisions.tsv` in the work directory, or `.audit/<task-slug>.tsv` when several efforts run at once.
- Run `bash scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>` from this skill's folder, or pass the full path to the script. It stamps the UTC time, writes the header on first use, creates the directory, cleans each cell and refuses a wrong argument count.
- Appending by hand, write the header by appending, never truncating: a network mount can report an existing log as empty, and `>` would wipe the rows.
- Treat cells from generated or user-supplied text (pull request titles, filenames) as hostile, also when appending with plain `printf`.
- The why column is in plain words; state a driving principle plainly, not as a jargon tag.
- `result` records the outcome or predicate state: tests green, reverted, inconclusive, open.
- Write rows in plain concrete language (`technical-writing` applies to log text).
- In a loop, log one row per iteration.
- Prefer evidence produced by committed scripts over hand-made one-offs.
- Commit the log only where the project's rules allow it, and only when a reviewer needs it.

## Runs sharing a log

- A run is one conversation, including its later turns and summaries; a pickup, a replacement agent or a new chat is a new run.
- Before writing again in a later turn, read the last rows; after another run's `start` row, write a new `start` row.
- A `start` row names the `ts` range of the earlier rows this run did not write, and its evidence names this run (such as an agent id). Use `start` for nothing else.

## Audit before handing back

- Audit against this run's own transcript only; never glob other projects' or chats' transcripts.
- Walk only this run's stretches, from its `start` rows to another run's next `start`; leave other rows unless your own work disproves one.
- Check that every row maps to a real decision or action, that its evidence resolves, and that no fork, pivot or abandoned approach is missing.
- Never edit or remove a row, even an invented one; append a superseding row with a pointer that resolves.

## Review

- Every logged run gets a reviewer in a fresh context over the log and the transcript, on a different model where available. Another vendor only when the user has approved sending the data there; if the review did not happen, say so.
- The reviewer flags weak evidence, skipped checks, scope creep, choices risky in hindsight (premature, symptom papering) and gaps a casual skim would miss. It does not redo the work.
- The reply for a logged run ends with an Attention section: "reviewed by <model>" then flags tied to rows, or "No flags". Never omit the model.
- To read a trail: top to bottom, follow the evidence pointers, spot-check; `column -s$'\t' -t decisions.tsv` renders it in a terminal.
