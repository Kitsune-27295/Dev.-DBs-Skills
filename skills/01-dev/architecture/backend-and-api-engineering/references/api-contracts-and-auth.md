# API Contracts, Layering, and Security Defaults

## Contents
- Layered module layout
- Structured error taxonomy
- Auth and input hardening

## Layered module layout

Keep every resource vertical in its own module (`modules/<resource>/`):
- `routes` / `controller`: parse HTTP params, verify auth/tenant context, invoke schema parser, return HTTP status + serialized DTO. No raw SQL or business loops.
- `service`: orchestrates domain invariants, idempotency, transactions, and events.
- `repository`: parameterized SQL or typed ORM queries scoped by `tenant_id` / `owner_id`.
- `schema`: strict Zod / Pydantic / JSON-Schema validators for input and response serialization (never return internal password hashes or ORM entities).

## Structured error taxonomy

Map every thrown domain error deterministically in one central error handler:
- `400 Bad Request` / `422`: schema validation failures with field-level details.
- `401 Unauthorized`: missing, expired, or invalid credentials.
- `403 Forbidden`: valid identity lacking tenant/resource permission.
- `404 Not Found`: missing resource (use `404` instead of leaking cross-tenant existence where policy requires).
- `409 Conflict`: unique constraint or state-machine conflict (prefer idempotent retries cleanly).
- `429 Too Many Requests`: rate-limit tripped (`Retry-After` header set).

Never expose raw stack traces, SQL strings, or internal table names in production responses.

## Auth and input hardening

- Password hashing: Argon2id (`memory`, `iterations`, `parallelism` per OWASP current baseline); migrate legacy hashes transparently on login.
- Tokens: short-lived JWT (`RS256`/`EdDSA`, explicit `alg` allowlist — never accept `none`) or HTTP-only `Secure`, `SameSite=Lax` cookies for browser apps; store secrets exclusively in env/secret manager.
- OAuth 2.1: require PKCE (`S256`) and exact redirect URI matching on every client flow.
- Queries & serialization: bound every list endpoint (`limit` max e.g. 100), prefer cursor pagination on append-heavy feeds, and sanitize HTML/file uploads before storage (`interrogate`).
