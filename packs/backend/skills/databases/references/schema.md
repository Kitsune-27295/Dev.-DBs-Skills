# Schema and constraints

## Family
Default to a relational database (Postgres) for money, users, orders and relations. Document stores fit self-contained records with known access paths; consistency then lives in your code. Key-value stores hold what you can lose unless durability is configured and tested. Give the reason; the owner decides; an audit does not migrate data.

## Types
| Need | Use | Avoid |
|---|---|---|
| Money | integer minor units or `numeric`, plus currency | `float`, Postgres `money` |
| Instant | `timestamptz` (MySQL: UTC by convention) | `timestamp` without zone |
| Day ranges | `>= start AND < next` | `BETWEEN` on timestamps |
| Text | `text` plus `CHECK` when a rule exists | `char(n)`, arbitrary `varchar(255)` |
| Keys | identity `bigint`; `bigint` for anything that may pass 2^31 | `serial`, gap-free assumptions |

Random UUIDv4 keys scatter B-tree inserts; time-ordered ids help (check version support). Unguessable ids never replace authorization. Postgres folds unquoted names to lower case and truncates at 63 bytes.

## Constraints
- Every relation a foreign key; `NOT NULL` where required; `UNIQUE` on natural identifiers; `CHECK` for ranges and sets; unique partial index for "one active per user"; exclusion constraint for overlapping ranges.
- `UNIQUE` allows many NULLs (Postgres 15+ offers `NULLS NOT DISTINCT`). `CHECK` passes on NULL and cannot read other rows.
- Choose `ON DELETE` explicitly; `CASCADE` removes more than people expect.
- Postgres and SQL Server do not index the referencing column of a foreign key; add one where joins or parent deletes use it. InnoDB creates it.
- SQLite enforces foreign keys only when the connection sets `PRAGMA foreign_keys=ON`.

## Before adding a rule
Count the rows that already break it (orphans, duplicates, NULLs, out of range), report the number, and let the owner choose repair or quarantine. Never delete data to make a rule pass.

```sql
SELECT count(*) FROM orders o LEFT JOIN customers c ON c.id = o.customer_id
WHERE o.customer_id IS NOT NULL AND c.id IS NULL;
```

## Partitioning
Only for a measured size or retention need, not a missing index. Unique and primary keys must include the partition key; an existing table is not converted in place.
