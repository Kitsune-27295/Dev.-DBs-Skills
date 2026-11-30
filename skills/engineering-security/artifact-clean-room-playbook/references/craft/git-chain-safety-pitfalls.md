# Git and PR Chain Safety: 19 Pitfalls as a Checklist

Read before a commit, push, PR or merge, above all when an agent drives the chain. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Each row came from a real incident in the studied project; the cause and safe action are restated in new words. Tick them with [chain-safety-checklist.md](../../assets/craft/chain-safety-checklist.md). Read-only helper for rows 2, 4, 8, 9, 12, 14, 15, 19: `python -I scripts/craft_git_chain_check.py REPO`.

Two rules cover most rows. **Run each step of the chain alone and read its output.** **A state check must stop the chain: `test "$(cmd)" = EXPECTED && next`; printing a state is not failing.**

| # | Symptom | Cause | Safe action |
|---|---|---|---|
| 1 | Work began before its claim, on a branch without the type prefix | Claim recorded during PR prep | Claim and branch first; call a late claim late, never compliant |
| 2 | A commit and a force-push landed on the default branch | A switch succeeded, the pull refused (uncommitted changes), the failure was read as "still on my branch" | `git branch --show-current` before every commit and push; `git push origin <branch>`; commit or stash before switching; protect the default branch |
| 3 | A PR merged carrying only its claim commit | One command did commit, push, create and merge; the hook failed, the chain stopped, later lines still ran; hook used another toolchain | Separate steps; run hooks with the project's toolchain |
| 4 | Code reached the default branch that no check or review saw | A script waited for one green run, then merged whatever head existed later | Merge only the sha the green run tested (`gh run view ID --json headSha`, merge with the match-head option) |
| 5 | Squash commits lost their co-author lines | Newlines mangled by a one-line message pipeline | Write the message to a file with real line breaks; read the first merged commit's full body before the second merge |
| 6 | Squash subject names the wrong PR number | Number guessed before the PR existed | Take it from the create output (`${URL##*/}`) |
| 7 | Two PRs green alone, red together (a new rule and a new violator; a new check and new strings; a new catalog and a new string; a layout change and a test of the old layout) | Each branch tested against the old default branch | After a rebase over a merge, build and test the merged result (`git merge-tree` for conflicts, then a temporary merge branch with full tests, lint and architecture checks); rerun full checks on the default branch after serial merges |
| 8 | The same table row appears twice, each with a different update | Conflict resolution kept both sides | Merge the edits into one row; search for repeated first-column names (`--tables`) |
| 9 | A dependency change merged without its lockfile | Staged by directory, which skipped the root lock | Stage the manifest and lockfile together; read `git status` |
| 10 | Someone's superseded PR was rebased by force-pushing their branch | Rewriting another person's branch | Replay on a new branch, open a PR that says it supersedes, comment on the old one |
| 11 | Review fixes pushed to a PR that had already merged; later the same with a printed state | The state was read, not enforced | `test "$(gh pr view N --json state -q .state)" = OPEN && git push`; land late fixes in a new PR from the default branch |
| 12 | A bug report judged "fixed" against the default branch, though the reporter ran an older release | Compared with the wrong code | Find the release the report names; `git merge-base --is-ancestor FIX TAG`; match the message text it quotes |
| 13 | A PR showed clean and mergeable but nothing had run | CI jobs skipped while the repository was private | Read check conclusions, not merge state; run the steps locally with locked dependencies |
| 14 | A new file ended up in the wrong PR | `git stash` keeps tracked files only | `git stash -u`, or commit work in progress on its own branch; read `git status` before `git add -A` |
| 15 | Dozens of "pending" items were already done | Plan read from an old checked-out branch; a scripted edit deleted the next heading | Read plans and files you will change from the remote default branch; bound scripted searches to the section; read the diff |
| 16 | The disk filled during a build; one folder held 80 GB | Separate build caches per worktree and agent never cleaned; incremental caches grew | Own build folder per worktree, deleted after merge; check `du` and `df` when a build fails to write; disable incremental builds for checks |
| 17 | Docs, status and generated listings disagreed with the code | Updated later or not at all | Update status, plan and generated docs in the same change |
| 18 | Format or lint passes locally, fails in CI; the format command itself fails on a long argument list | Different toolchain version; one argument per file past the OS limit | Pin the CI toolchain locally; batch the format command; format last after every edit |
| 19 | Edit scripts misfired: a fix in one of two copies, a process search that finds itself, hung on a pager or interpreter, CRLF rewrite of every line, zsh word-splitting, dash versus bash, missing `timeout` on one OS, half-applied edits | Shell and platform differences | See [the shell hazards in pitfall-index-agent-tooling.md](pitfall-index-agent-tooling.md): scripts in files, no pager (`--no-pager`), check anchors before writing, write bytes, `git ls-files --eol -m`, test with the real `/bin/sh`, `git status` after any failure |

## Using the table

- Before delegating a chain to an agent, put rows 2, 3, 4, 11 into its brief as hard rules.
- When a chain fails halfway, do not retry blindly: read `git status`, `git stash list`, the branch name and the PR state first.
- The helper never fetches and never writes; say in the report when remote facts could be stale.
