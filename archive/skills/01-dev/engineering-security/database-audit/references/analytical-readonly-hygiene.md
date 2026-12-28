# Analytical & Read-Only Query Hygiene (DuckDB / SQLite / Lakehouse)

Read when auditing analytical read-only servers, local DuckDB/SQLite query tools, or text-to-SQL harnesses.

1. **Ephemeral read-only connections:** open local analytical DBs with `read_only=True` per query (or scoped pool) instead of holding long-lived write handles in read-only tools.
2. **Hard row + character caps:** enforce both `max_rows` and a `max_chars` budget with progressive row trimming (e.g., 10% step-down) rather than mid-cell truncation that breaks JSON/Markdown tables.
3. **Interruptible query timeout:** pair execution with a timer (`threading.Timer` + `conn.interrupt()`) so runaway joins or full scans cannot pin a worker thread indefinitely.
4. **Secret-free connection targets:** reject inline tokens/passwords in `db_path` or URI query strings; inject credentials via environment/secret store and double-percent-decode URLs before log scrubbing.
5. **Lexical SQL allowlisting:** strip `--` and `/* ... */` comments and quoted string literals before checking for forbidden DDL/DML/PRAGMA keywords or unallowed table names.
