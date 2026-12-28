# Security and limit checks for a reviewer

Read when the diff touches an externally callable entry point, automation that writes to a repository or forge, a record addressed by an id, a CI workflow, or a numeric, size, time or rate limit. Each item is a place to probe, not a finding by itself.

## Entry points

List every way into the changed code from outside: routes, server actions, RPC and GraphQL resolvers, webhooks, queue consumers, scheduled jobs that accept parameters.

- **Every by-id access carries the owner or tenant check**, for reads, updates, deletes, exports and file downloads, including ids nested in a body or a filter. The tenant comes from the verified identity, never from the request. Prevents: one user reaching another user's record by changing an id. A role check alone does not answer "is this record theirs?".
- **Authentication, authorization and input validation run inside each entry point**, or in a layer you have confirmed covers it. A check in the screen, or in middleware whose path matcher misses the route, protects nothing. Prevents: calling the handler directly to skip the check.
- **The second door.** When one path gained a check, look for bulk, export, admin, legacy and background paths to the same data. Prevents: a fix that holds on one path only.
- **Rate limit keys** must not be values the caller can rotate (a forwarded-address header not set by your own proxy, an e-mail in the body). Prevents: a limit that resets on demand.

- **Webhooks and queue consumers:** a webhook's signature (for a queue, who may publish to it) is verified before the payload is trusted; the same event delivered twice has one effect; an older event arriving late does not overwrite newer state.
- **Self-triggering automation:** a job that pushes, opens pull requests or comments must not be started again by its own events.

Probe: call with a second user's id, with no credential, and with a body of the wrong shape. Expect refusal and no state change.

## CI workflows (GitHub Actions; for another CI system, check its docs)

- **Untrusted expressions in shell or script steps.** `${{ ... }}` is substituted as raw text before the shell or JavaScript parses it, so a PR title, body, branch name, issue or comment text, or commit message inside `run:` or an inline script can execute. The value belongs in `env:` and is used as a quoted variable. Prevents: command injection.
- **Writes to `$GITHUB_ENV` or `$GITHUB_OUTPUT`** with outside text need a random delimiter and validation. Prevents: injected outputs or environment variables such as `PATH` (GitHub itself blocks `NODE_OPTIONS` through `GITHUB_ENV`).
- **Fork code under privileged triggers.** `pull_request_target`, `workflow_run` and `issue_comment` run in the base repository's context, with its secrets and possibly a write token. Checking out the PR head there and then installing, building or testing it hands those to the author of the fork. Artifacts from the untrusted run are data to validate, never to execute. Recent `actions/checkout` versions refuse the fork head in some of these triggers; still look for `allow-unsafe-pr-checkout`, manual `git` or `gh` fetches and `issue_comment`.
- **Token and secrets.** `permissions:` declared and minimal, write scopes only on the job that needs them; `persist-credentials: false` on checkout when later steps run third-party code; third-party actions pinned to a full commit SHA. Prevents: one compromised step or tag writing to the repository.

## Limits and load

- State the load you assumed (one user running a script, or many users and processes), taken from the repository when it says. A scale finding without an assumed load cannot be weighed.
- At each limit, try the value just below, at and just above it, plus empty and zero. Compare each result with the rule the code itself follows, not only with the ticket's examples.
- At the assumed load, look for check-then-write races, per-process state that must be shared, lists or memory that only grow, and one query per item.
- A shortcut marked in a comment with its limit is a decision; it becomes a finding when the assumed load already crosses that limit.

## The bar for a finding

Write "this input or situation leads to this wrong result", after confirming that the caller exists and the value can occur. Without a concrete failing case there is no finding: record it as something not checked, or drop it.
