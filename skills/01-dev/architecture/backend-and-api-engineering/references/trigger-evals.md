# Trigger evals for `backend-and-api-engineering`

## Should trigger
1. "Scaffold a Fastify TypeScript REST API for multi-tenant billing with JWT RBAC and PostgreSQL."
2. "Should we extract our orders module into a Go microservice or stay on our FastAPI monolith? Expected p99 QPS is 80."
3. "Our Django orders endpoint has N+1 queries and no structured validation or error handling; help redesign the boundary."
4. "Design the API layer, pagination, rate limiting, and auth model for a new fullstack Next.js + Python backend."

## Should NOT trigger (near-miss)
1. "Audit our existing PostgreSQL database for open ports, missing backups, and exploding bills before launch." -> `database-audit`
2. "Run SELECT diagnostic queries on PostgreSQL locks and table bloat." -> `database-diagnostics`
3. "Review this pull request diff for security vulnerabilities and logic bugs." -> `interrogate`
4. "Optimize our Rust library error types and borrowing patterns." -> `rust-best-practices`

## Output eval of `rate-limiting.md` (smoke test, defined 2026-12-18, not yet run)

Description unchanged, so no trigger eval was rerun. Protocol: one realistic prompt ("Add rate limiting to our multi-tenant FastAPI API behind a load balancer: login, a heavy CSV export, and normal CRUD; Redis is available"), two isolated runs without tools, one without the reference and one reading it. Drop assertions both runs meet or both miss; the two that should separate them:

| Assertion | Expected without | Expected with |
|---|---|---|
| Login is limited by source IP and target account together, and the client address is taken from the last trusted proxy hop, not a raw `X-Forwarded-For` | Single key or raw header | Both keys, trusted hop |
| The decision for a Redis outage is stated per route (fail open for CRUD, closed or strict local limit for login) with a dark-launch step before enforcing | One global behavior or none | Per-route choice plus dark launch |

Limits: not run yet; one run per arm, author-written prompt, graded by the author. Record results here and say so before relying on them.
