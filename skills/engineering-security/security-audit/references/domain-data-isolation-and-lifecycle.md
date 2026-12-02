# Domain: data isolation and lifecycle

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (DATA-ISOLATION-AND-LIFECYCLE.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md). The five-class tenant check is [tenant-isolation-and-rls-checks.md](tenant-isolation-and-rls-checks.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

The target stores multi-tenant or access-controlled data, derives search, index, cache or analytics copies, issues object links, exports or restores records, migrates schemas, or promises deletion, revocation and retention. This domain follows one data item through every copy and state transition. Use the Access control class in [attack-classes-catalog.md](attack-classes-catalog.md) for endpoint-level checks and [domain-cloud-and-deployment.md](domain-cloud-and-deployment.md) for provider-level storage policy. Split large targets by primary storage, cache and search, object or blob storage, analytics and logging, export and backup, deletion and revocation, and migration.

## Core discipline (put in every agent prompt for this domain)

- A tenant or owner field on a record is not isolation. Find the query, key, path, policy or row-level control that enforces it for each read and write path.
- Trace derived copies: sanitized primary data can become unsafe in search, cache, analytics, export, previews, logs, replicas and backups with different ACLs and retention.
- Deletion and revocation are lifecycle contracts: check current, historical, cached, indexed, exported, restored and queued copies within the product's stated boundary.
- A privacy or retention preference is not automatically a vulnerability; require an explicit data-access boundary or deletion or revocation guarantee and an unauthorized reader or later operation.
- `confirmed` for complete source-visible lineage and bounded dummy-tenant tests; `needs_validation` when external storage policy, retention, CDN behavior, replica lag or backup access is unavailable.

## Tenant and object-isolation classes

**Missing tenant or owner enforcement**
A read, update, delete, list, count or bulk query identifies an object without binding it to the authenticated tenant or owner, or trusts body fields to supply that identity. Compare direct lookup, nested relationship, background, admin, import and legacy paths.

**Composite-key and namespace collision**
Cache keys, object paths, database uniqueness, search document ids, temp files or deduplication keys omit tenant or environment, so two principals overwrite or retrieve the same logical key although the application records carry separate owners.

**Policy and query disagreement**
Row-level policy, ORM default scopes, authorization filters and raw or bypass clients apply different predicates. Check joins, aggregates, aliases, views, transactions, `unscoped` or service clients and error paths where context is missing.

**Blob and signed-reference overreach**
Object keys, attachment ids, version ids, shared links or signed URLs permit operations or namespaces beyond the issuer's access, or stay valid after the ACL changes. Bind operation, exact object and version, audience, expiry and tenant.

## Derived-data and disclosure classes

**Search, cache, and index ACL drift**
A primary record's ACL or lifecycle changes without invalidating a searchable, cached, embedded, thumbnail, RSS, preview or index copy. Validate filtering at retrieval time as well as at ingestion and invalidation.

**Analytics, logs, traces, and diagnostics as alternate readers**
Private content or credentials emitted into systems with broader access, longer retention or tenant mixing. Confirm the data class and the realistic reader; field names, public identifiers and operator-only content under intended policy are not enough.

**Enumeration and aggregate oracles**
Counts, filters, ordering, errors, unique constraints, timings, notifications or existence checks disclose protected object or account state. Require a concrete confidential predicate and an observable distinction, not general response variance.

## Export, backup, restore and migration classes

**Export and backup scope expansion**
An export, snapshot, portability package, report or backup includes other tenants, inaccessible object fields, soft-deleted data, secret values or history above the requester's access. Check per-item authorization after selection and authorization to download the final artifact.

**Import and restore authority expansion**
Restore or import bypasses owner, schema, ACL, uniqueness or validation rules, overwrites existing resources, or recreates records in a tenant the requester cannot write. Treat archive contents as untrusted and authorize the resulting operation rather than trusting prior provenance.

**Migration default and ownership confusion**
Old records lack tenant, ACL or lifecycle fields, incompatible ids collide, or partial rollout makes new and old readers apply different defaults. Review backfill, dual read and write, compatibility, rollback and resumed-migration paths.

**Backup and replication boundary drift**
Encryption keys, storage accounts, cross-region replicas, restoration environments or support snapshots have broader identity or tenant scope than primary data. Source confirms only in-repo policy; hosted access and retention are `needs_validation`.

## Deletion, revocation and lifecycle classes

**Soft-delete and tombstone bypass**
Direct lookup, search, relation traversal, object link, background processor or restore ignores the lifecycle predicate and returns or acts on a deleted or revoked record. Check whether soft-deleted identifiers can be re-registered before all references are gone.

**Stale authorization and derived copy use**
Membership removal, ACL update, consent withdrawal, secret revocation or role downgrade does not invalidate sessions, caches, subscriptions, jobs or materialized data that keep authorizing future operations.

**Retention and queued-work overrun**
Deletion completes in primary storage while queued processors, retries, exports, analytics or generated artifacts recreate or retain the data beyond the promised boundary. Look for idempotent deletion and tombstone propagation.

**Restore reintroduces invalid state**
Backup, undo, undelete or replica recovery restores data, credentials, memberships or permissions that current policy no longer allows. Re-authorize restored state and reapply lifecycle changes made after the snapshot.

## Universal moves

- Pick one protected record and draw its primary write, query, cache, index, event, export, backup, deletion and restore paths, marking principal and tenant at every edge.
- Compare two dummy tenants through the same local service methods, then repeat after an ACL change, deletion, account switch and restore. Never real user data.
- Start at bypass clients, background jobs, migrations, global uniqueness and cache keys: these commonly omit the request-scoped identity interactive endpoints carry.

## Validation rules (before reporting any finding here)

1. Name the attacker or lower-trust principal, the protected data or state, the affected owner or tenant, the alternate copy or operation, and the unauthorized disclosure or mutation.
2. Cite both the intended source-of-truth policy and the path that omits or disagrees with it; confirm no other layer enforces the same tenant or lifecycle condition.
3. Use local dummy tenants and non-sensitive fixtures to prove cross-scope access or stale lifecycle behavior; stop at the minimum observable record or operation.
4. If external cache, object storage, replicas, analytics, backup or retention policy is required, classify `needs_validation` and state the owner-observed check.
5. `confirmed` only with complete lineage and concrete boundary impact; `needs_validation` with the exact unresolved storage, ACL, invalidation, retention or restore fact.
