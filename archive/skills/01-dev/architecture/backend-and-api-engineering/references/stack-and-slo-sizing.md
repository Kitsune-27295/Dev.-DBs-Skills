# Stack Sizing, SLO Floors, and Monolith Boundaries

## Contents
- Workload sizing matrix
- Monolith vs extracted service gates
- Fullstack integration seam

## Workload sizing matrix

| Team size (12m) | Expected p99 QPS | Recommended pattern | Latency p99 target |
|---|---|---|---|
| 1-15 | < 200 | Modular monolith (TypeScript/Fastify or Python/FastAPI) on single PostgreSQL | <= 500-600 ms |
| 15-25 CRUD/CMS | < 500 | Django modular monolith on PostgreSQL + Redis cache | <= 800 ms |
| >= 30 or hot path | >= 1,000 | Modular monolith + extracted compute/edge service (Go or Rust) | <= 200 ms |

Always state **RPO** (acceptable data loss window, e.g. 5 min PITR), **RTO** (recovery time target), and the named owner of the error budget.

## Monolith vs extracted service gates

Keep modules in one deployable unit unless two of these hold:
1. Independent scaling profiles conflict (e.g., CPU-heavy video transcoding vs low-latency auth).
2. Independent failure isolation or compliance boundary demands separate credentials/VPCs.
3. Distinct teams deploy multiple times daily with measurable release contention.

Do not mirror microservices inside a clone or greenfield app; keep one database schema with explicit module ownership (`architect`).

## Fullstack integration seam

When pairing a frontend (Next.js/React) with a backend API:
- Share one schema contract (OpenAPI spec or generated typed client) instead of drifting handwritten fetch DTOs.
- Keep secrets, third-party API keys, and RBAC checks strictly server-side; UI gates hide buttons, server routes enforce authorization.
- In Python/Django or SQLAlchemy services, audit endpoints with `N+1` checks (`select_related`, `prefetch_related`, joinedload) before blaming CPU.
