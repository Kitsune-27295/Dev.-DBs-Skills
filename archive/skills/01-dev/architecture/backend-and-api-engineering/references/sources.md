# Sources

Synthesized clean-room (ideas only, pack wording) from external skill submissions inspected during pack expansion:
- `senior-backend` (`alirezarezvani`): workload/SLO gating questions, OpenAPI/route/validation flow, REST error envelope, index taxonomy. Unadopted: references to unbundled scripts (`api_scaffolder.py`, `database_migration_tool.py`, `api_load_tester.py`, `backend_decision_engine.py`) and external agent paths.
- `backend-development` (`claudekit`): technology comparison matrix, OWASP/OAuth 2.1/Argon2id hardening checklist. Unadopted: references to unbundled `references/backend-*.md` files.
- `api-scaffold` (`skills-hub-registry`): controller/service/repository modular vertical structure and middleware stack checklist.
- `senior-fullstack` (`alirezarezvani`): team-size/cadence decision tradeoffs and frontend-backend integration checks.
- `django-python` (`mindrally`): Django `select_related` / `prefetch_related` N+1 optimization rule.
- `replica-architect` (`replica-skill`): managed boring-tech stack defaults and thin vertical slice ordering.

## Rate limiting reference (`rate-limiting.md`)

Ideas only: a third-party `rate-limiting` skill of unknown origin and licence was read to choose topics; nothing was copied. Every header, status code and number is restated from public sources, read 2026-12-18:
- RFC 6585 section 4 and 7.2 (429 Too Many Requests): <https://www.rfc-editor.org/rfc/rfc6585>
- RFC 9110 section 10.2.3 (Retry-After, delay-seconds or HTTP-date): <https://www.rfc-editor.org/rfc/rfc9110.html#name-retry-after>
- IETF httpapi `draft-ietf-httpapi-ratelimit-headers-12` (RateLimit-Policy, RateLimit, problem types; an Internet-Draft, work in progress): <https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/>
- Stripe engineering, "Scaling your API with rate limiters" (token bucket, concurrency limiter, load shedders, fail open, dark launch): <https://stripe.com/blog/rate-limiters>

Unread or unverified: the algorithm trade-offs for fixed window, sliding window and leaky bucket are textbook knowledge not checked against a fetched source; the draft's older `RateLimit-Limit/Remaining/Reset` form was not read, only mentioned as legacy naming; RFC 9110 was read through a summarizing fetch, not line by line.

## consumer-first-contract-change.md (2026-12-22)

Ideas from the ECC v2.2.3 `contract-first` skill (affaan-m/ECC, MIT, mirror `upstream/ecc`), restated in the pack's own words; no text or code copied. Read in full: the upstream `SKILL.md` (287 lines). Not read: any ECC `api-design` or `ai-regression-testing` skill it points to. The `$ref` allowlist and least-privilege generator advice is the upstream skill's claim, kept because it matches this pack's untrusted-content rule; not tested here.
