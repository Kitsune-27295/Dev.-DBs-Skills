# Landing

Read when merging a pull request, always for a stack of dependent ones, and when publishing a release artifact. Merging needs the user's authorization.

## Before any merge

- No check is failed or pending, and required approvals exist.
- A passing verdict from a non-author exists ([verdicts.md](verdicts.md)); green CI alone never authorizes a merge.
- The verification covers the current head. A rebase changes the commits without failing any check; run the checks again on the new head whenever the patch or its base changed. An equal `git patch-id` only says the review verdict carries over, not that the merged code still works.
- For behavior a user can see, prefer a verdict from someone who did not write the code and ran it the way a user would, base against head. Green CI alone does not run the product. A reviewer subagent for this starts in a fresh context.

## Stacks

1. Walk up from the lowest unmerged request and stop at the first without a passing verdict. Land only that contiguous run. A verified request above a gap waits, unless it does not need the code below, in which case it moves onto the base branch and is verified again.
2. Merge from the bottom, one at a time. A request whose base is still its parent's branch merges into that branch, not trunk, and some forges also merge everything below the one you name.
3. After each merge, point the next request at the base branch and move its patch onto the merge result. This rewrites a pushed branch, so it needs authorization and uses `--force-with-lease`.
4. Change no other branch or base while the run is landing. If a merge stalls, find out why before touching anything.
   Watch a queued run with the watcher ([pr-watcher.md](pr-watcher.md)) until it completes at the ceiling (the top of
   the verified run), with the same frozen list on every restart. A base that moves to trunk when its parent merges is
   expected, not damage to repair.
5. Stop at the top of the verified run. Extending it needs new verdicts.

## Confirm

Read each request back: state merged, base is the intended branch. A queued or auto-merge request is not merged yet. Arm auto-merge only when the verdict covers the current head, because it lands whatever head turns ready.

Report what landed and how you confirmed it, who gave each verdict, and what the next one needs.
For a program of several requests, add each request's state and verdict, the gates still waiting on the user, parked
follow-ups and links.

## Publishing a release artifact

When a merge ends in a package, image or binary and the user authorized publishing it:

- Publish the exact file that was tested, not a rebuild (when the pipeline must build inside the publish job, test what it builds), and read its digest or version back from the registry.
- A published version is never moved or reused (moving aliases such as `latest` or a major tag are meant to move); fix with a new one. Only a definite not-found from the registry shows a version is unused: a timeout or an authentication error does not.
- Where checks are expected, none reported or unreadable is not the same as none failed: confirm they ran on the head.
