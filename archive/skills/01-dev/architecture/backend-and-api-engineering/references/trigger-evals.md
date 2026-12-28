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

## Output eval of `rate-limiting.md` (2026-12-18, smoke test, run)

Prompt: "Add rate limiting to our multi-tenant FastAPI API behind a load balancer: login, a heavy CSV export, and normal CRUD; Redis is available."

| Assertion | Without | With |
|---|---|---|
| Login is limited by source IP and target account together, with the client address from a trusted proxy hop | Met | Met: dropped, both arms |
| A Redis outage is decided per route, with a dark-launch step before enforcing | Per-route choice, no dark launch | Per-route choice plus "dark launch first" with a no-deploy switch |

One assertion separated the arms (the dark launch). Limits: one run per arm, haiku, text only; prompts and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules, so some project terms appear in both answers. Read it as an indication, not proof.

## consumer-first-contract-change.md output eval (2026-12-22)

Prompt: "React front end and FastAPI back end built in parallel for a new checkout; last week a renamed field broke the front and a large order ID arrived rounded in the browser. How do we organize the work so it does not happen again?"

| Assertion | Without | With |
|---|---|---|
| One authoritative contract artifact (OpenAPI), copies are not authority | Met | Met: dropped, both arms |
| Contract changed and reviewed before code | Met | Met: dropped, both arms |
| Provider output validated against the contract, not only static types | Met | Met: dropped, both arms |
| Mocks and fixtures must satisfy the contract | Met | Met: dropped, both arms |
| IDs as strings and the database driver set to return string or bigint (converting after rounding does not repair it) | Not met: string only | Met |
| Business verdicts computed in the backend and served with a message key | Not met | Met |

Two assertions separated the arms (driver-level ID fix, backend-owned verdicts). The without-arm had useful points the new reference lacks: an automated breaking-change diff of the contract in CI, money as integer cents or decimal string, and a team convention list. Candidate follow-up: add the CI diff check to the reference. Limits: one prompt and one run per arm, sonnet, text only, no tools beyond reading the one reference in the with-arm; the author of the reference wrote the prompt and the assertions and graded the outputs (arm labels were randomized and hidden from the answering agents, but the grader could tell the with-arm from its wording, so grading was not blind); assertions come from the new reference, so this measures adherence to it, not general quality. Both arms got the same descriptions: the skill descriptions were not changed, so no trigger eval was rerun (the router reads descriptions only).
