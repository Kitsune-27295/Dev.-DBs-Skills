# MySQL and MariaDB

Run `SELECT VERSION();` first: the two have diverged. Facts below are version-dependent; check current docs.

- Upsert: MySQL 8.0.19+ accepts a row alias (`VALUES (...) AS new ... SET v = new.v`) and deprecates `VALUES(col)` from 8.0.20; MariaDB uses `VALUES(col)`.
- MySQL 8.4 removed `SHOW SLAVE STATUS`, `CHANGE MASTER TO`, `SHOW MASTER STATUS`: use `SHOW REPLICA STATUS`, `CHANGE REPLICATION SOURCE TO`, `SHOW BINARY LOG STATUS`.
- Text is `utf8mb4`; `utf8` has meant 3-byte.
- DDL commits implicitly, so a multi-statement migration cannot roll back. State `ALGORITHM=INSTANT` or `INPLACE, LOCK=NONE` so the server errors instead of copying the table; metadata locks still wait behind open transactions.
- InnoDB default isolation is REPEATABLE READ: locking reads and updates take gap locks, and an unindexed `UPDATE` locks far more rows than it changes.
- `SKIP LOCKED` (MySQL 8.0, MariaDB 10.6) for queues only.
- Deadlock details: `SHOW ENGINE INNODB STATUS`, overwritten by the next one. Retry the whole transaction.
- `EXPLAIN ANALYZE` executes (MariaDB: `ANALYZE SELECT`). Watch `type: ALL`, `key: NULL`, filesort and temporary tables on hot paths.
- Pool recycle below server `wait_timeout`, with a pre-ping.
- Reads after writes go to the primary (permissions, checkout, idempotency keys).
- Slow log and `SET GLOBAL` changes are the owner's to make.
- Runtime user: data grants on its schema only, TLS across hosts; a separate migration user.
