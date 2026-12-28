# Findings from review bots

Read before dismissing a comment from an automated reviewer. Each finding is fix, dismiss or ask.

- **Fix:** a plausible correctness, security, privacy, data loss, auth, billing, migration, idempotency, race or shipped
  behavior issue. A small fix that clearly reduces risk without changing intent is not auto-skipped.
- **Dismiss:** matches a documented low-risk pattern and current code proves it needs no change.
- **Ask the user:** novel, high-severity, privacy-related or ambiguous. When in doubt ask: skipping a real data or
  security bug costs far more than skipping noise. Security and data-related findings fall under Ask as well.

Never auto-skip security, privacy, billing, retention, training-data, permission, high-severity, migration,
idempotency, concurrency or cross-system findings, even if a similar one was dismissed before.

## Patterns that may be skipped

| Pattern | Skip when | Never skip when |
|---|---|---|
| Intentional UI change | the change is made explicit (description, screenshot, owner) | it touches accessibility, focus, keyboard, contrast or an unintended component API |
| "Unused symbol" | a later request in the stack is verified to use it | it is public API, or the use cannot be verified |
| Temporary duplication | intentional while an old path is being replaced | it touches security, billing, data access, API behavior or a long-lived abstraction |
| Warning covered by an invariant | a visible, enforced invariant covers it | it is merely assumed, timing-dependent or crosses async boundaries |
| Deferred follow-up | the owner says so and the change does not worsen it | it is high-risk or a new regression |
| Self-withdrawn or false positive | you verified the rule locally | the only evidence is a human saying "false positive" on a high-risk issue |
| Stale security finding | the gate exists on the tip, with tests | it is a no-op for that principal, runs after the side effect, or is untested |
| "Broaden this error condition" | the narrow condition encodes a real distinction | it misses the same failure category, loses data or leaves partial state |

## Fix by default

- Manual JS or CSS reimplementations of native browser behavior (scroll, sticky, hit-testing, observers).
- A test that pins prose and is said to have drifted: run it on the tip first. It drifts because earlier fix rounds
  edit the prose, so "already dismissed once" does not apply.

## Learning

Record a learned pattern as: name, confidence, skip when, do not skip when, example signal, source. Confidence ladder:
candidate (1 to 2 examples), recurring (several real dismissals), strong (narrow, repeatedly verified, low-risk).
Append candidates during follow-up and promote them after several confirmations.
