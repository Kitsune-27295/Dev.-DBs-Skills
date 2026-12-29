# Cookies, sessions and leaks

Cookie headers and heap snapshots hold live secrets: keep files local, delete them when done, report names and attributes, not values.

## 401, 403, redirect loops

1. List requests with preserved history and open the failing one: was `Cookie` sent, with the expected name?
2. If not, open the response that set it (`Set-Cookie`). Check `Domain`, `Path`, `Secure` on plain HTTP, `SameSite` on a cross-site request, expiry, and `SameSite=None` without `Secure` (rejected).
3. For cross-site requests also check `credentials` mode and CORS `Access-Control-Allow-Credentials` with an exact origin.
4. Console messages of type `issue` name the browser's rejection reason.

`HttpOnly` cookies are invisible to page JavaScript and cannot be deleted by it: read them in request headers, and get a clean state with a new isolated context, not by clearing the user's profile.

Third-party cookies: Chrome keeps user choice rather than removing them by default (announced 2025), while other browsers restrict them. Test the target browsers.

## Consent check

In a fresh isolated context, before touching the banner, record cookies, storage and third-party requests. Reject, record again; accept in another context and compare; then withdraw and confirm tracking stops. This shows technical behaviour, not legal compliance: that is a legal question under the law that applies.

## Memory leaks

1. Snapshot at baseline, repeat the suspect action about 10 times, return to the start state, snapshot again. One-off growth from caches is not a leak.
2. Compare snapshots with the tools (`compare_heapsnapshots`, needs `--memoryDebugging`; then retaining paths or dominators for the growing class). Do not read the raw file into context.
3. Follow the retaining path to application code.

| Cause | Fix |
|---|---|
| listener or subscription on a long-lived target | remove it, or pass an `AbortSignal` |
| timers and intervals | clear on unmount |
| unbounded map, array or memo cache | size limit or expiry; `WeakMap` when keyed by object lifetime |
| closure capturing large data | narrow what it captures |
| detached DOM nodes | may be a deliberate cache: confirm before removing references |

In Node, take snapshots through the inspector; also check growth outside the JS heap (buffers, native modules). Close loaded snapshots afterwards. Prove the fix by repeating step 1.
