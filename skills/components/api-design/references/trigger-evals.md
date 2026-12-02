# Trigger evals: api-design

Authored as a held-out set; not yet run through a scored trigger eval.

## Should trigger
1. "Review the endpoints of this orders service and tell me what is inconsistent." Expected: this skill.
2. "How do I paginate and filter this listing so clients don't break when data changes?" Expected: this skill.
3. "How do I version my API without breaking existing clients?" Expected: this skill, linking `parallel-change-expand-contract`.

## Near-miss (should not trigger)
1. "What should the 422 error body look like?" Expected: `error-handling-problem-details`.
2. "Write an OpenAPI spec and fail CI on breaking changes." Expected: `arc42-api-contracts-architecture`.
3. "Which rate limiting algorithm fits our public API?" Expected: `rate-limiter-throttler`.
4. "Our gateway returns 502 on upstream timeouts; what should it return?" Expected: `api-gateway-reverse-proxy`.
5. "Page 800 of our feed is slow in Postgres." Expected: `database-audit`.
