# Domain: HTTP protocol and authentication

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (WEB-PROTOCOL-AND-AUTH.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md). Login and OAuth design is `authn-authz-guard`; the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

The target speaks HTTP at a parsing, caching, browser-authentication or identity boundary: web apps, APIs, reverse proxies, CDNs, gateways, custom HTTP servers, and services implementing sessions, JWT, OAuth or OIDC, SAML, password recovery, MFA, passkeys, API keys or mTLS. Access-control review asks whether a principal may perform an operation; this file asks whether the HTTP or identity layer can confuse which principal, request, assurance level or token the operation belongs to. Split a large target into request framing and cache policy, browser authentication, federated identity, strong authentication and recovery, service credentials and session lifecycle. A single server behind an unobserved managed proxy has little source-confirmable smuggling surface; a proxy or custom parser has much more.

## Core discipline (put in every agent prompt for this domain)

- Framing and cache findings need two interpretations of the same request, response or key: name both components and the exact normalized value on each side.
- For every credential find the signature or secret verification and every binding its role requires: issuer, audience, origin, relying party, client, session, principal, resource, assurance, expiry and one-time state.
- Host, Forwarded, X-Forwarded-*, Origin, Referer, redirect targets, callback state and request-derived URLs are trust decisions: trace each to the affected identity or response.
- A missing header, cookie attribute, MFA prompt or rate limit is not a finding alone; require an accepted invalid request, cross-principal impact, assurance downgrade or credential disclosure.
- `confirmed` only from complete source evidence plus bounded local request or token tests; `needs_validation` when proxy, IdP, browser, certificate, secret or deployed configuration is required but invisible.

## HTTP framing and cache classes

**Request framing and desynchronization**
Front end and back end disagree on request length or header normalization. Review multiple `Content-Length` values, `Transfer-Encoding`, HTTP/2 or HTTP/3 downgrade, header-name normalization, forbidden connection headers and CR or LF conversion. Confirm which bytes one component assigns to a request and which its peer assigns to the next.

**Web cache poisoning through unkeyed input**
A request value changes cached content or security-relevant headers but is absent from the cache key. Compare key construction with every response variant: forwarded host or scheme, selected cookies, query normalization, language or device headers, authorization state.

**Cache deception and private-response caching**
Cache routing treats a private dynamic path as a public static asset, or caches a response whose identity and authorization inputs are missing from policy. Compare edge cacheability with application route parsing, suffix and path-parameter normalization and response cache directives.

**Host and forwarded-header trust**
Untrusted host or proxy metadata decides absolute URLs, tenant routing, callbacks, reset links, cache keys or the client address used by authorization. Confirm who can supply the header and whether trusted ingress removes client-provided copies.

**Response-header injection**
Untrusted data reaches `Location`, `Set-Cookie`, CSP or another header with unsafe control characters or normalization. Verify framework rejection before reporting and require a security-relevant response change.

## Browser-session classes

**Ordinary CSRF**
A browser sends ambient credentials to a state-changing endpoint that accepts a cross-site request with no effective anti-CSRF token, same-site binding or strict Origin or Referer validation. Inventory every cookie-authenticated mutation: form, JSON-like, multipart, method-override and legacy routes. SameSite is effective only for the cookie and browser contexts actually used; login CSRF and cross-site subresource requests have different requirements.

**Session fixation and invalidation**
Session identifiers not rotated on login, account switch, MFA completion, impersonation or other privilege change, or still valid after logout, password change, revocation and account disable. Check server sessions, refresh tokens, signed cookies, websocket state, cache copies and fallback endpoints.

**Cookie scope and transport**
A sensitive cookie has an over-broad `Domain` or `Path`, can cross an insecure transport, or conflicts with a sibling cookie another component selects differently. Bare missing flags stay hardening unless a realistic less-trusted origin, network position or browser path can gain or replace the credential.

## Federated-identity classes

First establish role. Authorization-server controls (redirect allowlisting, code issuance) do not belong to a relying-party client; verification and binding defects belong to the component consuming the artifact.

**JWT verification and claim binding**
Check signature verification, server-pinned algorithm and key source, then `exp`, `nbf`, `aud` and `iss`. Treat `kid`, `jku` and `x5u` as untrusted key selectors; review duplicate and header normalization and decode-without-verify paths. A valid token for another service is invalid here even when signed by a trusted issuer.

**OAuth/OIDC request and callback binding**
Exact `redirect_uri` ownership where the target is the authorization server; session-bound `state`; PKCE and authorization-code binding where applicable; ID-token issuer, audience, signature and nonce; selected-IdP binding in multi-provider flows. Compare initial callback, retry, mobile or deep-link and account-link routes.

