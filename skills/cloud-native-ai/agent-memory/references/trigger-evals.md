# Trigger Evals: agent-memory

> **Scored run, 2026-12-01 (single blind pass).** A haiku-class router saw only the 112 name+description lines and the anonymized prompts of all 15 merged skills. Should-trigger passed 8/8; should-not-trigger passed 3/3 (a pass means the skill was, or was not, among the up to 3 skills chosen). Labels were derived from each case's `Expected` text; a few cases are mislabeled near-misses or sit between two skills, so read misses against the case, not as defects by default. One run per prompt, no train/validation split yet.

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
