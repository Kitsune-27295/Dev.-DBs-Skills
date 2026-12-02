# Attack-class catalog and companion routing (full-audit phase 2)

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (ATTACK-CLASSES.md); attribution in [sources.md](sources.md). Read it when seeding ledger units in a full audit or when a focused review needs a hunting checklist beyond the five SaaS classes in `SKILL.md`. Each class below is self-contained: it is an ordinary block, with no companion-style Core discipline. Validate every candidate with the gate in [full-audit-protocol.md](full-audit-protocol.md); the headings in bold are the exact class names used in ledger block references.

Pick the classes that fit the application type from recon, add application-specific ones, split large codebases per subsystem. Keep validation to source review and bounded local fixtures: no payload chains, no availability tests on live services, no action in shared environments. `confirmed` needs source evidence plus bounded validation of the full boundary and a meaningful result; `needs_validation` names the missing deployment, provider, platform, identity or runtime fact and the safe check that resolves it.

## Which domain file to add

Choose by what recon found, not by dependency names. Each domain file starts with a "read when" line; the target patterns below are the same triggers.

| The target has | Add |
|---|---|
| C, C++, Objective-C, Rust `unsafe`, kernel modules, parsers and decoders, FFI, concurrent runtimes, binary loaders, JITs, firmware | [domain-memory-safety-and-binary.md](domain-memory-safety-and-binary.md) |
| Chatbots, RAG, persistent memory, tool-calling agents, MCP servers or clients, prompt assembly, model-controlled actions | [domain-ai-and-llm.md](domain-ai-and-llm.md) |
| Web apps, APIs, reverse proxies, CDNs, gateways, custom HTTP parsers, sessions, CSRF, JWT, OAuth or OIDC, SAML, MFA, passkeys, account recovery or linking, API keys, mTLS | [domain-web-protocol-and-auth.md](domain-web-protocol-and-auth.md) |
| SPAs, browser extensions, embedded webviews, service workers, browser storage, cross-window messaging, CORS, WebSockets, DOM rendering | [domain-client-side.md](domain-client-side.md) |
| Dependency resolution, generated inputs, CI, release, signing or promotion, updates, plugins or extensions | [domain-supply-chain-and-release.md](domain-supply-chain-and-release.md) |
| IAM, infrastructure as code, containers or Kubernetes, service mesh, serverless or edge, ingress, provider events, runtime config | [domain-cloud-and-deployment.md](domain-cloud-and-deployment.md) |
| gRPC, GraphQL transports, Protobuf, Cap'n Proto, Thrift, custom protocols, queues, brokers, pub/sub, webhooks, streaming RPC | [domain-protocols-rpc-and-messaging.md](domain-protocols-rpc-and-messaging.md) |
| Untrusted work that can consume shared CPU, memory, disk, connections, workers, queues, quotas or operator-owned spend | [domain-resource-exhaustion-and-availability.md](domain-resource-exhaustion-and-availability.md) |
| Multi-tenant stores, caches or search, object links, analytics, export or backup, migration, deletion, retention, restore | [domain-data-isolation-and-lifecycle.md](domain-data-isolation-and-lifecycle.md) |
| Native desktop or mobile apps, deep links, webview bridges, exported components, privileged helpers, local daemons, Unix sockets, XPC, Binder, D-Bus | [domain-desktop-mobile-and-local-ipc.md](domain-desktop-mobile-and-local-ipc.md) |

A path can cross several domains; include each selected block and keep its constraints together. Pair with the five-class review in `SKILL.md` for SaaS targets (see [five-classes-attack-and-detection-patterns.md](five-classes-attack-and-detection-patterns.md)).

## Ordinary classes

**Injection**
Trace untrusted input from entry to a dangerous sink; what is dangerous depends on the application.
- Web apps: SQL, HTML output, shell, template engines, file paths, redirects, deserialization.
- Libraries: any function processing caller data without validation (buffer operations, parsers, format strings).
- CLI tools: shell construction, path handling, environment interpolation.
- Services: query construction, message serialization, log injection, LDAP or XPath.
- Browser JavaScript (DOM XSS, prototype pollution, `postMessage` trust): use [domain-client-side.md](domain-client-side.md).

Go past the direct paths. Look for indirect injection (stored safely, later used in a dangerous context by other code), injection through field names, keys, headers and metadata rather than values, and injection into secondary systems (logs, caches, search indexes, analytics).

**Access control**
Verify that a caller cannot act outside its authority, and that the check is the right permission, on the right resource, by the right mechanism.
- Is there a path to the same state change that checks a different, weaker permission?
- Can a request-body field override what the permission system meant to restrict?
- Which endpoints gate on authentication but forget authorization?
- Does one resource have several access paths with inconsistent checks?
- Do bulk, batch, export and import enforce per-item permissions?

For complex access models, split auth bypass and authorization logic into separate agents.

**Resource and file handling**
- Path traversal, including symlinks, encoded sequences and null bytes.
- SSRF, including redirects, DNS rebinding and URL-parser differentials.
- Unsafe deserialization, archive extraction (zip slip), temp-file handling.
- Memory safety where applicable (overflows, use-after-free, integer overflow).
- TOCTOU races between check and use on files.

**Cryptography and secrets**
- Weak randomness for tokens, keys, nonces.
- Hardcoded secrets, and secrets in logs, errors, URLs or client-visible responses.
- Broken key derivation, missing HMAC verification, nonce reuse.
- Timing side channels on secret comparison.
- Primitive misuse (ECB, unauthenticated encryption, static IVs).
- What happens when a crypto operation fails: does the error path fall back to no crypto?

