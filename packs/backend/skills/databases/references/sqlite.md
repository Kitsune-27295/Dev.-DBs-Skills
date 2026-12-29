# SQLite

Diagnose a copy: `sqlite3 -readonly live.db ".backup copy.db"` (verify this works on your build). Integrity and size checks read every page.

```sql
SELECT sqlite_version();
PRAGMA quick_check;          -- stop and report if not 'ok'
PRAGMA integrity_check;      -- adds index-versus-table comparison
PRAGMA foreign_key_check;    -- neither check above reports orphans
PRAGMA journal_mode;
PRAGMA freelist_count; PRAGMA page_count; PRAGMA page_size;
SELECT m.name, f."from" FROM sqlite_schema m, pragma_foreign_key_list(m.name) f
WHERE m.type = 'table';      -- then confirm each has an index
```

Do not run writing forms (`wal_checkpoint`, `optimize`, `vacuum`, setters) during diagnosis.

## Reading
- `foreign_keys`, `synchronous`, `busy_timeout` are per connection: what you see is yours, ask what the application sets on open.
- WAL: the `-wal` file is part of the database; it needs one host (no network filesystem); long readers stall checkpoints and grow it.
- "database is locked": check busy timeout, long transactions, `locking_mode`.
- Deleted rows leave free pages; only `VACUUM` or auto-vacuum shrinks the file.
- No usage statistics exist: use `EXPLAIN QUERY PLAN` on the application's statements. Missing `sqlite_stat1` means never analyzed; `dbstat` depends on a compile option.
- Without `STRICT` tables, any type goes into any column.
- A WAL-reset corruption bug needing concurrent writers or checkpointers is fixed in 3.51.3 and 3.53.0 (backports 3.44.6, 3.50.7), per the docs read 2026-11-27: check the release notes.
