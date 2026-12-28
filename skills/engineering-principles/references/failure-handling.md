# Failure handling

Read when code calls something that can fail (network, disk, database, another process), adds a retry, or defines the errors a caller sees.

## Retries

- Retry only errors that can succeed on a second try: timeouts, dropped connections, throttling (429), temporary unavailability (503). A validation, permission or not-found error fails at once. Prevents: hammering a dependency with a request that cannot work. A predicate of "any client error is final" must still let 429 through.
- Retry only reads, idempotent operations, or writes protected by an idempotency key: after a timeout the write may already have happened.
- Capped exponential backoff with random jitter (for a call a user waits on, a few short retries), a maximum attempt
  count and a total time limit. Prevents: many clients retrying in lockstep, and waits that never end. When the server sends `Retry-After`, do not retry sooner.
- A wait never sleeps past the deadline, and a timeout reports what it was still waiting for.
- Retry at one layer. Three attempts inside three attempts is nine calls.
- Check that your client raises on the failures you mean to retry; some return an error status as a normal result (see its docs).

## One error contract

- One typed shape for expected failures (stable code, safe message, optional field details), mapped to responses in one place. Clients branch on the code, never on message text. Every code a client can receive is documented.
- User-facing text carries no stack, query or internal name; the full context goes to the server log with a request id.
- Wrap with context and keep the original cause.
- A parse error at a boundary names the path of the field that failed.
- A reference to a name that was never declared is an error, not something to drop.

## No silent catch

- Every catch handles, rethrows or logs. Prevents: a failure that surfaces later as wrong data.
- Turning an error into a default value, an empty list or `null` is swallowing it, unless that value is a documented outcome.
- Fire-and-forget async work needs its own failure path.

## Guards and external effects

- **A limit or permission check fails closed.** If it throws, is unreachable, returns an unexpected shape or compares against `NaN` or infinity (every comparison with `NaN` is false, so `amount > limit` lets it through), the answer is deny, unless a recorded decision says that guard fails open (some rate limiters do).
- **Spending needs its own opt-in.** In code that tests, scripts or agents can run, a call that costs money or reaches real people requires an explicit live switch besides the credential, checked where the request leaves. Prevents: a test or an agent spending because a key happened to be set.
- **A non-idempotent effect is claimed before it is dispatched.** When the outcome is unknown (timeout, crash), hold the claim and reconcile with the other side; no lease expiry or automatic retry, and if it cannot be reconciled, hand it to a person. An approval names the exact payload (hash or version), so an edit voids it. Prevents: the same payment, message or deploy twice.

## Time, partial results and processes

- **A timeout ends the wait, not necessarily the work.** Unless it is confirmed to cancel (a killed process, a database statement timeout), the running task keeps its lock, slot or connection until it settles. Mark the attempt abandoned (a token checked after every wait) and discard and close its late result.
- **A fallback fires only for "the primary is unavailable".** Widened to any error, it reruns a real failure and hides it.
- **Never cache a truncated, timed-out or aborted result**, and a computation started before an invalidating write must not repopulate the cache (compare a generation number).
- **Before killing a PID read from a file**, prove it is still your process (a per-start id in its arguments or environment). PIDs are reused, so when in doubt do not kill.

## Money and data that can be lost quietly

- **A spend cap reserves before the call:** under a lock, billed plus held plus worst case stays within the limit; settle afterwards. An unknown cost keeps the hold and never counts as zero.
- **A multi-file update writes its version marker last**, so an interrupted run never reports the new version over old files.
- **Regenerating a derived artifact refuses empty input** or a result far smaller than the previous one unless forced, so a wrong path cannot silently wipe it.
- **A tool that edits a user's config** owns only the entries it can recognise by what they launch, and keeps arguments it did not set.
- **Cutting text** at a length limit cuts on a character (grapheme) boundary; half a UTF-16 pair or percent escape is rejected by strict parsers.
