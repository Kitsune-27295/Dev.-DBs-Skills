# Area 1: Database exposure (the open door)

A leak cannot be undone, so this check comes first. The database door stays closed, the service key stays out of the browser, and every table the public API can see has an access rule you can explain in plain words. Generic safety rules: `fundamentals-audit`. Sources: [sources.md](sources.md).

## 1. Steps (report first)

1. **Where does the database run, and does its port accept connections from outside?** VPS, managed Postgres, Supabase, Firebase or another. On a VPS read `listen_addresses`, `pg_hba.conf` and the firewall, and say exactly what is open. PostgreSQL listens only on the loopback address by default, so an exposure is something someone configured: a server bound to every address, a `pg_hba.conf` line that admits `0.0.0.0/0`, or a `trust` method over TCP (it lets anyone who can connect log in as any role without a password). Done when each opening is named with the file or setting that causes it.
2. **Secrets.** Search for service keys, database passwords and connection strings in client code, in public variables (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`) and in git history: a deleted secret is still in the history. List the ones to **rotate** because they were already published. The service key is never in the browser; classifying and moving secrets is `never-trust-the-client`.
3. **Table by table.** Every table the public API can see, and for each one, in plain words, who can read, insert, update and delete. Flag whatever opens everything: `using (true)`, `with check (true)`, Firebase `allow read, write: if true`, a table with security switched off, a role granted more than the app uses. On Supabase read the grants as well as the policies (see the Supabase reference).
4. **Report:** each finding, its risk (high, medium, low) and the proposed fix.

A part that does not apply (no database reachable through an API, no VPS) is reported as **not applicable**, never forced into findings.

## 2. Fixes

- The first pass is the report alone: nothing is changed.
- Then fix them one at a time, each as its own migration, and wait for the owner's OK on every one. Warn before anything that could take the app down.
- Never disable an existing protection to make something work.
- Policy tests count only against a real database that is not production; see the routing order in section 3.

## 3. Which RLS reference goes first

Order for any row-level-security question: (1) [supabase-grants-and-rls.md](supabase-grants-and-rls.md) here, because a missing grant fails (error 42501) before any policy runs and the default-grant change decides what the Data API sees; (2) `security-audit` `tenant-isolation-and-rls-checks` for how the policies behave and what to confirm in them; (3) `integration-tests` `tenant-isolation-and-logic-layer` last, to prove tenant isolation by test on a non-production database. Policy speed is in [rls-bulk-writes-and-upserts.md](rls-bulk-writes-and-upserts.md).

## 4. Evidence behind the lesson

Dated incident and rollout claims (UpGuard count, Supabase default-grant dates) live in [exposure-incidents-and-lessons.md](exposure-incidents-and-lessons.md), marked as not re-verified. Confirm the state of your own project instead of assuming it.
