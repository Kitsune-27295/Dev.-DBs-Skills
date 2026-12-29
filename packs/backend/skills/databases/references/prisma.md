# Prisma

Majors differ (client output path, driver adapters, config file, CLI flags): run `npx prisma --version` and read that major's docs.

Everything below is for Prisma 7 and earlier. Prisma 8 (`latest` on npm when checked, 2026-12-29) has a different CLI (`contract`, `migration`, `db update`) without `migrate dev`, `migrate deploy` or `db push`: read its docs.

## Query traps
- `undefined` in `where` means no filter: `deleteMany({ where: { authorId: undefined } })` targets every row. Validate inputs, or enable `strictUndefinedChecks` (preview from 5.20.0) with `Prisma.skip`.
- `updateMany` and `deleteMany` return `{ count }`, not rows. `deleteMany()` with no filter empties the table.
- Soft delete: every read must filter `deletedAt: null`; `findUnique` accepts that filter beside a unique field since 5.0.0 (preview from 4.5.0); older versions need `findFirst`.
- `@updatedAt` is set by the client, not the database: raw SQL and other writers leave it stale. An empty update leaves it unchanged. Test bulk writes on your version.
- Interactive `$transaction` times out after 5 s by default: no HTTP or e-mail inside; use only `tx`, never the outer client.
- Cursor pagination needs a unique final `orderBy` field; take one extra row.
- Error codes: `P2002` unique, `P2003` foreign key, `P2025` record not found. Translate at the service boundary.
- Map entities to response objects; a default query returns every scalar, password hashes included.

## Connections
One client per process (cache on `globalThis` for hot reload). Serverless multiplies pools: use an external pooler and a tiny per-instance pool. With driver adapters the pool is configured on the driver; `connection_limit` URL parameters belong to the older engine.

## Migrate
- `migrate dev` is for a disposable local database: on drift it can ask to reset. Shared and production use `migrate deploy`, which does not detect drift.
- `db push` writes no history; `migrate reset` drops data.
- Baseline an existing database with `migrate diff` to generate, then `migrate resolve --applied`.
- Use `--create-only` and edit the SQL: a field rename is generated as drop and add.
- Never edit an applied migration (checksum mismatch).
