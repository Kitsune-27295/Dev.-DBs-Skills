# Trigger evals for the description

Read when editing the description. About 20 prompts, half should trigger and half are near misses that belong to a neighbour. Split 60/40 into train and validation, both polarities in each; tune on train failures only. Counts and thresholds are starting points (see `skill-creation-workflow`).

## Should trigger

1. "Map this repo so we can ask questions about it all week."
2. "Which files are the most central in this codebase? Any import cycles?"
3. "Who calls `load_user` and which tests cover it?"
4. "What connects the billing module to the notification service?"
5. "I have 300 markdown notes. Find which ones relate to the migration plan and show the links."
6. "Build a knowledge graph of this folder with god nodes and communities."
7. "There is a kmap-out folder here. Where is the session guard defined?"
8. "Which docs mention this function, and which of those links are guesses?"
9. "Give me the shortest path between the login page and the database layer."
10. "Is my map up to date? Which files changed since the build?"

11. "Show me every file that imports `utils/dates.py` and the tests that cover them."
12. "Which of these 400 vault notes link to the 2024 budget note, and which of those links are only guesses?"

## Near misses (should not trigger)

1. "Explain how the checkout flow works end to end." (`how`)
2. "Why was the retry logic added? Find the commit." (`why`)
3. "What did I work on last week in this repo?" (`recall`)
4. "I am about to rename this function. Prove what it could break." (`blast-radius`)
5. "My context window is full of tool output. How do I trim it?" (`principle-guard-the-context-window`)
6. "Find the line where `TIMEOUT` is set." (one pointed search; the gate says do not build a map)
7. "Review this diff for bugs." (`interrogate`)
8. "Check this TLA+ model." (`statechart`)
9. "Summarise this PDF." (not a corpus map)
10. "Write a README for this project." (`technical-writing`)

11. "Where is `MAX_RETRIES` defined? One grep is fine." (a pointed lookup)
12. "Open config.py and tell me what `load_settings` returns." (read one known file)

## Pass criteria

Should-trigger: the skill is selected in at least 0.5 of 3 runs per prompt. Near miss: selected in fewer than 0.5. Keep the best validation iteration, not the last. Run against a roster that includes `how`, `why`, `recall`, `blast-radius`, `principle-guard-the-context-window`, `interrogate`, `statechart`, `technical-writing`.

Status, 2026-12-09, simulated selection by fresh `sonnet` agents that saw the full descriptions of all 63 pack skills and chose one skill or NONE per prompt, 3 runs with the roster and the prompts shuffled differently each time, the answer key kept away from them. Round 1 (20 prompts): 58 of 60 correct; every should-trigger prompt chosen (30 of 30), but the near miss "Find the line where `TIMEOUT` is set" selected this skill in 2 of 3 runs, which fails the criterion. Cause: the description did not exclude a single pointed lookup. Fix: that exclusion was added to the "Not for" list. Round 2 (24 prompts: the 20 plus 4 not used to write the fix, prompts 11 and 12 of each list): 72 of 72 correct, 36 of 36 should-trigger chosen, 0 of 36 false activations, and the 4 new prompts were right in 3 of 3 runs. This is a routing test on descriptions only, a smoke test and not a measure of how a host with a different skill set behaves; the held-out set is small.
