# Many requests at once

Read when several pull requests are being built and landed as one program, or when requests depend on each other.

- One owner carries each request from build to merge, and whoever coordinates owns only the verdicts. The owner
  merges only what was verified, and only with the user's merge authorization.
- Resolve the forge once per program (`gh` by default), record any fallback, and never require a stacking tool.
- Independent requests run off trunk, not stacked, so each lands on its own.
- When push is authorized, open the request early so CI and bots run alongside the work.
- Order to code-ready: slop and comment cleanup, then rebase onto current trunk (authorized), then report that head,
  then self-proof. Full verification then runs on finished code, on the base the patch lands on.
- Fix rounds keep that base unless trunk conflicts, breaks CI or lands a known change to the same files: each rebase
  restarts CI.
- Run the repository's checks for the touched paths on the committed head before the code-ready push.
- Force-push only your own branch, only when authorized, with `--force-with-lease=<branch>:<sha>` pinned to the SHA you
  last pushed or took over. On a push you did not make, stop and report.

## Stacks

- Stack a request only when it builds on another: base it on the parent branch and rebase it onto the parent. Only the
  stack root rebases onto trunk. A new head below restacks the ones above. These are authorized rewrites.

## Handing over without merging

- When the user asked for no merge, stop when each request is verified and green at its head and hand them over with
  their verdicts. After the handover nobody pushes without the user's go.
