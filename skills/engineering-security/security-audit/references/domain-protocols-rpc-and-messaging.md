# Domain: protocols, RPC and messaging

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (PROTOCOLS-RPC-AND-MESSAGING.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

The target uses gRPC, GraphQL transports, Cap'n Proto, Thrift, Protobuf, custom binary protocols, streaming RPC, webhooks, brokers, queues, pub/sub or event buses. This file covers peer identity, logical message interpretation, routing, replay, ordering and delivery semantics. Use [domain-memory-safety-and-binary.md](domain-memory-safety-and-binary.md) for parser memory safety, [domain-web-protocol-and-auth.md](domain-web-protocol-and-auth.md) for HTTP framing and [domain-resource-exhaustion-and-availability.md](domain-resource-exhaustion-and-availability.md) for availability impact. Split large systems by producer and consumer pair, external or internal peer role, synchronous RPC, streaming and asynchronous message path.

## Core discipline (put in every agent prompt for this domain)

- "Internal" is not authentication: name the peer identity at every hop and show how it becomes the application principal used for authorization.
- Schema validation proves message shape, not provenance, resource authority, ordering or safe values; follow decoded fields to policy and side effects.
- Broker guarantees and application guarantees differ: write down retry, ordering, acknowledgement, deduplication and transaction behavior before judging state changes.
- Parser disagreement needs two concrete consumers, schema versions or wire representations and one security-relevant divergent value.
- `confirmed` for source-complete paths plus bounded local producer and consumer tests; `needs_validation` for broker ACLs, mesh identity, topic attachment or compatibility behavior outside the repository.

## Framing, schema and interpretation classes

**Message boundary and canonicalization disagreement**
Components disagree on length, compression, duplicate fields, unknown fields, encoding, numeric width, normalization or envelope and body precedence. Compare generated and custom parsers, gateways, language bindings and version converters, and confirm which principal, resource or operation differs after decoding.

**Union, enum, and default confusion**
Unknown variants, missing discriminators, zero values, default privileges or compatibility mappings reach code that assumes a validated case. Review exhaustive dispatch, default branches and how old consumers read newly added fields.

**Envelope and payload identity mismatch**
Authorization uses trusted-looking routing or envelope metadata while the handler acts on a conflicting tenant, account, subject, object or sender in the body. Identify the authoritative source and make sure clients cannot override it.

## RPC identity and authorization classes

**Interceptor and method-path inconsistency**
An authn or authz interceptor covers unary methods but not streams, reflection, health, gateway-transcoded paths, compatibility services or individual stream messages. Compare every registration and route to the same operation.

**Peer identity to application-principal confusion**
mTLS, workload identity, bearer metadata, forwarded identity or broker credentials authenticate a channel, but a caller-controlled field selects the user or tenant. Channel identity and claimed principal must be bound by deterministic policy.

**Per-item and streaming authorization gaps**
A stream, subscription, batch or bulk message is authorized once, then later items name different resources or continue after role, membership or token revocation. Re-check wherever scope can change and bind subscriptions to their original principal.

**Callback and reply-correlation confusion**
Predictable, reused or cross-tenant correlation ids let a response, webhook, cancellation or acknowledgment satisfy another caller's pending operation. Bind each outstanding request to authenticated peer, tenant, operation and lifecycle.

## Broker and queue isolation classes

**Topic, routing-key, and subscription scope gaps**
A publisher or subscriber can select another tenant's topic, wildcard, consumer group, partition, reply queue or dead-letter route. Check broker-enforced ACLs where visible and application-side namespace construction; tenant text inside a payload is not isolation.

**Dead-letter, retry, and diagnostic disclosure**
Messages routed to dead-letter queues, error topics, tracing or operator views hold secrets or cross-tenant payloads readable by a lower-trust consumer. Review policy and redaction on the failure path, not just normal delivery.

**Untrusted producer treated as control plane**
A message body can declare itself an admin event, provider callback, replication record or migration instruction without an independently authenticated producer and event type. Verify signatures and source, account and audience binding before privileged handling.

## Replay, ordering and transaction classes

**Duplicate delivery and idempotency gaps**
Retries or redelivery repeat a side effect because deduplication is absent, happens after mutation, or uses a key that collides across tenants or operations. Confirm the broker's delivery model and the non-idempotent side effect.

**Out-of-order and stale message acceptance**
Older state, revoked membership, canceled work or pre-step-up authorization arrives after newer state and overwrites it. Review sequence and version checks, tombstones, partition changes and restore or replay workflows.

**Acknowledgment/commit ordering defects**
Acknowledgment before durable commit loses security-relevant work; commit before an unreliable acknowledgment duplicates a mutation. Evaluate transactional outbox and inbox behavior and failure recovery.

**Partial multi-consumer transitions**
Several consumers jointly implement one authorization or business transition, but retries and partial failure leave only a subset committed. Identify invariants that must become durable atomically or compensate with current authorization.

## Universal moves

- Draw producer, broker or transport, gateway, consumer and storage for each message family; at each hop record the authenticated peer, authoritative tenant and resource fields, validation and side effect.
- Feed the same small fixture to every in-repo schema version or language binding; test duplicate, missing, unknown, boundary, replayed and reordered messages without producing load.
- Compare normal, retry, dead-letter, replay, migration, reflection, stream and gateway-transcoded routes: security policy must survive transport changes.

## Validation rules (before reporting any finding here)

1. Name the realistic producer or peer, the accepted message, the authenticated channel identity, the affected principal or resource and the unauthorized mutation or disclosure.
2. Disagreement claims: cite both parsers or consumers and the divergent decoded value; safe rejection by either side prevents confirmation.
3. Replay or order claims: establish the real delivery guarantees and reproduce the invariant failure with a bounded local or in-memory transport.
4. Authorization and isolation: verify every interceptor, broker ACL, gateway and consumer layer visible in source; external attachments make it `needs_validation`.
5. `confirmed` only with the complete message lifecycle and an observed meaningful result; `needs_validation` with the exact broker, service identity, route or delivery fact required.
