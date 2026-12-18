# Index types beyond B-tree: GIN, GiST, BRIN, hash, JSONB and text search

Sources: https://www.postgresql.org/docs/current/indexes-types.html · https://www.postgresql.org/docs/current/gin.html · https://www.postgresql.org/docs/current/brin.html · https://www.postgresql.org/docs/current/datatype-json.html · https://www.postgresql.org/docs/current/textsearch-indexes.html · https://www.postgresql.org/docs/current/pgtrgm.html · Ideas re-expressed from the MIT-licensed `supabase-postgres-best-practices` skill (github.com/supabase/agent-skills, commit c9be0e9); SQL is this pack's own · Last verified 2026-12-18

[pagination-and-index-design.md](pagination-and-index-design.md) owns B-tree design (order, partial, covering, expression). The earlier "not covered" note about GIN, BRIN, GiST, full-text search and JSONB is closed by this page. Schema facts (types, keys, foreign-key indexes) stay in [area-schema.md](area-schema.md) and [missing-foreign-key-index.md](missing-foreign-key-index.md).

## 1. Pick the index type from the operator, not the column

An index helps only when the query's operator belongs to the index's operator class. A B-tree on a `jsonb` or array column exists but does nothing for `@>`.

| Query shape | Index | Note |
|---|---|---|
| `=`, `<`, `>`, `BETWEEN`, `ORDER BY` on scalars | B-tree (default) | covers most columns |
| `@>`, `<@`, `&&` on arrays; `@>`, `?` on `jsonb`; `@@` on `tsvector` | GIN | slower writes, larger; reads win |
| ranges, geometry, nearest-neighbor ordering, overlap | GiST | also exclusion constraints |
| very large, append-mostly table filtered by a column that follows physical order (time, serial id) | BRIN | tiny index, coarse |
| equality only | hash | rarely worth it; a B-tree also serves `=` and ordering |
| `LIKE '%word%'`, `ILIKE`, similarity | GIN or GiST with `pg_trgm` | extension; a B-tree cannot serve a leading wildcard |

## 2. JSONB

```sql
-- containment queries (@>) and key-existence (?)
CREATE INDEX products_attrs_gin ON products USING gin (attrs);

-- only @>, but a smaller and faster index
CREATE INDEX products_attrs_path ON products USING gin (attrs jsonb_path_ops);

-- one hot key compared with = : an expression index is smaller than GIN
CREATE INDEX products_brand_idx ON products ((attrs ->> 'brand'));
```

- The default operator class supports more operators; `jsonb_path_ops` supports containment only and is smaller (documentation). Choose by the operators the code actually uses.
- A query must use the same expression as the expression index (`attrs ->> 'brand'`, not `attrs -> 'brand'`).
- If a key is filtered, joined or constrained on every request, it is a column: promote it and give it a type and a constraint ([area-schema.md](area-schema.md)).

## 3. Full-text search

```sql
ALTER TABLE articles ADD COLUMN search tsvector
  GENERATED ALWAYS AS (
    to_tsvector('english', coalesce(title, '') || ' ' || coalesce(body, ''))
  ) STORED;
CREATE INDEX articles_search_idx ON articles USING gin (search);

SELECT id, title, ts_rank(search, q) AS rank
FROM articles, websearch_to_tsquery('english', $1) AS q
WHERE search @@ q
ORDER BY rank DESC LIMIT 20;
```

- Store the vector (generated column, PostgreSQL 12 and later) so it is not recomputed per row, and index it with GIN.
- Pass user text through `websearch_to_tsquery` or `plainto_tsquery`; `to_tsquery` raises a syntax error on raw input.
- Name the text-search configuration (`'english'`) in both the column and the query, or the index is not used.
- `ORDER BY rank` still ranks every match; keep the result set small with filters and `LIMIT`.
- For substring or typo-tolerant matching, a trigram index (`USING gin (col gin_trgm_ops)`) is the tool; installing the extension is the owner's decision.

## 4. BRIN

A BRIN index stores a min/max summary per block range. It is tiny and cheap to maintain but useful only when the indexed column's values correlate with physical row order, which holds for an append-only `created_at` and rarely otherwise.

```sql
CREATE INDEX events_created_brin ON events USING brin (created_at);
```

Check the correlation first (section 6). Rows updated or inserted out of order erode it. It narrows the scan to some block ranges; it never returns exact rows, so expect a `Bitmap Heap Scan` with a recheck.

## 5. Costs to weigh

- Every index slows writes and uses disk ([area-query-performance.md](area-query-performance.md) rule: justify by a measured query). GIN is the heaviest on write; PostgreSQL batches its updates in a pending list, which makes single inserts cheap and an occasional insert or search pay the flush.
- Build on a live table with `CREATE INDEX CONCURRENTLY` as its own migration; failed builds leave an `INVALID` index.
- Hash indexes are crash-safe on supported versions, but add nothing a B-tree lacks for most workloads.

## 6. How to verify (read-only, on a copy)

1. `EXPLAIN (ANALYZE, BUFFERS)` inside `BEGIN; ... ROLLBACK;` for the real query: expect `Bitmap Index Scan` on the new index. A `Seq Scan` means the operator, expression or text-search configuration does not match the index, or the table is small.
2. Is it used at all: `SELECT relname, indexrelname, idx_scan FROM pg_stat_user_indexes WHERE relname = 'products';` (counters since the last reset; say the window).
3. Size and cost: `SELECT pg_size_pretty(pg_relation_size('products_attrs_gin'));` against the table size.
4. BRIN suitability: `SELECT attname, correlation FROM pg_stats WHERE tablename = 'events' AND attname = 'created_at';` a value near 1 or -1 fits; near 0 does not.
5. Validity: `SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid;` (the engine scripts are in `database-diagnostics`).

## How an agent should apply this

- Flag a B-tree on a `jsonb`, array or `tsvector` column, `LIKE '%x%'` on a large table, and `to_tsvector(...)` computed inline in a hot `WHERE` with no stored column.
- Propose one index at a time with the query that justifies it and the plan that proves it; hand the `CREATE INDEX CONCURRENTLY` to the owner.
- Never claim a speed-up multiplier without a before and after plan.
