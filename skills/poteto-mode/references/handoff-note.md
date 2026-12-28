# Handoff and resume notes

Read when writing a note that another session or agent will continue from.

- Start with the date and time, and say that each claim was true then: branches, pull requests, issues, running processes
  and files may have changed, so check them before acting. Prevents: acting on stale state as if it were current.
- Point to specs, plans, decision logs, issues, commits and diffs by path or URL instead of restating them; copies
  drift.
- Name the skills the next session should load.
- Fit the note to what the next session is for, when the user said.
- Redact keys, passwords, tokens and personal data.
- A context about to be compacted counts as the next session: write the note before that happens.
- A note that only hands over context goes to the temporary directory, not into the repository. If it must survive a
  reboot or cleanup, use a durable place and say where.
