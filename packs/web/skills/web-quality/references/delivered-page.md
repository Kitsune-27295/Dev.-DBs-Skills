# What the browser receives

Verify on the deployed response, not the config file: `curl -sSI https://example.com/` (check redirects and error pages too).

## Headers

| Header | Note |
|---|---|
| `Strict-Transport-Security` | roll out with a short `max-age`; `includeSubDomains` and `preload` are slow to undo, so confirm every subdomain and ask first |
| `Content-Security-Policy` | see below |
| `X-Content-Type-Options: nosniff` | |
| `Referrer-Policy: strict-origin-when-cross-origin` | |
| `Permissions-Policy` | HTTP header only; a `meta http-equiv` does nothing |
| `X-XSS-Protection` | do not add |

## CSP

```text
Content-Security-Policy: default-src 'self'; script-src 'nonce-{random}' 'strict-dynamic';
  object-src 'none'; base-uri 'none'; frame-ancestors 'self'; form-action 'self'
```

- The nonce is fresh and unpredictable per response; a fixed nonce, or caching the HTML that holds it, defeats it. Static sites use hashes.
- Start with `Content-Security-Policy-Report-Only`, read the reports, then enforce.
- `frame-ancestors` is ignored in a `meta` policy.
- Trusted Types (`require-trusted-types-for 'script'`) blocks raw strings at DOM sinks; try report-only first and check browser support.

## Code

- Untrusted text goes through `textContent`; needed HTML goes through a maintained sanitiser. React does not sanitise `dangerouslySetInnerHTML`.
- Third-party CDN files: pinned version, `integrity` and `crossorigin`, or self-host. SRI cannot cover a script that the vendor changes in place.
- Dependencies: run the package manager's audit; read `npm audit fix` changes and never use `--force` blindly.
- Cookies: `Secure; HttpOnly; SameSite=Lax` or `Strict` for session cookies, set by the server.
- Source maps: do not serve them publicly unless intended; uploaded maps may embed full source.
- Deep-merging untrusted objects can pollute prototypes: reject `__proto__`, `constructor`, `prototype`. `structuredClone` throws on functions.

## Basics Lighthouse flags

`<!DOCTYPE html>`, `<meta charset="utf-8">` early in `head`, `<meta name="viewport" content="width=device-width, initial-scale=1">` (do not disable zoom), feature detection instead of user-agent sniffing, no `document.write` or synchronous XHR, passive wheel and touch listeners where `preventDefault` is not needed, permission prompts only after a user action, no console errors on a clean load.

A clean result here is not a security audit: authorisation, injection and business logic are untested.
