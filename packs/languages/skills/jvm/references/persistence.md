# JPA / Hibernate and Exposed

## JPA and Hibernate

- **N+1:** collections stay lazy; fetch per use case with `join fetch`, `@EntityGraph`, batch size or a DTO projection. Count the SQL statements in a test instead of reading the code.
- **Fetch join plus `Pageable`** on a collection makes Hibernate page in memory (it logs a warning). Page the ids first, then fetch those.
- **Two `List` collections** fetched together throw `MultipleBagFetchException`; two `Set`s avoid the error but still multiply rows.
- **`GenerationType.IDENTITY` disables JDBC insert batching**, so `hibernate.jdbc.batch_size` with `saveAll` does nothing for inserts. Use a sequence with an allocation size matching the database increment, and `hibernate.order_inserts`.
- `save` on an entity with an assigned id does a `merge` (select then write) unless it implements `Persistable` or has a version.
- **Open Session in View** is on by default in Spring Boot: lazy loading in the web layer works by accident and holds connections. Decide `spring.jpa.open-in-view` explicitly.
- Entity `equals`/`hashCode` must not use generated ids naively or lazy relations; avoid Lombok `@Data` on entities.
- `@Transactional(readOnly = true)` for reads. A managed entity changed inside a transaction is saved at commit without calling `save`.
- Concurrent edits need `@Version`; handle the optimistic-lock failure.
- Auditing needs `@EnableJpaAuditing` and `@EntityListeners(AuditingEntityListener.class)`.
- Schema changes go through Flyway or Liquibase, never `ddl-auto` in production; destructive steps use expand, migrate, contract.
- Pool size is measured, not guessed: many instances times a large pool exhausts the database. Keep remote calls outside transactions so connections return.
- SQL and bind logging (`org.hibernate.SQL`, `org.hibernate.orm.jdbc.bind`) is for local debugging: it prints data.

## Exposed

**1.0 break** (JetBrains 1.0 migration guide, checked 2026-12-28): imports moved to `org.jetbrains.exposed.v1.*` (`v1.core.Table`, `v1.jdbc.Database`, `v1.dao`), and `newSuspendedTransaction` is deprecated. With a JDBC driver use `suspendTransaction()`, which takes no context argument:

```kotlin
suspend fun rename(id: Int, to: String): Boolean = withContext(Dispatchers.IO) {
    suspendTransaction(db) { Users.update({ Users.id eq id }) { it[name] = to } > 0 }
}
```

Below 1.0 the old imports and `newSuspendedTransaction(Dispatchers.IO, db)` apply. `exposed-r2dbc` is a separate API.

- Pass `db` explicitly; do not rely on the global default database.
- A nested `transaction` joins the outer one unless `useNestedTransactions = true` (savepoints). An inner failure otherwise dooms the whole unit.
- Exposed may rerun a transaction block after a `SQLException`: keep emails, HTTP calls and other side effects outside, and set the attempt limit deliberately.
- DAO relations load lazily and only inside the transaction; use eager loading (`with`, `load`) and map to plain data before returning.
- `like` with user text: escape `%`, `_` and `\`, or use `LikePattern`.
- Hikari: set `isAutoCommit = false` and the isolation level to match Exposed, or they are reset on every transaction.
- Flyway `baselineOnMigrate(true)` silently adopts a non-empty schema with no history. Enable it once, deliberately, not in permanent startup code.
- JSON columns: use the `exposed-json` / `exposed-kotlin-datetime` modules rather than a hand-written column type.
- Offset pagination plus a separate `count` can disagree under concurrent writes; use keyset pagination on a unique order for large tables.
