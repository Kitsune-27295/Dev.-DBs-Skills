# Authentication and authorization

Security-sensitive: check current OWASP and provider docs before fixing parameters.

## Passwords
- Argon2id. OWASP's minimum (read 2026-12-28): 19 MiB memory, 2 iterations, parallelism 1; benchmark upward. Check the current cheat sheet.
- Rehash on the next successful login when parameters or algorithm change.
- Login, reset and signup answer the same for known and unknown accounts.

## Tokens and sessions
- Pass an algorithm allowlist, issuer and audience to the verifier; reject `none`; do not let the token header choose the key type.
- Prefer short-lived access tokens with rotating refresh tokens, or opaque server sessions when instant revocation matters.
- Browser cookies: `HttpOnly`, `Secure`, `SameSite`; add CSRF protection for state-changing requests where `SameSite` does not cover the flow.
- A decoded payload is not a verified one; a TypeScript cast on it checks nothing.

## OAuth
- Authorization code with PKCE `S256`, exact redirect URI match, `state` checked. OAuth 2.1 is still an IETF draft: pin what your provider implements.

## Authorization
- Deny by default; every route is explicitly public or guarded.
- Role or scope check first, then object ownership in the query itself (`WHERE id = :id AND tenant_id = :t`). Fetch-then-compare works but is easy to forget on the next route and on bulk endpoints.
- Re-check on exports, search, batch and nested routes, where the parent ID is checked and the child is not.
- Secrets come from a secret store or environment; never in code, logs or client bundles.
