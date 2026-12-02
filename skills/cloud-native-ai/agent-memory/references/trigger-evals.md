# Trigger Evals: agent-memory

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 8/8 (train 5/5, validation 3/3); should-not-trigger 3/3 (train 2/2, validation 1/1). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-12-01. Starting points for a description check, not a measured result.

## Should trigger: session flow
1. "We are wrapping up for the day: write what we decided, what is in flight and what tomorrow's session should read first."
2. "The context just got compacted and I lost where we were. Re-ground me before editing anything."
3. "Where should a lesson like 'dry-run migrations first' live so future sessions see it, and how long may it be?"

## Should trigger: trust sweep
1. "Audit my agent's notes: half of them mention paths from before we renamed the repo."
2. "The agent confidently used a config path from memory and it was wrong; make sure that stops."
3. "Set up a monthly check that marks old memory entries as verified, stale or contradicted."

## Near-misses between the two modes (both stay in this skill)
1. "What should the agent write to memory at the end of this session, and is last week's entry still true?" -> wrap-up block first, then sweep one entry.
2. "Before I trust the handoff row from last month, check its paths still exist." -> sweep (cheap verification), not a new handoff.

## Near-misses (other skill)
1. "Summarize this conversation for another agent to pick up right now." -> `handoff` (workflow-mattpocock, one-off)
2. "Write the ADR for choosing Postgres, with context and consequences." -> `adr-architecture`
3. "Which rules belong in CLAUDE.md versus a hook?" -> `skill-orchestrator`

## Cases added with the 2026-12-01 merge
1. "The agent keeps relearning that our migrations need a schema diff; store that as a reusable rule with how sure we are." -> this skill (instinct with trigger, action, evidence; confidence step).
2. "This pattern worked in repo A and B; should it become a global preference?" -> this skill (promotion needs two projects, a person confirms).
3. "Notes live in issues, a local file and an archive and they disagree; which wins and which way do we sync?" -> this skill (truth order, downward sync).
