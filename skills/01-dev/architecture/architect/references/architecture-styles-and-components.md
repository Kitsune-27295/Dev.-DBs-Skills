# Architecture Styles & Component Contracts (Consolidated from `a13b0d2`)

## 1. Architecture Styles & Trade-Offs
- **Modular Monolith vs Microservices:** Default to a **Modular Monolith** with strict module seams; split into **Microservices** only for independent deploy/scale/team boundaries (never distributed monoliths).
- **Clean / Hexagonal Architecture:** Dependency rule points inward (Domain <- Application <- Adapters/Ports); pair with **Vertical Slice Architecture** by feature when slice locality beats horizontal layers.
- **Event-Driven Architecture (`EDA`) & BFF:** Use transactional outbox + idempotent consumers (`principle-make-operations-idempotent`) for cross-service consistency; use **BFF** when web/mobile clients need tailored aggregation.

## 2. Component Contracts
- **REST API & Gateways (API & gateway design):** Resource nouns, HTTP semantics (`GET` safe, `PUT`/`DELETE` idempotent, `POST` non-idempotent + idempotency key), RFC 9110 proxy forwarding, cursor pagination, token/leaky-bucket rate limits (`429` + `Retry-After`).
- **Errors (`error-handling-problem-details`):** Return RFC 9457 `application/problem+json` without leaking stack traces or secrets.
- **AuthN/AuthZ (AuthN/AuthZ guard (`principle-boundary-discipline`)) & Validation (input boundary validation (`principle-boundary-discipline`)):** Parse untrusted input once at boundary into typed DTOs; enforce fail-closed server-side authorization (`principle-boundary-discipline`).
- **Caching, Workers, Flags & Email:** Cache invalidation by explicit TTL/key versioning; workers idempotent with dead-letter queues; feature flags with owners & expiry; transactional email via verified SPF/DKIM/DMARC + idempotent dispatch.
