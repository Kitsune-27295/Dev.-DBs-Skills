---
name: validator-input-parser
description: "Turn untrusted input into proven typed values and clean boundary shapes at trust and context boundaries: size limits, decode once, schema-library parsing, OWASP allowlist syntactic and semantic checks, safe regex, uploads, Host headers, Notification error collection, plus boundary DTOs, pure mappers and Anti-Corruption Layers (ACL) to isolate domain models from wire or foreign semantics. Not for type-level domain invariants (use `defensive-domain-modeling`), error envelopes (use `error-handling-problem-details`), persistence repositories (use `repository-unit-of-work`), BFF shaping (use `bff-pattern`) or contract CI governance (use `arc42-api-contracts-architecture`). Use when designing request, webhook, queue or CLI validation, returning multi-error responses, shaping boundary DTOs, writing mappers, or isolating a legacy or third-party model behind an ACL."
---

# Validator, Input Parser, DTOs, Mappers & Anti-Corruption Layer

One idea: **every byte crossing a trust or context boundary is hostile and foreign until size-limited, decoded once, parsed into a stronger type, checked against an allowlist with collected errors, and translated through an explicit boundary DTO/mapper or ACL so inner domain models stay clean.** Sources and claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode | Focus | Where to go |
|---|---|---|
| **Input validation & parsing** (core) | Trust-boundary pipeline, OWASP allowlists, safe regex, uploads, Host headers, schema libraries, Notification error collection | Follow sections 1–6 below |
| **DTO, mapper & Anti-Corruption Layer** | Per-use-case wire DTOs, pure/total boundary mappers, ACL facade/adapter isolating foreign or legacy semantics | Read [DTO, mapper & ACL](references/mode-dto-mapper-anti-corruption-layer.md) when designing boundary DTOs, writing mappers, or isolating a third-party/legacy system |

Boundaries: type-level modeling (Value Objects, sum types, `Result` pipelines, illegal states unrepresentable) belongs to `defensive-domain-modeling`; this skill owns **edge mechanics and boundary translation**. Error envelope shape is `error-handling-problem-details`; persistence abstraction and transactions are `repository-unit-of-work`; contract CI governance is `arc42-api-contracts-architecture`; BFF response shaping is `bff-pattern`; authorization is `authn-authz-guard`; trust principle is `never-trust-the-client`; broad security review is `security-audit`.

## 1. Where Validation and Translation Live

| Boundary | Examples | Rule |
|---|---|---|
| External entry | HTTP body/query/headers, webhooks, CLI args, uploads | Always parse + validate + map DTO -> command/domain at the adapter edge |
| Internal-but-untrusted | Partner feeds, message queues, stored legacy rows | Treat as external when data crosses a trust or semantic boundary (use ACL if foreign) |
| Client UI | Browser form checks | Convenience only; never a control. Re-validate on the server |
| Domain core | Aggregates, services | Receives parsed domain types; does **not** re-check raw strings or import DTOs |

**Two-phase program shape:** phase 1 = parse/validate/map (failures are expected and collected); phase 2 = execution (few, genuinely exceptional failures). Never act on part of the input before the rest is proven valid. Push proof upward to the edge and return a refined value instead of `void`/`boolean` (see `defensive-domain-modeling` for shotgun parsing and opaque types).

## 2. The Validation Pipeline (in order)

1. **Authenticate/authorize first when cheap** (author judgment, not an OWASP step), so anonymous callers cannot burn parse resources; authorization stays a separate control (a valid ID is not permission).
2. **Limit size** before buffering: max body bytes, max JSON nesting depth, max array length, max string length.
3. **Decode once** per protocol (charset, URL/percent, base64); validate the final representation; never decode again downstream.
4. **Parse structurally** with a maintained parser/schema library; reject or explicitly strip unknown fields; declare required fields explicitly.
5. **Syntactic check:** type, format, length, range, allowed set.
6. **Semantic check:** operation-level consistency (end after start, quantity within stock, cross-field rules).
7. **Collect** every error in a Notification; **reject** with one clear response; never continue with partial data.
8. **Map to a typed, immutable domain object** via a pure mapper at the adapter edge ([mode-dto-mapper-anti-corruption-layer.md](references/mode-dto-mapper-anti-corruption-layer.md)).

## 3. OWASP Rules in Brief

| Rule | Do | Reject |
|---|---|---|
| Allowlist | Define what is valid; drop everything else | Denylists of "bad strings", character-stripping |
| Syntax vs semantics | Both, plus cross-field consistency | Stopping at type checks (`parseInt` proves type, not value) |
| Per-type rules | Enums: exact membership. Numbers/dates: format + range. Strings: length + structure. Objects: allowed/required fields. Arrays: count + every item | Validating only the outer object |
| Free text | Allow broad Unicode, limit length, one encoding | Restricting names to `[A-Za-z]` |
| Regex | Anchored whole-value match, bounded length, non-backtracking engine or timeout; timeout = failure | Unanchored patterns, nested quantifiers, unbounded input |
| Uploads | Treat filename and content-type as untrusted; validate content after decoding | Trusting `Content-Type`; using filename in paths |
| Email | Maintained library for format; ownership via verification mail | Hand-rolled regex as ownership proof |
| Host/forwarded headers | Build absolute URLs from config; allowlist hostnames; trust `X-Forwarded-*` only from your proxy | Reset links built from `Host` header |
| Output & logging | Pair validation with output encoding/parameterized queries; log metadata, escape retained values | Skipping escaping; logging rejected bodies or secrets |

