# Automated Task-to-PR Review Loop (`ponytail-task-to-pr`)

Read when running an end-to-end worktree -> PR -> automated review-and-fix loop (up to 10 rounds) or resuming an existing PR with unresolved review threads.

1. **Worktree & PR setup:** resolve git common dir via `git rev-parse --path-format=absolute --git-dir --git-common-dir` so worktrees share the repo safely, implement on a feature branch, verify tests, and open the PR only with explicit user authorization.
2. **Fresh-context review rounds (cap: 10):** invoke `interrogate` in a fresh context window against the pinned PR diff, batching all valid findings into **one** `gh api repos/{owner}/{repo}/pulls/<n>/reviews` `COMMENT` payload (verifying diff line numbers before posting so GitHub does not reject the review).
3. **Persistent `decisions` ledger:** track rejected findings across rounds (reason + location) so subsequent rounds do not re-flag settled trade-offs unless concrete new evidence appears.
4. **GraphQL `reviewThreads` loop:** query `reviewThreads`, fix valid issues, reply to every thread, and resolve fixed threads + agent-created threads — **leave rejected human threads OPEN** after replying so the human author can confirm.
5. **Preserve inline anchors:** never `git push --force` while review threads are active; append regular fix commits so GitHub keeps thread anchors attached to the exact lines. On resume, reconstruct `decisions` and the `round N` counter from existing PR comments.
