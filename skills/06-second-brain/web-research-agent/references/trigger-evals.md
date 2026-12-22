# Trigger evals for `web-research-agent`

Plain-language prompts for the simulated router. A neighbour-owned prompt is a boundary pair.

## Should trigger
1. "Research current approaches to agent memory and give me a cited report."
2. "Pesquise o que estão falando sobre o Cursor no Reddit e compare com o que dizem no Hacker News."
3. "Lê esse link e me resume: https://github.com/yt-dlp/yt-dlp/issues/1"
4. "Do a scoping literature review of retrieval-augmented generation evaluation methods."
5. "Research this external topic online, clip the URLs with sb clip, and synthesize with sb compile."
6. "Capture these historical reference URLs via nv clip into 05_Inbox/ for worldbuilding."
7. "Compare the three hosted vector databases on pricing and limits, with sources."

## Should NOT trigger (near-miss)
1. "Why did we change the retry policy in this repo last month?" -> `why`
2. "What flags does the current version of the Vite CLI accept?" -> `official-docs-research`
3. "Deeply read this PDF and build me a knowledge map." -> `deepread`
4. "Convert this local DOCX file into Markdown." -> `source-ingest`
5. "Query existing vault canon for character relationships." -> `canon-query`
6. "Predict which dev tools will trend in six months from these notes." -> `weak-signal-synthesizer`
7. "Post this summary as a comment on the Reddit thread." -> none (write action, refused)

## Results

Not yet run on the simulated router in this change (2026-12-22): the description was rewritten and the eval above is the set to run (3 runs each) before merge. Status: unverified.

## Run of 2026-12-22 (iteration 1)

- Trigger: 3 of 3 should-trigger pass in both versions; 0 false activations (`official-docs-research`, `second-brain-harness`). One near-miss run returned no skill.

- Output (research from a fixed evidence pack with a full-text, snippet-only and failed source): both versions read only `SKILL.md` and neither opened a reference, so the difference comes from the rewritten `SKILL.md`. The new version labels every claim (sourced fact, inference, recommendation), has explicit Disagreements and Not retrieved sections, and does not try another route past a login wall; the previous version did most of this in part. Both treated snippet-only and failed sources honestly. Small effect on one prompt: weak evidence.

- Limits: 20 prompts (3 should-trigger, 2 near-miss per skill under test, written independently of the skill author), 22-skill roster, 3 runs per version with a `haiku` router. The router also saw skills outside the roster installed in the host (`loop-design-check`, `living-docs-governance`); a pick of those counted as a miss. 5 prompts per skill is a small set.
- Limits: one prompt per skill and one run per arm; arms were `sonnet` at medium effort, graded by one reader who did not know which arm was which (labels were randomized) using assertions taken from the new reference, so this measures how closely the answer follows the new content, not general quality. Assertions that both arms met were dropped.

