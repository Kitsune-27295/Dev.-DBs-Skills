# Trigger evals

Read when editing the description. Prompts are written in plain user language, several without naming "clean room". **Status: run once in simulation** (a router of sub-agents over a roster of neighbours, 3 runs per prompt, 26 prompts, two rounds, same model family as the judge). Final round: 10 of 12 should-trigger prompts fired in at least 2 of 3 runs, 0 of 14 near-misses fired (0 of 42 runs); the two misses were website-from-screenshots scoring prompts, now listed as near-miss 11 because `craft-anything-rebuild-workflow` owns them. Small sample, one held-out prompt set partly seen in round 1, no real host listing: read the rates as a smoke test.

## Should trigger

1. "I want to recreate an old shareware game as a new open-source engine. I only have the exe and I can play it. How do I make sure mine behaves the same without copying anything?"
2. "The vendor's command-line tool is closed source and the licence forbids decompiling it. We still need a compatible replacement. How should we go about it?"
3. "The library is MIT and I have the whole repo. Do I still need a clean room if I rewrite it in Go, or can I just port it?"
4. "I rebuilt a file parser from captured sample outputs. My comparison says 100 percent exact but I do not trust it. How do I test the checker itself?"
5. "We worked out a proprietary file format from sample files. Set up the baselines and a way to track which behaviours are really verified."
6. "One agent should watch the app and write a spec, a second should write the code without ever seeing the app. How do I enforce that and not just ask nicely?"
7. "Lock the expected outputs before I run my candidate against them, so nobody can tune the code to the answers."
8. "The original program has a bug and my version fixes it on purpose. How do I record that so my diff against the original does not flag it, and so nobody reverts it?"
9. "I am allowed to read the source of this tool, but I still need proof that my rewrite behaves the same on edge cases. What is the method?"

## Near-miss (should not trigger this skill)

| # | Prompt | Neighbour that owns it |
|---|---|---|
| 1 | "Port our 40k-line Python billing service to Rust and keep the outputs identical for the same seeds." | `codebase-migration-protocol` |
| 2 | "What could break elsewhere if I change the shape of this API response?" | `blast-radius` |
| 3 | "Is the 2x speedup my benchmark shows real? Check the measurement." | `benchmark-checklist` |
| 4 | "Use REA to decompile the function at this address and explain what it does." | `reverse-engineer-anything` |
| 5 | "Design the module boundaries for the new service before I write any code." | `architect` |
| 6 | "Write a SKILL.md for our release checklist." | `skill-creation-workflow` |
| 7 | "Write a legal opinion on whether my clone infringes the original's copyright." | none (legal advice is outside this skill; a lawyer decides) |
| 8 | "Write unit tests first for my new date parser, then implement it." | `tdd` |
| 9 | "Summarize what the MIT licence requires me to keep when I copy a file." | none (licence reading; this skill only asks you to record the answer) |
| 10 | "Compare the performance of two sorting implementations I wrote." | `benchmark-checklist` |
| 11 | "Plan a website rebuild from screenshots: how to score it against the original, what the pass threshold is, and when the agent must stop so it does not loop forever." | `craft-anything-rebuild-workflow` |

Boundary pairs: should-trigger 3 and near-miss 1 share "rewrite in another language"; the deciding words are "clean room or port" and "proof for edge cases" (this skill) versus "port the whole codebase with parity" (migration protocol). Should-trigger 9 sits next to near-miss 1 for the same reason: here the question is the proof method, not the port. Near-miss 11 is the other boundary: a website rebuild with a visual score and a stop rule belongs to the Craft Anything loop; the method of contract, baseline and oracle for any target stays here.
