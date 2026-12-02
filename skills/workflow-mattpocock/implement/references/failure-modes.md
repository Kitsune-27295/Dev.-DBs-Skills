# implement and implement-spec: failure modes and workarounds

Read when a run ended oddly (ticket still open, wrong ticket, huge token bill, git state corrupted), when several runs share one checkout, or before using `implement-spec` on a real tracker. Source: upstream docs pages for `implement` and `implement-spec` ("Common questions"), user reports of the upstream skills. This pack differs on one point: it asks before committing (see SKILL.md), so upstream's "ends at the commit" reads here as "ends at the user-confirmed commit".

## implement

| Symptom | Cause | Workaround |
|---|---|---|
| Ticket still open, acceptance boxes unchecked | The skill has no completion step: it never closes the ticket or ticks `- [ ]` boxes, on any tracker | Close the ticket and reconcile the criteria yourself. On a dependency chain this matters: the frontier is "all blockers closed", so unclosed tickets never look unblocked |
| `implement #2` works on something unrelated | `#2` resolved against another numbered list in context (a todo file, a checklist) | Pass the issue URL or `owner/repo#2`; check the title it states before work starts (this pack's SKILL already fetches the reference and asks when ambiguous) |
| One ticket used 100k to 150k tokens | Exploration, a red-green loop per seam, a full suite and a review: over 100k for a non-trivial ticket is normal | Split the ticket (right-size it in `to-tickets`); do not raise effort |
| Review says it cannot see the changes | `code-review` diffs `<ref>...HEAD`, which excludes uncommitted work | Interim commit first (see `code-review/references/failure-modes.md`), or review from a fresh session after committing |
| Commits on the wrong branch, a stash vanished, an amend hit another session's commit | Several `/implement` sessions in one checkout share one index, HEAD and `refs/stash` (worktrees do not isolate `refs/stash`) | One session per checkout, or `implement-spec` (own worktree per ticket); never stash in parallel sessions |
| Code lands that you cannot yet verify | Upstream commits straight to the current branch and has no PR mode | This pack asks first: it shows the diff summary and check results; say "commit to a branch and open a PR" in the invocation when wanted |
| The run degrades to "just write the code" | Seams are agreed by `tdd` or upstream in the spec, never inside `implement` | Name the seams in the spec or ticket before running |

## implement-spec (parallel run on a task graph)

| Symptom | Cause | Workaround |
|---|---|---|
| Two implementers edit one file or invent different names for one thing (`blockedSince` vs `blockedOn`) | Worktrees postpone collisions to merge time; blocking edges written from ticket text only guess which files a ticket touches; each implementer sees only its ticket and the shared notes | When two frontier tickets touch a shared file (message catalogue, config registry, a type), add a blocking edge between them or fix the exact names in the exploration notes |
| Blocked tickets never start after their blocker merged | The tracker's blocked-by count drops only when a blocker **closes**, and tickets typically close when the PR merges, at the end of the run | The tracker gives the starting graph only. Have the orchestrator track which tickets are merged into the integration branch and compute the frontier from that |
| A key test skipped in a worktree and the ticket reported green | A worktree holds only tracked files: tests reading gitignored fixtures, local databases or credentials skip silently | For a ticket whose verification needs untracked material, run that verification in the main checkout |
| Review and fix loop runs for hours, fixes tickets not built yet | `code-review` ran mid-run, so every unbuilt ticket reads as a spec failure, gets built, and triggers another review | Run `code-review` exactly once, after every ticket has landed. For the second look do focused checks of the fixed findings, then stop. The output is a draft the review completes, not something to ship |
| The run is only a slower `implement` | The harness runs subagents one at a time | Use `implement` per ticket instead |
| Orchestration decisions feel arbitrary or costly | An agent makes them inside one session | For truly unattended work a deterministic loop (shell script, CI job) is cheaper and more reliable |
| It needs a PR host and you are offline | An older flow opened a PR at the end | The current flow stops on the integration branch; a PR only if the tracker closes work through PRs or you ask |

## It is working if

- The session restates the ticket before building; a `tdd` skill call is visible in the trace; the diff is one ticket's vertical slice.
- For `implement-spec`: several implementers run at once when the graph allows, merges into the integration branch are fast-forwards, and the run ends on one branch with every ticket resolved.
