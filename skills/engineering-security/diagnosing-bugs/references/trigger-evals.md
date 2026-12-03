# Trigger-Evals

---

## Merged from `cross-layer-value-trace` (2026-12-03)

# Trigger evals

Last verified 2026-11-27

Should trigger `cross-layer-value-trace`:

1. "The dashboard says 0 alerts but the monitoring system is clearly down. How do I find where that comes from?"
2. "The revenue total on the report page differs from the one on the home page. Find out why."
3. "This CPU figure looks live but is minutes old. Trace where the timestamp gets lost."

Near misses (expected owner in parentheses):

1. "The API throws a NullPointerException on this request." (`diagnosing-bugs`)
2. "The dashboard takes eight seconds to load." (`application-performance`)
3. "Review my whole app for the usual AI-built mistakes." (`fundamentals-audit`)

---

## Merged from `incident-handling` (2026-12-03)

# Trigger evals: incident-handling

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 9/9 (train 5/5, validation 4/4); should-not-trigger 4/5 (train 3/3, validation 1/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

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
