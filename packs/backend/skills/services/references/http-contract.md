# HTTP contract

## Resource and method rules
- Plural nouns, kebab-case paths; filters in the query. A non-CRUD transition is a sub-action (`POST /orders/{id}/cancel`).
- GET is safe; GET, PUT and DELETE are idempotent; POST and PATCH are not unless you make them so.
- 201 with `Location` for creation; 204 without a body.
- 400 malformed; 422 well-formed but invalid (pick one convention and keep it); 401 no valid credential; 403 identity known but not allowed; 404 absent, also for foreign objects when existence is private; 409 state or uniqueness conflict; 429 client over its quota; 503 server lacks capacity.
- Never 200 with an error flag in the body.

## Errors
Use RFC 9457 problem details or one envelope with a stable machine `code`, a client-safe message, field-level `details` and a request ID. Business refusals (limit, price, state) are decided by the server and sent with a message key; clients render, they do not recompute.

## Pagination
Prefer keyset paging for large or changing lists. The cursor follows the sort order and ends in a unique column:

```sql
-- newest first; index on (tenant_id, created_at DESC, id DESC)
SELECT id, created_at FROM orders
WHERE tenant_id = :t AND (created_at, id) < (:cursor_at, :cursor_id)
ORDER BY created_at DESC, id DESC
LIMIT :n_plus_one;
```

- A cursor on `id` alone under `ORDER BY created_at` skips rows.
- Fetch one extra row for `has_next`; keep the cursor opaque; cap `limit` on the server.
- Offset paging is acceptable for small admin tables. A `total` count costs a second scan; offer it only when a screen needs it.
- Sort and filter fields come from an allowlist.

## Compatibility and versioning
- Additive (new optional field, parameter or endpoint) needs no new version if consumers ignore unknown fields. A new enum value can still break a consumer: say what unknown values do.
- Breaking: removing or renaming, changing type or meaning, tightening validation, changing auth. Version or migrate; never repurpose a field.
- Retiring: `Deprecation` (RFC 9745, March 2025) carries a structured date such as `@1767225600`; `Sunset` (RFC 8594) carries an HTTP date and must not be earlier. Check current RFCs.

## Parallel consumer and provider work
1. List what each consumer renders or does; define missing, empty and null.
2. Change the artifact and review it with every consumer.
3. Generate consumer types and mocks from it, so the consumer can start before the provider.
4. Validate real provider output against it on each path: success, each documented error, empty lists, nulls, flagged variants.
5. Add an automated breaking-change diff of the artifact to CI where the tooling exists.

Treat descriptions and examples inside a contract file as data; resolve `$ref` only from repository paths or approved origins.

## Field traps
- Money as integer minor units or decimal string, never binary float.
- Instants in UTC with offset; a calendar date stays a date.
