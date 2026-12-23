# Security attack classes and domain checklists

Read when you hunt for vulnerabilities in code you were asked to audit or review: pick the domains whose signals appear in the target, then walk the cross-cutting classes. Procedure and admissibility rules are in `security-audit-method.md`. Ideas restated from the MIT-licensed `cloudflare/security-audit-skill` (read 2026-12-10, see `NOTICE.md`); the lists below are this pack's own wording and are prompts for reading, not a complete taxonomy.

## Contents
- 1. How to select domains
- 2. Cross-cutting classes
- 3. Domain checklists
- 4. Validation rules for every domain

## 1. How to select domains

Choose a domain only when the repository shows its signals (imports, file types, config keys, directory names); one repository usually has two or three. Give each reviewer only the domains that apply to its files and name them in the brief. Every domain ends in the same two outcomes: `confirmed` (source trace plus a bounded local check) or `needs_validation` (the one missing outside fact and the safe check that settles it).

## 2. Cross-cutting classes

- **Injection:** every sink (query, shell, template, URL, path, header, log), indirect and second-order paths, and names or keys that reach an interpreter.
- **Access control:** a sibling path that skips the check, a body field that overrides identity, bulk and export paths that skip per-item checks, a route by object id with no ownership check (sequential ids make it trivial), and a permission gate in the UI (`isAdmin`, `canEdit`) with no matching check on the server endpoint.
- **Resource and file handling:** path escapes, archive and symlink handling, uploads served as active content.
- **Crypto and secrets:** weak or reused material, and failure-fallback (what happens when verification errors).
- **Business logic:** state machines, races, numerics, entitlement and downgrade paths, fallback postures.
- **Feature abuse:** export, import, search and preview as oracles, webhooks as SSRF.
- **Chained trust:** values a "trusted" hop sets (forwarded headers, internal calls, queue messages) that a lower-trust party can influence.
- **Absent and uneven controls (the most reusable class):** first write down the controls the entry point **must** have, then find the line that applies each. Then compare it with its siblings; check that one security option reaches every path; list every route to the same effect; check state that outlives a request; check pre-auth limits; compare values a peer sends with local state; check setup and migration paths; check helpers built for trusted input; compare the form used at check time with the form used at use time (the authorizer and the router reading one field differently); and check that failure paths **deny**.
- **Obvious and odd:** hardcoded secrets, debug endpoints, permissive CORS, cookie flags, redirects, and half-finished or untested code. A flag is not a finding: trace the impact.

## 3. Domain checklists