Details and examples: [references/owasp-input-validation-rules.md](references/owasp-input-validation-rules.md).

## 4. Collect Errors: the Notification Pattern

Validation failure on external input is **expected**, not exceptional. Collect all errors in a `Notification` so the caller gets every problem in one round trip; throw only for programmer errors or when re-validating data that should already be clean.

```ts
class Notification { errors: {field: string; code: string; message: string}[] = [];
  add(field: string, code: string, message: string) { this.errors.push({field, code, message}); }
  get hasErrors() { return this.errors.length > 0; } }

function validateBooking(raw: unknown): Notification {
  const n = new Notification(); const b = raw as Record<string, unknown>;
  const seats = b.numberOfSeats;
  if (typeof seats !== "number") n.add("numberOfSeats", "required", "must be a number");
  else if (seats < 1) n.add("numberOfSeats", "min", "must be at least 1");
  if (typeof b.date !== "string") { n.add("date", "required", "missing"); return n; } // guard
  /* parse date, compare with today ... */
  return n;
}
```

Use guard clauses to stop checks that depend on a failed prerequisite. Combine with parsing to return `Result<Parsed, Notification>`. Details: [references/notification-pattern-error-collection.md](references/notification-pattern-error-collection.md).

## 5. Schema Libraries & Boundary Translation

- Prefer the platform's schema validator (JSON Schema, Zod/Valibot, Pydantic, Bean Validation, FluentValidation) and infer static types **from** the schema so type and check cannot drift.
- Configure explicitly: required fields, `additionalProperties: false`, `maxItems`, `maxLength`; bind only whitelisted fields (no mass assignment).
- Map library errors into your Notification/Problem Details shape once in one adapter; never leak library-specific messages.
- **DTOs, mappers & ACL:** use one data-only DTO per use case and direction across real boundaries (never expose ORM/domain entities, and skip ceremony DTOs inside one process); keep mappers pure, explicit, and inside the outer adapter; wrap foreign or legacy semantics in an Anti-Corruption Layer ([mode-dto-mapper-anti-corruption-layer.md](references/mode-dto-mapper-anti-corruption-layer.md)).

## 6. Gotchas & Anti-Patterns

| Smell | Fix |
|---|---|
| `validateX(): void` / `isValid(): boolean` then raw value used | Return the parsed type or `Result<Parsed, Notification>` |
| Validation scattered across service methods (shotgun parsing) | Move to the edge, one parse step |
| Throw on first error | Collect in a Notification |
| Denylist / character-stripping sanitizing, or unbounded regex | Allowlist + output encoding; anchored, length-capped, safe regex |
| Client-only validation or trusting "internal" queue/DB payloads | Re-validate at every trust boundary |
| Exposing ORM/domain entities on the wire, or mapping with I/O | Per-use-case DTOs + pure mappers in the adapter; ACL for foreign models |
| Validation errors with stack traces | Stable codes + field paths via `error-handling-problem-details` |

## Quick Decision Checklist

- [ ] Limits (bytes, depth, length, items) enforced before parsing?
- [ ] Decoded exactly once, validated in its final representation?
- [ ] Allowlist per field; unknown fields rejected or explicitly dropped?
- [ ] Both syntactic and semantic (cross-field) checks, errors collected in one response?
- [ ] Output is a typed domain object mapped via a pure adapter mapper; domain code does no raw-string checks?
- [ ] Regex anchored, length-bounded, timeout/non-backtracking; uploads and `Host` headers untrusted?
- [ ] Server-side validation exists even when the client validates?
- [ ] Boundary DTOs isolate wire shapes from entities, and foreign/legacy models sit behind an ACL?

## Deep references

- [DTO, mapper & Anti-Corruption Layer](references/mode-dto-mapper-anti-corruption-layer.md) — read when designing boundary DTOs, writing pure mappers, or isolating a legacy/third-party model with an ACL.
- [OWASP Input Validation Rules](references/owasp-input-validation-rules.md) — read when writing or reviewing concrete validation rules, regex, uploads, headers, or Unicode.
- [Notification Pattern and Error Collection](references/notification-pattern-error-collection.md) — read when returning multiple errors or refactoring throw-on-first validation.
- [Trigger evals](references/trigger-evals.md) — read when tuning or checking the description.
- [Sources](references/sources.md) — read for sources and unadopted claims.
- [references/anti-corruption-layer.md](references/anti-corruption-layer.md) — read when you need Anti-Corruption Layer (ACL).
- [references/data-transfer-object-and-assembler.md](references/data-transfer-object-and-assembler.md) — read when you need Data Transfer Object and Assembler.
- [references/mapper-pattern.md](references/mapper-pattern.md) — read when you need Mapper Pattern and Translation Code.
- [references/vendor-behind-an-adapter.md](references/vendor-behind-an-adapter.md) — read when you need Vendor Behind an Adapter: Ports and Partial Failure.
