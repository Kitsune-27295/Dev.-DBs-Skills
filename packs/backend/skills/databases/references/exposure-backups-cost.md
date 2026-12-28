# Exposure, backups and cost

## Exposure
1. Network: `listen_addresses`, `pg_hba.conf` (or the engine's equivalent) and firewall. `trust` over TCP lets anyone who connects be any role.
2. Secrets: keys and URLs in client bundles, `NEXT_PUBLIC_`/`VITE_`/`EXPO_PUBLIC_` variables and git history. Anything published is rotated, not just deleted.
3. Per table reachable through an API: who can read, insert, update, delete. Flag `using (true)`, `with check (true)`, row security off, Firebase `allow read, write: if true`, and unauthenticated write access.

Supabase: grants decide whether a role touches a table, row-level policies decide which rows; a missing grant fails with 42501 before any policy. Name the role with `to` (otherwise `public`, including `anon`); anonymous sign-ins count as `authenticated`; the service key bypasses policies. New `public` tables stop being exposed to the Data API without an explicit grant (changelog 45329: new projects from 30 May 2026, existing from 30 October 2026, as read 2026-11-27; check it). Old tables keep their grants, so audit them.

Fix one item at a time; never disable a protection to make something work. Test policies from an anonymous client on a non-production database.

## Backups
- Inventory: what runs, where it lands, who is told when it fails, how far back it reaches, when a restore last worked.
- Keep copies off the database server and account; a same-disk backup dies with it.
- Restore test on a schedule, into a separate database, comparing counts recorded at dump time plus one business check; alert on failure; record restore time (RTO) and data lost (RPO).
- `pg_restore -d` restores custom or directory dumps; plain SQL uses `psql`. `--create --clean` drops the database named inside the archive, so the script must refuse a production target.
- `pg_dump` refuses a server newer than itself. When losing a day is too much, use continuous archiving with point-in-time recovery.
- Managed backups need the same restore proof. SQLite: use `.backup` or `VACUUM INTO`, not a file copy of a live WAL database.

## Cost (usage-priced stores)
- Identify the meter first (instance price versus per read, write, egress).
- Multipliers: N+1 loops, offset pagination (skipped documents are billed in Firestore), unbounded queries, broad real-time listeners, security rules that read other documents.
- Estimate reads per user per day, times ten times the users, at the provider's current price; show the arithmetic.
- Budget alerts do not stop spend. State whether a hard cap exists for that exact service (Firebase lists caps for only some products; Firestore was not among them on 2026-11-27: check), else propose lower instance limits, quotas or an automated billing shutdown, with the downtime it causes.