**SAML signed-object and assertion binding**
The element whose signature is validated must be the element used as identity. Review unsigned or fallback paths, safe XML parser configuration, canonicalization differences, and freshness and binding fields (validity windows, audience, recipient, request correlation, replay state).

## MFA, passkey and account-transition classes

**MFA enrollment and assurance downgrade**
Enrollment, replacement, disablement, recovery-code generation, trusted-device creation and fallback login must require the intended prior assurance. Check that a valid first factor cannot enroll or replace the second without policy-required fresh authentication, and that disabled or stale factors stop authorizing sessions.

**Step-up binding and bypass**
A successful challenge upgrades the wrong session, account, tenant, action or API request, or an alternate route omits the assurance check. Bind the challenge to principal, current session, assurance target, operation or resource when required, expiry and one-time completion. Compare UI, API, batch, recovery and resumed-flow paths.

**WebAuthn and passkey verification**
Registration: bind challenge, RP id, expected origin, credential, user and userHandle, algorithm and policy-required user verification to the initiating session. Authentication: verify challenge, RP and origin, credential membership, signature and intended presence or verification. Check discovery and linking flows for userHandle or credential-to-account confusion. Signature-counter handling matters only when the product treats regressions as a clone signal.

**Account linking and identity collision**
Adding an IdP, passkey, email, phone, device or external account to an existing account must require a current authenticated session, verified ownership of the new identity, policy-required step-up and callback state bound to the account that started linking. Review unlink or relink and invite-acceptance paths for verified-identifier or tenant collisions.

**Password reset and broader recovery**
Recovery tokens, support or admin recovery, backup codes, device migration and email or phone change often become the weakest authentication path. Verify token randomness, user and action binding, expiry, one-time state, rate and accounting controls, delivery URL trust, and invalidation of prior tokens and sessions. Responses that only reveal public account existence are not automatically findings.

## API-key and mTLS classes

**API-key scope and resource binding**
A key authenticates to broader tenants, resources, actions or environments than its server-side record grants, or request parameters override those bindings. Review key lookup, prefix and full-secret verification, publishable versus secret key confusion, scope checks, rotation, revocation caches and bulk endpoints.

**API-key exposure and unsafe transport**
Keys in client bundles, URLs, redirects, logs, error paths, build artifacts or responses accessible to a lower-trust principal. A public identifier called a key is not a secret: confirm the key type and the authority gained by disclosure.

**mTLS peer and application-identity confusion**
A process trusts client-certificate identity headers from any network peer, verifies a chain but maps attacker-influenceable subject text to an account incorrectly, or accepts a certificate for the wrong trust domain, extended usage, audience or validity policy. Where a trusted proxy terminates mTLS, verify only that proxy can connect, it removes incoming identity headers and the backend binds the sanitized identity to the request.

**Certificate lifecycle fallback**
Expired, revoked, missing or renewal-failed certificates cause silent fallback to bearer-only or anonymous operation, or long-lived pooled connections keep authorization after revocation. Missing deployment revocation data makes it `needs_validation`; an in-repo fail-open branch is source-confirmable.

## Universal moves

- Walk issue, store, transmit, consume, refresh, revoke for every credential and challenge; compare normal, error, retry, migration, legacy and account-switch paths.
- Enumerate every door to the same identity and every route to the same sensitive operation: the effective policy is the weakest parallel path, not the most polished UI.
- Diff parser, proxy, router, cache and application normalization side by side; for local validation feed identical bounded request fixtures into each component rather than sending traffic to a live deployment.
- For recovery and linking, draw the account before and after graph: each edge names the current principal, proof of the new identity, required assurance, callback or session binding and revocation effect.

## Validation rules (before reporting any finding here)

1. Source-visibility gate: proxy chains, edge cache keys, IdP policy, certificate trust, browser cookie behavior, secrets and deployed auth modes may be outside the repository. Record a precise `needs_validation` candidate instead of asserting missing infrastructure behavior.
2. Framing and cache: name both components and the divergent parse or key; confirm cross-request, cross-user or private-response impact with bounded local fixtures.
3. Token, MFA, passkey, account-link, recovery, API-key and mTLS findings: cite the verification line and the missing principal, session, resource, origin, audience, action or assurance binding; prove the server accepts the invalid transition or credential.
4. CSRF: name the ambient credential, the state-changing route, the accepted cross-site request shape, the browser cookie policy and the missing effective check. Read-only actions and routes requiring a non-ambient bearer token do not qualify.
5. Verify framework and library defaults; if version or configuration is unknown use `needs_validation`, and do not turn an unverified critical claim into a lower-severity confirmed finding.
6. `confirmed` only with a complete source trace and an observable unauthorized identity, state or disclosure; for `needs_validation` name the missing fact and the safe local or owner-observed check.
