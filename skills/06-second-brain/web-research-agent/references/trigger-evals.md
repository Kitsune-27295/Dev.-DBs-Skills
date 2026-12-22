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