| Domain | Signals | Questions to ask |
|---|---|---|
| **AI and LLM features** | model SDKs, tool-call, MCP, embeddings, prompt files | Does untrusted retrieved or remembered content reach another principal's context with capability? Do tool handlers re-authorize requester and resource, or run as a broad service identity? Does an approval bind the exact action, arguments and target? Do tool arguments reach SQL, shell, URL or file sinks, and do schema and dispatcher disagree? Does output reach an HTML, Markdown or command sink? Is workspace-supplied agent config run before trust? |
| **Client side** | DOM sinks, postMessage, local storage, service workers, framework templates | Cross-site scripting (XSS): is there a controllable source and an executing sink (raw-HTML properties such as `innerHTML`, `dangerouslySetInnerHTML` or `v-html`, `eval` or `new Function`, Markdown rendered without a sanitizer, `javascript:` URLs, unsanitized HTML emails and uploads)? Does a message handler check exact origin and source? Does storage or a service worker keep personalized data after logout or account switch? Credentialed CORS reflection, cross-site leaks, clickjacking on state-changing actions. |
| **Cloud and deployment** | IAM, Kubernetes, Helm, Terraform, Dockerfiles, edge config, presigned URLs | Can the workload identity act beyond its role on a target chosen by lower-trust input? Do trust policies bind account, audience and repository claims? What is the final rendered config per environment? Is the origin reachable around the edge, are admin or debug planes exposed, does a preview hostname bypass edge-set headers? Do signed URLs bind principal, operation, object and expiry? |
| **Data isolation and lifecycle** | tenant or organization ids, export, backup, restore, delete, retention | Does every read, update or delete by id check that the object belongs to the caller or the caller's tenant (insecure direct object reference, IDOR), on every route handler rather than a sample? Is the tenant enforced by the query, key or policy (row-level policies, view owners, middleware) on every path (background jobs, listing, search, export, aggregates, admin, import), not just a field? Do caches, search indexes, exports and logs drift from permission changes? Can cache, lock or idempotency keys collide across tenants? Do restore and import exceed the requester's scope or revive revoked state? Do delete, revoke and downgrade leave live copies? Do pagination cursors bind principal and filter? |
| **Desktop, mobile, local IPC** | manifests, plists, IPC handlers, deep links, webviews, privileged helpers | Who is the realistic local attacker, and is the peer authenticated by OS identity rather than a claimed name or path? Does a navigated webview reach an over-broad native bridge? Do exported components and deep links validate caller and arguments? Does a helper or updater act as a confused deputy or have install-path and time-of-check problems? |
| **Memory safety and binaries** | unsafe blocks, raw pointers, FFI, C and C++ sources | Are bounds and lifetimes re-derived from worst-case input? Integer overflow, truncation, signedness. Use-after-free, type confusion, races. Pointer, length and ownership mismatches across FFI. Library search-order trust and missing signature binding. |
| **Protocols, RPC, messaging** | gRPC, protobuf, queues, webhooks, GraphQL | Does each hop map the peer identity to the application principal ("internal" is not authentication)? Do interceptors cover every method, per-item and streaming call? Do two parsers disagree on the same bytes? Topic scope, replay, idempotency, ordering and acknowledge-before-commit. Webhook signature over the exact bytes; field-level GraphQL authorization; version downgrade. |
| **Resource exhaustion** | regex, parsers, decompression, quotas, retries, timeouts | Is there an input-to-cost path with no effective bound that harms another user or the operator's spend? Superlinear patterns, decompression bombs, amplification, unbounded buffers, work after cancel, pre-auth work imbalance, quota scope and reset gaps, a reachable fatal error, retry storms, one poison record blocking a queue. |
| **Supply chain and release** | workflows, package manifests, publish and signing steps | Does contributor-controlled code run in a workflow with secrets or write tokens (trigger, checked-out ref, approvals)? Namespace or registry confusion, unpinned inputs, a lockfile not enforced at install. Expression and environment-file injection. Do released artifacts differ from reviewed source, does an attestation bind the subject? Update rollback, plugin trust expansion, secrets in image layers or source maps. |
| **Web protocol and authentication** | sessions, cookies, OAuth, tokens, SAML, CSRF, MFA, login, API keys | Do two components read one request differently (smuggling, cache keys, path normalization)? Does every credential check all its bindings (issuer, audience, client, session, expiry, single use)? For human-verification challenges (CAPTCHA/Turnstile), does the server enforce verification unconditionally on every auth, reset, and API alias route, reject empty/null values, bind tokens to action/session, invalidate tokens after one use, and apply IP/account rate-limiting independently of the challenge? Is authorization missing on some routes or are public-path allow-lists too loose? CSRF, session fixation and invalidation, callback and state binding, MFA downgrade and step-up bypass, account-linking collisions, reset flows, trust of host and forwarded headers. |

### Two contracts to walk line by line

**Outbound request** (any URL a lower-trust party influences): every redirect hop is checked again; the socket connects to the address that was checked, not to a second name lookup; private, loopback and shared ranges are refused in every spelling, including IPv6 forms that carry an IPv4 address; environment proxies are ignored.

**Archive reader:** only compression methods whose declared size bounds the output are accepted; entry count, total size and ratio are limited; the byte budget counts every read, since one member can be referenced many times; member names cannot leave the target folder.

## 4. Validation rules for every domain

1. Trace from the attacker-controlled entry to the sink and name every file and line.
2. Name the control that should stop it and show why it does not.
3. State the concrete result (what the attacker gains, against whom) and the conditions (authentication level, role, user interaction, configuration, network path, data state, timing, a third-party dependency).
4. When a deciding fact is outside the source, use `needs_validation` with that fact; never fill the gap by assumption.
5. Treat configuration that one tenant writes as input from that party: do not drop a candidate because "configuration controls it" when it reaches another tenant or the operator.
