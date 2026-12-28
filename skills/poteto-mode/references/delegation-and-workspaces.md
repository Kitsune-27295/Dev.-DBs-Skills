# Delegation and workspaces across hosts

Read before starting helpers, when coordinating a whole plan is costly, or when a host's worktree or sandbox controls get in the way. The brief, statuses and verification belong to `delegating-work`.

## Who does what

- Work stays inline by default. When a feature or bug fix is delegated, the lead keeps the design, plan, review and verification; the workers investigate and implement.
- Give each delegated unit a check that judges it. If a worker games the gate, discard that worker's own changes and harden the brief and the predicate.

## Spawning and waiting

- Fill every placeholder of a prompt template before dispatching it.
- Never copy a model name from a skill, table or old session into a dispatch; check it against the host's current allowed list.
- Set both model and reasoning effort on every spawn, because setting the model alone may reset the effort to that model's default.
- Suggest the user set a host-level default subagent model and effort, so an unlabelled spawn does not inherit the most expensive one.
- Where the wait call is event-driven, do not wait while you have local work; when idle, use long bounded waits of 5 to 10 minutes, not short polls that cost tokens each.
- After each bounded wait, post one status line, list the workers and chase any that finished without reporting.

## A nested orchestrator

- Opt-in only: when the user says the session model is too costly for coordination, dispatch one mid-tier orchestrator subagent to run the whole plan; it spawns the implementers and reviewers.
- Keep the workspace and progress ledger on disk, so the extra layer loses nothing.
- The orchestrator returns its rulings and deferred minor findings verbatim, and you relay them without summarizing.
- Nest only for a whole plan; wrapping a single task's dispatch adds cost and nothing else.

## Workspaces and sandboxes

- Look for the host's native worktree tool first. A manual `git worktree add` may leave the app's task, diff view and pull request controls on the parent checkout; if you fall back to it, tell the user before the first write.
- When a host tool creates a worktree without moving the session into it, run every command in the returned root, and pass the base ref you want if it is not the remote default.
- When the sandbox blocks branch or push, hand off with a suggested branch name, commit message and pull request text, and name the host's own control for the user to finish.
- Commit there only where the project's rules allow it; otherwise leave the files and say they are uncommitted.
