# Handing work between a controller, an implementer and a reviewer

Read when one agent delegates implementation and another reviews it. From `obra/superpowers` (MIT),
own words. The stop rules of a loop are in `agent-loops-design-and-recovery.md`.

- **Pass files, not text.** The brief, the implementer's report and the diff live in files; the
  controller reads only the summary.
- **Pin the range.** Record the base commit before the work; review base to head and refuse an empty
  range.
- **The reviewer does not trust the report.** It reads the diff, runs the checks, cites file and line,
  changes nothing and spawns no one.
- **Fix, then re-review only the fix.** Cap the rounds. A dismissed finding is recorded with the
  reason, never dropped.
- **A step counts as done only when its command exits 0.** A script the agent chooses to run is not
  enforcement: `true` passes. What must hold goes in a hook or CI with a fixed command.
