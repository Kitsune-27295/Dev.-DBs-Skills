# Trigger evals

Last verified 2026-11-27. Starting points for tuning the description, not laws.

Should trigger:
1. "The subagent says the migration is done and all tests pass. Can I tell the user it's finished?" -> `verification-loop`
2. "Before I say this refactor is fixed, what proof do I need and who should check it?" -> `verification-loop`
3. "My agent loop keeps retrying the same failing check; when should it stop and escalate?" -> `verification-loop`

Near-misses:
1. "Write a failing test first, then make it pass, then refactor." -> `tdd`
2. "Review this diff for style and correctness against our standards." -> `code-review`
3. "The Playwright suite fails intermittently on CI, classify the failures." -> `playwright-qa-orchestrator` (or `ci-test-reliability` for non-browser flakes)

Added with the 2026-12-01 merge (ticket 78):
4. "Should I set up an agent that keeps fixing lint errors overnight until CI is green?" -> `verification-loop` (four-condition gate, phases)
5. "The agent rated its own work 9 out of 10; can I accept it?" -> `verification-loop` (self-score is not proof)
6. "Two reviewers must both sign off on this auth change; how do I set that up?" -> `verification-loop` (dual review)
