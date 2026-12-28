# RLS policy performance: caching, indexes and helper functions

Sources: https://www.postgresql.org/docs/current/ddl-rowsecurity.html · https://www.postgresql.org/docs/current/sql-createfunction.html · https://www.postgresql.org/docs/current/xfunc-volatility.html · https://www.postgresql.org/docs/current/using-explain.html · Ideas re-expressed from the MIT-licensed `supabase-postgres-best-practices` skill (github.com/supabase/agent-skills, commit c9be0e9); SQL is this pack's own · Last verified 2026-12-18

What a policy should allow (roles, grants, `to`, tenant isolation) is owned by [area-exposure.md](area-exposure.md) and `interrogate`. The general cost facts (policy runs per row, `leakproof`, test through the application role) are in [rls-bulk-writes-and-upserts.md](rls-bulk-writes-and-upserts.md). This page holds the patterns that make a correct policy cheap.

## 1. Evaluate the session identity once, not per row

A policy usually compares a row column with "who is asking", read from a function or a session setting. Written bare, the planner treats that call as part of the row filter and may run it for every candidate row.

```sql
-- per-row call (slow on large tables)
CREATE POLICY invoices_tenant ON invoices
  USING (tenant_id = current_setting('app.tenant_id')::uuid);

-- one evaluation per statement: an uncorrelated sub-select becomes an InitPlan
CREATE POLICY invoices_tenant ON invoices
  USING (tenant_id = (SELECT current_setting('app.tenant_id')::uuid));
```

Why it helps (planner behavior, documented in the EXPLAIN chapter): a sub-select that references no column of the outer row is computed once and its result reused; wrapping the call turns it into such a sub-select. Conditions:

- the wrapped expression must not depend on the row; if it does, the wrapper changes nothing;
- the function should be declared `STABLE` (it reads session state or the database but does not change it); a `VOLATILE` function is not safe to cache this way, and a wrongly declared `IMMUTABLE` one can freeze a value that must change per session;
- the same trick applies to any per-request lookup used in a policy, for example a role or team id read from a setting.

## 2. Index the columns the policy filters on

The policy predicate is added to every query on the table, so its column is in the `WHERE` of each of them. Without an index the safest query becomes a table scan.

- Create an index whose leading column is the policy column (`tenant_id`, `owner_id`); for tenant tables prefer composite indexes `(tenant_id, <hot filter>)` so the policy and the query's own filter use one index ([pagination-and-index-design.md](pagination-and-index-design.md) for column order).
- The documentation gives no figure for the gain; measure it (section 5) and never quote a multiplier from a blog.
- Also repeat the condition in the application query when it is cheap and obvious (`WHERE tenant_id = $1`). The policy remains the guard; the explicit filter gives the planner the condition up front and lets it pick the index even when it cannot push the policy predicate down. Treat this as an option to test, not a rule.

## 3. Keep the policy expression shallow

- Best case: a comparison of a row column with a once-evaluated value, as above.
- A correlated sub-select (`EXISTS (SELECT 1 FROM memberships m WHERE m.team_id = orders.team_id AND ...)`) runs per row. If you need membership checks, either denormalize the key onto the row, or move the lookup into a helper (section 4) and make sure the lookup table is indexed on the compared columns.
- Joins and views: a view runs with its owner's rights by default and can skip policies of the base tables; the documented fix is `security_invoker` on the view (PostgreSQL 15 and later). Check it before concluding a table "has no cost".
- Avoid policies that call volatile or network-touching functions; they cannot be cached and make plans unpredictable.

## 4. Security-definer helper for a membership lookup

When the check must read another table that the caller cannot read, put it in a function that runs with its owner's rights, then call it once per statement:

```sql
CREATE SCHEMA IF NOT EXISTS private;          -- not exposed to API roles

CREATE FUNCTION private.is_team_member(p_team uuid)
RETURNS boolean
LANGUAGE sql STABLE SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$
  SELECT EXISTS (
    SELECT 1 FROM public.team_members tm
    WHERE tm.team_id = p_team
      AND tm.user_id = (SELECT current_setting('app.user_id')::uuid)
  );
$$;

REVOKE EXECUTE ON FUNCTION private.is_team_member(uuid) FROM PUBLIC;
GRANT  EXECUTE ON FUNCTION private.is_team_member(uuid) TO app_user;

CREATE POLICY orders_team ON orders
  USING ((SELECT private.is_team_member(team_id)));
```

Safety rules from the `CREATE FUNCTION` page, all required for the pattern to be safe:

- set `search_path` on the function (and schema-qualify objects), otherwise a caller can shadow names the function resolves;
- `EXECUTE` is granted to `PUBLIC` by default: revoke it and grant only the roles that need it;
- the function bypasses the policies of the tables it reads, so it must check the caller's identity itself, as above, and must never take the user id as a parameter the caller controls;
- keep it in a schema that API roles cannot see.

Note the wrapper still receives `team_id` from the row, so it runs once per distinct row value at worst, not once per statement; keep it cheap and index `team_members (team_id, user_id)`.

## 5. How to verify (read-only, on a copy, through the application role)

1. `SET ROLE app_user;` (or connect as it), then `EXPLAIN (ANALYZE, BUFFERS) SELECT ...` inside `BEGIN; ... ROLLBACK;`. A superuser or table owner skips policies and shows a false picture.
2. Look for an `InitPlan` node under the scan (section 1 worked) and an `Index Scan` or `Bitmap Index Scan` on the policy column (section 2 worked). A `Seq Scan` with `Filter:` repeating the policy function means it still runs per row.
3. Compare `Execution Time` and `Buffers` with the policy temporarily absent on the copy (`ALTER TABLE ... DISABLE ROW LEVEL SECURITY` on the copy only, never on a shared database).
4. Policies in force: `SELECT schemaname, tablename, policyname, qual, with_check FROM pg_policies;` and function volatility: `SELECT proname, provolatile, prosecdef, proconfig FROM pg_proc WHERE pronamespace = 'private'::regnamespace;` (`provolatile` `s` = stable, `prosecdef` true = security definer, `proconfig` shows `search_path`).
5. Index use over time: `pg_stat_user_indexes.idx_scan` for the policy index, read with the reset time in mind (`database-diagnostics`).

## How an agent should apply this

- Report a policy that calls a function bare, a policy column with no index, a correlated sub-select, or a security-definer function without `search_path` and a revoked `PUBLIC` execute, each with the policy text as evidence.
- Propose the wrapped form and the index as separate migrations; never loosen a policy to gain speed.
- Prove the gain with the plan before and after under the application role; say which role ran it.
