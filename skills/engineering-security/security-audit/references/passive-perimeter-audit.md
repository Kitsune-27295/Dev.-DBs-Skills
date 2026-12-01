# Passive Perimeter Audit

Sources: own synthesis from the ECC fichas (`web-perimeter-owasp-2025-audit`); no external page read. Header and cache behaviors are general web practice, not re-fetched · Last verified 2026-12-01

Read when asked what a site exposes from outside, or as a pre-launch addition. It sends only ordinary requests a browser would send (GET or HEAD, no payloads, no login, no brute force) and only against a target the owner named.

## Checks

| Area | What to look at |
|---|---|
| Security headers | transport security, content security policy, frame, content-type and referrer controls; cookies with secure, http-only and same-site flags |
| Caching at the edge | whether a response that varies by a request header not in the cache key can be served to other users (an unkeyed header), and whether authenticated pages are marked non-cacheable |
| Exposed files | a readable `.git` directory, backup or environment files, source maps, debug or status pages, an open directory listing, a manifest that reveals internal routes |
| Disclosure | server and framework version banners, stack traces or verbose errors, internal hostnames in responses |
| Transport | redirect from plain HTTP, certificate validity, mixed content |

Each hit becomes a finding with the exact request, the response evidence and a severity; nothing is "likely".

## What this does not prove

A clean perimeter says nothing about authorisation (IDOR, tenant isolation), session handling, injection or business logic. Those are the five classes in `SKILL.md`. The report must say so in one line, so a pass is not read as "the app is safe".