**Business logic**
Scanners cannot find these; hunt by hand per major workflow.
- State machine: skip steps, go backwards, reach an invalid state, replay a completed flow, partial failure (if step 2 of 3 fails, is step 1 rolled back?).
- Races with business impact: double-spend, double-approve, lost updates on non-atomic check-then-act.
- Numeric manipulation: negative, zero, overflow, precision loss, string-to-number coercion.
- Access boundary: not "does a check exist" but "is it the right check for this rule"; can input to one operation bypass a restriction enforced on a different operation with the same effect?
- Implicit trust: storage, config, other components or plugins assumed safe because "we validated on the way in"; what if another path wrote it?
- Time: expiry, scheduling, rate windows, clock skew, exact boundary moments, timezone differences between components.
- Defaults and fallbacks: posture when config is missing, a flag is off, a dependency is down, mid-migration.

**Feature abuse and data leakage**
Legitimate features used for unintended purposes; bugs in the design, not only in code.
- Export or backup as exfiltration: data above the requester's access, other users' data, deleted, draft or private content, pruned revision history.
- Import or restore as injection: overwriting data, bypassing validation, writing into collections the user cannot write, ignoring the UI's permission model.
- Search, filter, sort as oracle: existence of inaccessible content, probing hidden statuses or fields, ordering by a hidden field.
- Enumeration through side effects: differing errors, timings, sizes or status codes for "missing" versus "no access"; user enumeration through reset, invite and registration.
- Preview, draft, staging leakage: preview tokens scoped to one item or broader, drafts found through search, RSS, sitemaps or listings, cache headers that make a CDN serve private content.
- Notification or webhook URL as SSRF: validated against internal networks, including after a redirect.

**Chained vulnerabilities and trust boundaries**
Individually allowed behavior becomes a vulnerability when another component relies on a stronger guarantee.
- Multi-step: map what a low-privilege principal may read, write, invoke and retain; connect only concrete outputs to later trust decisions; confirm each prerequisite.
- Cross-component gaps: compare what A guarantees with what B assumes (truncation, coercion, normalization, tenant scope, plugin access).
- Second-order use: a field name becomes a JSON path, a slug a file path, escaped text enters raw rendering, a stored string becomes a URL, regex, template or policy expression.
- Capability growth: token, API-key, plugin, OAuth, MCP or AI scope broadens after delegation, refresh, caching, role change or composition; name the operation the resulting principal should not have.
- Timing and ordering: setup, migration, soft-delete, revoke or cache expiry, check or use, validate or consume windows; confirm stale state is really accepted.
- Rollback and recovery: undelete, restore, revision rollback and cancellation must re-apply current ownership, validation and authorization.

**Wildcard**
No category is given; find vulnerabilities outside the classes already assigned, with the same boundary and validation bar. Read code that looks boring or disconnected, and incomplete, experimental, compatibility and fallback features. Prompts:
- What is the strangest code, and what if it is abused? Which features feel half-finished or bolted on (least reviewed)?
- What can the API do that the front end never does? Any hidden or undocumented endpoints, parameters, headers (check route registration, middleware, config)?
- What happens when features not designed together are mixed (localization plus preview plus caching, import plus plugins plus webhooks, OAuth plus impersonation plus API keys)?
- Git history: reverted security fixes, commented-out auth checks, committed-then-removed secrets.
- Which valid-account actions affect other users, shared integrity, availability or operator-owned cost; which operations are irreversible or need elevated confirmation (bind authorization and approval to the final principal, action, resource)?
- What does the code assume about the environment (local database, accurate clock, trustworthy DNS, case-sensitive filesystem)?
- What do the tests not cover? Compare edge cases with tests against those without.

Pursue anomalies until the invariant is settled. If a comment explains why something is safe, verify the explanation; read closely anything named `temp`, `hack` or `legacy`.

**Obvious things**
The literal, thorough pass for basics everyone assumes someone else checked; report each result, but trace the full path before calling anything a finding.
- Hardcoded passwords, keys, tokens (grep `password`, `secret`, `apikey`, `token`, `Bearer`, `-----BEGIN`, default passwords).
- TODO, FIXME, HACK or XXX comments about security (`TODO: add auth`, `HACK: skip permission check`).
- Debug or dev mode gating: enabled in production by variable, query parameter or header? Test, example or seed credentials that work in production?
- Unprotected `/debug`, `/admin`, `/test`, `/status`, `/health`, `/metrics`, `/env`, `/.env`, `/config`.
- `.env`, `.env.local`, `credentials.json`, `*.pem`, `*.key` committed; does `.gitignore` cover secrets, uploads and local config?
- Unpinned dependencies; known CVEs in lockfiles.
- `eval`, `exec`, `child_process`, `Function()`, `vm.runInContext`, dynamic `import()` with dynamic input.
- CORS `*` or permissive, `Access-Control-Allow-Credentials` combined with a wildcard origin.
- Cookies missing `HttpOnly`, `Secure`, `SameSite` (check whether the cookie holds sensitive data and whether JS must read it by design).
- Open redirects through `redirect`, `return`, `next`, `url`, `goto`, `continue`.
- TLS not enforced, HTTP-only endpoints.
- Production errors with stack traces, internal paths or SQL (check the field is ever populated with sensitive data).

A flag is not a finding: trace the impact first.
