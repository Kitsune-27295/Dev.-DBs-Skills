# Area 2: Backup that comes back

A backup you have never restored is a hope, not a backup. The lesson's example is the 2017 GitLab database outage, where, by its own postmortem, "the process of both finding and using backups failed completely"; only a snapshot about six hours old, taken for another purpose, saved the data. Sources: [sources.md](sources.md).

## 1. Steps

1. **Inventory what exists today:** the provider's backups or your own, how often they run, where they are stored and **how far back in time** they can return. Done when each fact is written down or marked unknown.
2. **Daily backup script** (`pg_dump -Fc`, the custom format only `pg_restore` reads; a plain `.sql` dump restores with `psql`; or the equivalent of the engine in use). The copy goes **outside the server** that holds the database, with the main tables' row counts stored next to it, and the retention rule keeps the last **7 daily** and **4 weekly** copies (the lesson's rule, not a standard). A logical dump is the simple case; PostgreSQL's own page says it is generally not the right tool for regular production backups beyond simple cases and points to continuous archiving, so name that option when a day of loss is too much.
3. **Restore test:** restore the most recent copy into a **separate database** (`pg_restore -d` for a custom or directory archive) and check that the tables exist and that the **row count** of the main tables matches the counts stored with the dump. Done when the test prints a pass or a named difference.
4. **Runbook for the bad day:** a short step-by-step with how to restore, how long it took in the drill and what you lose (everything since the last copy).

## 2. Rules

- The restore always targets a separate database, **never production**. Beware `pg_restore --create`: it restores into the database name stored in the archive, and with `--clean` it drops that name first, so the script must refuse to run against the production server or name.
- No database password inside the script: use an environment variable or the provider's secret store.
- Run the restore test on a schedule, not once; a backup can silently stop working. Monitor the job and alert on failure.
- Check that the dump tool is not older than the server: `pg_dump` refuses to dump a server newer than itself (the version mismatch was part of GitLab's failure).
- Show the plan before creating files. The agent writes the script; the owner schedules it. The agent itself runs nothing against production.
- A managed database's own backups still need step 3: ask what its restore actually does and try it.

Who gets to say yes to a destructive command and what the recoverability card shows: `principle-make-operations-idempotent`.
