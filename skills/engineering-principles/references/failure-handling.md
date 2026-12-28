# Failure handling

Read when code calls something that can fail (network, disk, database, another process), adds a retry, or defines the errors a caller sees.

## Retries

- Retry only errors that can succeed on a second try: timeouts, dropped connections, throttling (429), temporary unavailability (503). A validation, permission or not-found error fails at once. Prevents: hammering a dependency with a request that cannot work. A predicate of "any client error is final" must still let 429 through.
- Retry only reads, idempotent operations, or writes protected by an idempotency key: after a timeout the write may already have happened.
- Capped exponential backoff with random jitter (for a call a user waits on, a few short retries), a maximum attempt
  count and a total time limit. Prevents: many clients retrying in lockstep, and waits that never end. When the server sends `Retry-After`, do not retry sooner.
- Retry at one layer. Three attempts inside three attempts is nine calls.
- Check that your client raises on the failures you mean to retry; some return an error status as a normal result (see its docs).

## One error contract

- One typed shape for expected failures (stable code, safe message, optional field details), mapped to responses in one place. Clients branch on the code, never on message text. Every code a client can receive is documented.
- User-facing text carries no stack, query or internal name; the full context goes to the server log with a request id.
- Wrap with context and keep the original cause.

## No silent catch

- Every catch handles, rethrows or logs. Prevents: a failure that surfaces later as wrong data.
- Turning an error into a default value, an empty list or `null` is swallowing it, unless that value is a documented outcome.
- Fire-and-forget async work needs its own failure path.
