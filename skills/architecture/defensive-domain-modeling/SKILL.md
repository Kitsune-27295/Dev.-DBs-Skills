---
name: defensive-domain-modeling
description: "Model the domain core so invalid states cannot exist: parse raw data into stronger types once, build immutable Value Objects (equality by value, Money with minor units and conserving allocation), replace flag soup with unions and state-per-type, move invariants to the owning object (Tell Don't Ask, Law of Demeter) and flatten nesting with guard clauses. Fixes primitive obsession, shotgun parsing, train-wreck getter chains and records of flags and optionals. Not for request validation at the edge (validator-input-parser), the HTTP error contract or Result/Railway composition (error-handling-problem-details), database constraints (database-audit) or CQS/CQRS (cqrs-pattern). Use when designing or refactoring domain code for type-safe invariants, replacing primitive obsession, designing Money, Range or Address types, adding equals or hashCode, or splitting isVerified-plus-optional-fields records into per-state types."
---

# Defensive Domain Modeling, Value Objects & Type-Safe Flows

One idea: enforce domain invariants **once at the boundary** by parsing untrusted inputs into small immutable Value Objects and sum types where illegal states cannot exist, co-locating invariants with behavior (**Tell, Don't Ask**, **Law of Demeter**), and shaping types so forbidden combinations cannot be constructed. For store/read separation across services see `cqrs-pattern`; SQL-level constraints `database-audit`; module and SSOT boundaries `solid-principles`. Sources and claims: [references/sources.md](references/sources.md).

## Use-case table

| Task or symptom | Go to |
|---|---|
| `validateX(): void` then `!` assertions downstream | Section 1, [parse mechanics](references/parse-dont-validate-mechanics.md) |
| Record with `isX` plus fields valid only when `isX` | Section 2 (unions), [states as types](references/states-as-types.md) |
| Primitive obsession, equality, immutability, Range or Address type | Section 3, [Value Object mechanics](references/value-object-mechanics.md) |
| Money, invoice split off by a cent, currencies | Section 3 Money, [money allocation](references/money-allocation-and-rounding.md) |
| Getter chains, callers mutating the owner from outside | Section 4, [Tell Don't Ask / Demeter / CQS](references/tell-dont-ask-demeter-cqs-guards.md) |
| Deep nesting, many fallible steps | Section 5 and the pointer to `error-handling-problem-details` |

---

## 1. Parse, Don't Validate (eliminate shotgun parsing)

From Alexis King:

| Approach | Signature and behavior | Hidden cost |
|---|---|---|
| **Validate** | `validateEmail(raw: string): void` or `isValid(raw): boolean` | Checks run, then **throws away the proof**: callers still hold a raw `string`, forcing repeated checks downstream (*shotgun parsing*) or risky assumptions |
| **Parse** | `parseEmail(raw: string): Result<EmailAddress, EmailError>` | Turns weak data into a **stronger domain type** carrying proof that invariants hold downstream |

1. **Push parsing upward** to the edges (request DTOs, CLI args, webhooks, file reads, DB deserializers) so internal functions take parsed types (`NonEmptyArray<T>`, `PositiveMoney`, `VerifiedEmail`) and are **total** (no defensive `throw` for impossible nulls).
2. **Avoid boolean blindness:** do not check `items.length === 0` then index `items[0]` in helpers; parse into a type that preserves the refined case.
3. **Never write `validateFoo(): void` when a refined return type is possible.**

## 2. Make illegal states unrepresentable (unions, state-per-type)

From Scott Wlaschin (phrase credited to Yaron Minsky).
- **Smell:** `{ email: string; isVerified: boolean; verifiedAt?: Date; token?: string }` allows `{ isVerified: true, verifiedAt: undefined }`.
- **Fix:**
  ```typescript
  type CustomerEmail =
    | { kind: "unverified"; email: EmailAddress; verificationToken: Token }
    | { kind: "verified"; email: EmailAddress; verifiedAt: Instant };
  ```
- Worked rule from the article: "email OR postal address (or both)" is neither required-both nor optional-both; enumerate `EmailOnly | PostOnly | EmailAndPost`. Enumerate valid cases first; each case carries exactly its data.
- Prefer **state-per-type** (`UnverifiedEmail`, `VerifiedEmail`) over flag plus nullable fields when states carry different data or permit different operations. Transitions take the old type and return the new one; exhaustive matching turns a rule change into a compile-time break (a feature). Never unwrap optionals with unsafe accessors.
- **Single-case wrappers** (`CustomerId`, `EmailAddress`, `CurrencyCode`) stop `charge(userId, orderId)` swapping two strings (common practice, not shown by the Wlaschin page).
- **Legacy or dirty records (own advice):** model a state such as `LegacyMalformedEmail` at the repository boundary instead of crashing or loosening the invariant.
- Deep union explosion signals a missing sub-model or state machine (`state-machine-workflow-engine`); unions need a discriminator on the wire (`arc42-api-contracts-architecture`); languages without sum types use sealed hierarchies or private constructors with named factories.

## 3. Value Objects and Money

| Rule | Mechanics | Violation symptom |
|---|---|---|
| **Equality by value** | equal properties mean equal; implement `equals/hashCode` or structural equality | `includes`/`Set`/map lookups fail for "same" data |
| **Immutable** | no setters; operations return a new instance | aliasing: changing a shared date changes someone else's |
| **Side-effect-free** | methods compute and return; no argument mutation or I/O | hidden state, order-dependent tests |
| **Self-validating** | constructor or factory enforces invariants | invalid instances flow through the domain |
| **Small, concept-sized, no identity** | phone number, money, quantity, date range; never a surrogate ID in equality | a "value object" that is a DTO in disguise |

Value vs reference is contextual (an address is a value for invoicing, an entity for mapping); the J2EE "value object" (a DTO) is a different thing. **Wrap a primitive** when it has rules, can be confused with another of the same type, has meaningless operations (adding two IDs) or repeats the same validation; skip for throwaway locals and rule-free values (`kiss-yagni-aha`).

**Money** (floating point is wrong; two problems, currency and rounding):
1. Store an integer amount in minor units (or a decimal) plus a currency code, never a bare float.
2. `add`/`subtract` demand the same currency and fail otherwise, never silently coerce.
3. Multiplication by a rate takes an explicit rounding mode and rounds once at a defined point.
4. Allocation conserves the total (distribute remainder cents deterministically).
5. Scale comes from the currency (JPY 0, EUR 2, KWD 3).
6. Cross-currency comparison is undefined; conversion needs a rate and date from outside the type.

The catalog page is only an overview; allocation and minor-unit details are background knowledge or own synthesis. Full rules text: [value objects, Money and state-shaped types](references/value-objects-money-and-states-rules.md).

## 4. Tell, Don't Ask, Law of Demeter, CQS, guard clauses

| Principle | Core rule | Boundary / exception |
|---|---|---|
| **Tell, Don't Ask** (Fowler, a stepping stone) | co-locate invariants and transitions with the data (`order.cancel(reason)`, not `if (order.status === "paid") {...}` outside) | do not become a "Getter Eradicator": reading properties for views, reports, logs, DTOs is normal; forbid querying state only to decide and mutate the owner from outside |
| **Law of Demeter** (Lieberherr and Holland) | a method sends messages only to its own class, arguments, immediate parts and objects it creates; avoid train wrecks (`customer.getWallet().getBank().withdraw(amt)`) | fluency exception (common reading, unverified here): `.map().filter()`, builders, navigating immutable Value Objects or DTOs is fine |

- **CQS:** queries return without changing observable state, commands change state and return nothing (Fowler: "whenever I can"; stack `pop` is an exception). Method-level rule and CQRS ladder: `cqrs-pattern`.
- **Guard clauses** (*Replace Nested Conditional with Guard Clauses*): check failure preconditions at the top and return early (`if (!order.isPayable()) return err("ALREADY_PAID");`), leaving a flat happy path.

## 5. Railway-Oriented Programming (pointer)

Multi-step fallible use cases model a two-track railway (`Ok`/`Err`) instead of ad-hoc `try/catch` and silent `null`. The adapters (`bind`, `map`, `tee`, `tryCatch`, `doubleMap`, `plus`), the TypeScript sketch and error accumulation across independent field parsers are owned by `error-handling-problem-details` (its `references/railway-result-composition.md`). Scoping rule (the ROP page warns "don't take it to extremes"): use it for sequential workflows and boundary pipelines; do NOT wrap every tiny pure helper in `Result` (pure steps stay `A -> B` and lift with `map`).

## Refactoring smells this skill fixes

1. `validateX(): boolean/void` plus `!` downstream: replace with `parseX(): Result<StrongType, DomainError>` at the entrypoint.
2. Repeated `if (status === "a" && flagB && date != null)` across modules: union plus Value Objects.
3. Callers computing totals or transitions via `obj.setX(obj.getY()...)`: move logic onto the owner or use pure Value Object methods.
4. Chains `a.getB().getC().updateD()`: one intention-revealing method on `a`.
5. Nested `try { if { if {...} } }`: guard clauses and `Result` chaining.
6. Float arithmetic on amounts, `round()` sprinkled around, an invoice split by dividing and rounding each share.
7. `equals` missing or reference-compared in sets/maps/tests; setters on money, dates, ranges; same regex-validated primitive in several layers; two nullable fields where "exactly one" or "at least one" is required.

## Limits

Types hold only in memory, so pair them with database constraints, and avoid ceremony from tiny types. Trade-offs: section 6 of the rules reference below.

## Quick Decision Checklist

- [ ] Untrusted input parsed into a stronger type at the edge, not validated and discarded?
- [ ] Could a union or state-per-type replace this flag combination; are all legal combinations enumerated?
- [ ] Ids, emails, money wrapped in self-validating immutable Value Objects with value equality, no mutating operation?
- [ ] Money: integer minor units plus currency, explicit rounding, conserving allocation?
- [ ] Database or API constraints back every invariant where data enters?
- [ ] Owning object enforces its transitions instead of callers chaining getters; queries side-effect free?
- [ ] Result pipelines only for fallible workflows, with field errors accumulated (see `error-handling-problem-details`)?

## Deep references

- [Parse, Don't Validate: mechanics and limits](references/parse-dont-validate-mechanics.md): read for head/NonEmpty reasoning, two-phase design, the author's caveats.
- [Tell-Don't-Ask, Law of Demeter, CQS and guard clauses: source detail](references/tell-dont-ask-demeter-cqs-guards.md): read for what each source says, including Fowler's caveats.
- [Value objects, Money and state-shaped types: rules](references/value-objects-money-and-states-rules.md): read for the full original rules and detection heuristics.
- [Value Object mechanics](references/value-object-mechanics.md): read when writing equality/immutability, deciding value vs entity, or building a Range type.
- [Money, allocation and rounding](references/money-allocation-and-rounding.md): read when implementing or reviewing monetary arithmetic, tax/discount splits or multi-currency code.
- [States as types](references/states-as-types.md): read when a record has flags/optionals, or a rule says "A or B or both".
- [Trigger evals](references/trigger-evals.md): read when tuning the description.
- [Sources](references/sources.md): read for fetch statuses, reading limits, claims not adopted.
