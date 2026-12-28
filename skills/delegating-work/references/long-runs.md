# Long and unattended delegated runs

Read when workers run for long, on a recurring timer, or the user puts the run on hold.

## Records

- For each spawned agent record id, state and a stuck-after time taken from past runs of its kind, in a durable store,
  so the coordinator can probe orphans when a parent dies.
- Every recurring tick prompt restates the standing restrictions (for example, no merge), so each tick sees them.

## Audit

- Audit on a fixed period until no delegated work remains, since agents stall silently. Arming a timer needs the user's
  go.
- Each tick rereads the procedure from trunk and fixes record drift (an unreported head, an unrecorded agent) by having
  its owner record it.
- Probe every agent down to the leaf workers and judge by side effects (pushes, rows, files), not status text or
  summaries.
- Stuck: errored, cannot start turns, or nothing new past its stuck-after time (an owner: no push or trail row by the
  first tick). One waiting on you or the user is not stuck: answer it.
- Replace a stuck agent at once, without waiting for its stop to take effect, keeping one writer per branch.

## Waiting and holding

- When you are idle, wait in stretches of five to ten minutes; between stretches post one status line and list the live
  children.
- On a user hold, send every owner an order of zero writes; each reports its state and keeps its brief until released.
