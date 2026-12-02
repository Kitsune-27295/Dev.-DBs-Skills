# Domain: client-side and browser targets

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (CLIENT-SIDE.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md). For the cheap XSS review of a SaaS front end see [xss-and-output-encoding-checks.md](xss-and-output-encoding-checks.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

Meaningful trust decisions or untrusted rendering happen in a browser: single-page apps, browser extensions, embedded webviews, service workers, offline apps, and code that renders attacker-influenceable content into the DOM, receives cross-window messages or uses browser storage. These paths include sources the server never sees (URL fragments, `window.name`, `postMessage`, cached content). This file covers browser sources and sinks, origin boundaries, browser persistence and cross-site state oracles. Use [domain-desktop-mobile-and-local-ipc.md](domain-desktop-mobile-and-local-ipc.md) for the native side of a webview bridge and [domain-web-protocol-and-auth.md](domain-web-protocol-and-auth.md) for server-side CSRF, sessions and auth callbacks.

## Core discipline (put in every agent prompt for this domain)

- A client-side candidate needs a controllable source and an executing or disclosing sink; name both and show attacker-influenced data reaching the sink.
- Impact must reach a victim's session, another origin or shared persistence. Self-injection and disclosure of the attacker's own data are not findings.
- Framework escaping, same-origin policy, CSP, COOP and CORP, service-worker scope and modern `noopener` defaults are real controls; verify them before assigning impact.
- Browser storage and caches are shared by origin and can outlive login state: identify who writes, who reads and which account, tenant or worker lifecycle clears each record.
- `confirmed` only for complete source evidence plus bounded local browser tests; `needs_validation` when renderer, extension permission, deployed header or browser-policy behavior is required but unavailable.

## DOM and object-state classes

**DOM-based XSS**
Trace `location` fields, `document.referrer`, `window.name`, message data, storage and browser-controlled document state into `innerHTML`, `outerHTML`, `document.write`, string-evaluating APIs, executable URLs, jQuery HTML APIs or framework escape hatches. Interpolation the framework escapes is not a finding.

**DOM clobbering**
Injected `id` or `name` attributes shadow a global, form property, configuration object or init flag that code later trusts. Require both a markup path that preserves the attribute and a security-relevant use of the clobbered value.

**Prototype pollution and gadget chain**
An attacker-controlled key reaches a recursive write (deep merge, path assignment) and changes prototype state, and a reachable gadget consumes the polluted property to alter authorization, execution, navigation or rendering. `JSON.parse`, a shallow copy, or pollution with no gadget is not enough.

## Cross-origin messaging and network classes

**`postMessage` origin and source trust**
A handler performs a sensitive action on `event.data` without an exact origin allowlist and, where frames share an origin, the expected `event.source`. On the send side, sensitive data posted to `*` reaches an unintended embedder. Substring, prefix, suffix or unanchored-regex origin matching is not an origin check.

**Cross-site WebSocket request use**
An upgrade accepts ambient cookies from an untrusted origin with no `Origin` check or channel token, so the victim's session can read or mutate data. Confirm both the upgrade behavior and a security-relevant message handler.

**Credentialed CORS trust**
The server reflects or weakly matches `Origin` while allowing credentials and returns sensitive responses. A bare wildcard with credentials is rejected by browsers; report only the actual reflected or allowed origin path with cross-origin data or mutation.

## Service-worker and storage classes

**Service-worker registration and scope takeover**
Attacker-influenceable content becomes the registered script, controls a path that receives an over-broad `Service-Worker-Allowed` scope, or alters update imports with no integrity control. Verify the final script URL, MIME type, origin, scope and who controls every imported script. A normal same-origin worker with intended scope is not a defect.

**Service-worker cache and identity confusion**
The worker caches personalized responses without account, tenant, authorization state or request mode in its policy and serves them after an account switch or logout. Review fetch routing, cache names and keys, navigation fallbacks, cleanup, and whether error or offline paths return another user's earlier response.

**Browser-storage disclosure and stale authorization**
Tokens, private responses, drafts or authorization decisions remain in `localStorage`, `sessionStorage`, IndexedDB, Cache Storage, extension storage or client state and become readable by another account or a less-trusted same-origin component. Storing a token is not a finding by itself; require a realistic reader with less authority, or continued use after revocation or logout.

**Cross-context storage and broadcast confusion**
`storage` events, `BroadcastChannel`, shared workers or origin-wide caches carry identity or commands between tabs without binding them to the current session. Check account switching, private and public windows, tenant changes, and stale tabs that can overwrite newer auth state.

## Cross-site information leak classes

**XS-Leaks and cross-origin state oracles**
An attacker page distinguishes protected cross-origin state through load and error events, frame or window state, redirects, timing, cache state or response size while the browser attaches victim credentials. Require one concrete secret-bearing predicate (a private object, role or account exists). Generic timing variance or public-resource availability is not a finding.

**Window and opener state disclosure**
A cross-origin window's permitted metadata or navigation result reveals protected state, or a retained opener or named-window relationship lets an attacker page influence a privileged navigation. Check COOP, frame protections, `noopener`, exact origin and whether the observable state is confidential.

## UI-redress and navigation classes

**Clickjacking**
A framed, state-changing action lacks effective `frame-ancestors`, `X-Frame-Options` or equivalent isolation. Require the sensitive action and confirm it can complete framed; missing headers on read-only content are hardening.

**Client-side navigation confusion**
A client source controls redirect or navigation with no scheme and destination policy, including executable `javascript:` or `data:` destinations. Reverse tabnabbing applies only where code keeps `window.opener`, calls `window.open` without isolation, or supports a browser without implicit `noopener`.

## Universal moves

- Start from DOM, navigation, worker, message and storage sinks, then trace back to browser-only and server-controlled sources; record the browser policy that should stop the path.
- Test account switch, logout, worker update, offline fallback and stale-tab state with a local test origin and dummy accounts; never production users, origins or shared services.
- For XS-Leaks list only predicates proved by source and local browser behavior, then name the response header or rendering choice that would remove the oracle.

## Validation rules (before reporting any finding here)

1. Cite source, sink, browser policy, affected origin or session, and the observable mutation or disclosure.
2. Prototype pollution: prove the recursive write and a security-relevant gadget. DOM clobbering: prove the markup survives and the shadowed value is used.
3. Service workers and storage: prove lifecycle reachability, meaning an attacker-controlled write or cache entry reaches a different account, tenant or later authorization state.
4. Messaging, CORS, WebSocket and XS-Leaks: show the exact origin or source validation and the protected state or action exposed; confirm CSP, COOP or CORP, cookies and SameSite do not already block it.
5. `confirmed` only with a complete client path and bounded local evidence; `needs_validation` with the precise deployed header, extension permission, browser version or renderer behavior an owner must verify.
