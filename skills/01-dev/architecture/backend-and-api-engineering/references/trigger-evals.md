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
