# Trigger evals: incident-handling

Last verified 2026-11-27. Prompts are starting points, not a scored run.

## Brief and analyst phases

Should trigger (`incident-handling`):
1. "The integration test fails after my fix and I do not see why; get someone looking at the cause while I keep going."
2. "A guard refused my commit and I believe it is wrong. Hand the investigation to a background agent."
3. "A user reports a regression I cannot reproduce; brief a subagent to find the root cause."

Near-miss (other skill):
1. "Walk me through reproducing and bisecting this bug." Expected: `diagnosing-bugs`.
2. "Which model and effort should the subagent use?" Expected: `model-effort-routing`.

## Postmortem phases

Should trigger (`incident-handling`):
1. "The nightly load wrote zero rows for three days and we restored from backup. Write up what happened."
2. "Draft the incident report for yesterday's outage; I have the logs and the chat export."
3. "We need a postmortem with action items and owners after the bad deploy was rolled back."

Near-miss (other skill):
1. "The service is down right now, find the cause." Expected: `diagnosing-bugs`.
2. "Do a retro on this coding session: what went well?" Expected: `retro`.
3. "Save a one-line lesson about this mistake for future sessions." Expected: `agent-memory`.

## Near-misses between the phases (still `incident-handling`; pick the phase)

1. "The failure is fixed and the analyst's report is in; now write the postmortem." Phase "analyst returned" first (verify the proposal, record the lesson), then the "incident over" phase.
2. "We are mid-incident and the analyst has not returned; start drafting the timeline." Roles and live state phase (the scribe note is the future timeline source); the full postmortem waits until the incident is over.
3. "Write a postmortem for this bug we fixed in ten minutes, nothing was lost." Check the postmortem triggers; a small lesson goes to `agent-memory`, not a postmortem.
