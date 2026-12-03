---
name: defensive-domain-modeling
description: "Model domains strategically and defensively so invalid states cannot exist: parse raw data into stronger types once, build immutable Value Objects (value equality, Money with minor units and conserving allocation), replace flag soup with unions and state-per-type, enforce invariants on owners (Tell Don't Ask, Law of Demeter, guard clauses), plus strategic DDD heuristics and debiasing (Khononov Core/Supporting/Generic classification, Core Domain Charts, five-step Debiasing Decisions Checklist). Not for edge request validation (use validator-input-parser), HTTP error contracts or Railway composition (use error-handling-problem-details), database constraints (use database-audit), or CQRS read/write splits (use event-driven-architecture). Use when designing type-safe invariants, Value Objects, Money, state-per-type unions, classifying subdomains on a Core Domain Chart, or debiasing architecture decisions."
---

# Defensive Domain Modeling, Value Objects & Strategic DDD Heuristics

One idea: invest rich domain modeling where competitive differentiation lives (Core Domains, checked against cognitive bias) and enforce invariants **once at the boundary** by parsing untrusted inputs into small immutable Value Objects and sum types where illegal states cannot exist, co-locating invariants with behavior (**Tell, Don't Ask**, **Law of Demeter**). For CQRS/store separation see `event-driven-architecture`; SQL constraints `database-audit`; module/SSOT boundaries `solid-principles`. Sources and claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **Parse, Don't Validate** — `validateX(): void` then `!` assertions downstream | Section 1 & [parse mechanics](references/parse-dont-validate-mechanics.md) | Eliminating shotgun parsing and boolean blindness at boundaries |
| **Illegal States Unrepresentable** — record with `isX` + optional fields | Section 2 & [states as types](references/states-as-types.md) | Replacing flag soup with discriminated unions or state-per-type |
| **Value Objects & Money** — primitive obsession, equality, Range/Address, cent rounding | Section 3, [VO mechanics](references/value-object-mechanics.md), [money allocation](references/money-allocation-and-rounding.md) | Building immutable Value Objects or monetary arithmetic/splits |
| **Behavioral Encapsulation** — getter chains, callers mutating owner, deep nesting | Section 4 & [TDA/Demeter/CQS](references/tell-dont-ask-demeter-cqs-guards.md) | Moving invariants onto owners and flattening conditionals with guard clauses |
| **Strategic DDD Heuristics & Debiasing** — Core Domain Charts, Khononov DDD-to-DDD, 5-step Debiasing Checklist | [references/mode-ddd-domain-heuristics-debiasing.md](references/mode-ddd-domain-heuristics-debiasing.md) | Deciding where tactical DDD earns its keep, plotting differentiation vs complexity, or debiasing a design/ADR decision |

## Mode synthesis (strategic DDD & debiasing)

- **DDD Domain Heuristics & Architectural Debiasing:** Separates strategic value (Ubiquitous Language, Bounded Contexts, Core Domain Charts plotting differentiation vs complexity) from tactical implementation patterns (Transaction Script -> Active Record -> Domain Model -> Event-Sourced), and runs a 5-step team Debiasing Decisions Checklist before locking in designs; see [references/mode-ddd-domain-heuristics-debiasing.md](references/mode-ddd-domain-heuristics-debiasing.md).

## 1. Parse, Don't Validate (eliminate shotgun parsing)

From Alexis King:

| Approach | Signature and behavior | Hidden cost |
|---|---|---|
| **Validate** | `validateEmail(raw: string): void` or `isValid(raw): boolean` | Checks run, then **throws away the proof**: callers still hold a raw `string`, forcing repeated checks (*shotgun parsing*) or risky assumptions |
| **Parse** | `parseEmail(raw: string): Result<EmailAddress, EmailError>` | Turns weak data into a **stronger domain type** carrying proof that invariants hold downstream |

1. **Push parsing upward** to the edges (request DTOs, CLI args, webhooks, file reads, DB deserializers) so internal functions take parsed types (`NonEmptyArray<T>`, `PositiveMoney`, `VerifiedEmail`) and are **total**.
2. **Avoid boolean blindness:** do not check `items.length === 0` then index `items[0]` in helpers; parse into a refined type.
3. **Never write `validateFoo(): void` when a refined return type is possible.**

## 2. Make illegal states unrepresentable (unions, state-per-type)

From Scott Wlaschin (phrase credited to Yaron Minsky):
- **Smell:** `{ email: string; isVerified: boolean; verifiedAt?: Date; token?: string }` allows `{ isVerified: true, verifiedAt: undefined }`.
- **Fix:**
  ```typescript
  type CustomerEmail =
    | { kind: "unverified"; email: EmailAddress; verificationToken: Token }
    | { kind: "verified"; email: EmailAddress; verifiedAt: Instant };
  ```
- Enumerate valid combinations explicitly (e.g., `EmailOnly | PostOnly | EmailAndPost` for "email or postal or both").
- Prefer **state-per-type** (`UnverifiedEmail`, `VerifiedEmail`) when states carry different data or permit different operations; transitions take the old type and return the new one so exhaustive matching catches rule changes at compile time.
- **Single-case wrappers** (`CustomerId`, `EmailAddress`, `CurrencyCode`) prevent swapping positional primitives (`charge(userId, orderId)`).
- **Legacy/dirty records:** model an explicit `LegacyMalformedEmail` state at the repository boundary instead of loosening the invariant.
- Deep union explosion signals a missing sub-model or state machine (`background-worker-job-scheduler`); unions need a wire discriminator (`arc42-api-contracts-architecture`).

## 3. Value Objects and Money

| Rule | Mechanics | Violation symptom |
|---|---|---|
| **Equality by value** | equal properties mean equal; implement `equals/hashCode` or structural equality | `includes`/`Set`/map lookups fail for "same" data |
| **Immutable** | no setters; operations return a new instance | aliasing: changing a shared date mutates another owner |
| **Side-effect-free** | methods compute and return; no argument mutation or I/O | hidden state, order-dependent tests |
| **Self-validating** | constructor or factory enforces invariants | invalid instances flow through the domain |
| **Small, concept-sized, no identity** | phone, money, quantity, date range; never a surrogate ID in equality | a "value object" that is a DTO in disguise |

**Wrap a primitive** when it has rules, can be confused with another of the same type, has meaningless operations (adding IDs), or repeats validation; skip for throwaway locals and rule-free values (`kiss-yagni-aha`).

**Money** (never bare floating point):
1. Store integer minor units (or decimal) plus currency code.
2. `add`/`subtract` require the same currency and fail otherwise.
3. Rate multiplication takes an explicit rounding mode and rounds once at a defined point.
4. Allocation conserves the total (distribute remainder cents deterministically).
5. Scale comes from the currency (JPY 0, EUR 2, KWD 3); cross-currency conversion requires an explicit rate and date.

## 4. Tell, Don't Ask, Law of Demeter, CQS, guard clauses

| Principle | Core rule | Boundary / exception |
|---|---|---|
| **Tell, Don't Ask** | co-locate invariants and transitions with the data (`order.cancel(reason)`, not `if (order.status === "paid") {...}` outside) | reading properties for views, reports, logs, or DTOs is normal; forbid querying state only to decide and mutate the owner from outside |
| **Law of Demeter** | send messages only to own class, arguments, immediate parts, and created objects; avoid train wrecks (`a.getB().getC().withdraw()`) | fluency chains (`.map().filter()`), builders, and navigating immutable Value Objects or DTOs are fine |

- **CQS:** queries return without changing observable state; commands change state and return nothing (full CQRS ladder: `event-driven-architecture`).
- **Guard clauses:** check failure preconditions at the top and return early, leaving a flat happy path.
- **Railway-Oriented Programming:** for multi-step fallible workflows (`Ok`/`Err`, `bind`/`map`, error accumulation), see `error-handling-problem-details` (`references/railway-result-composition.md`); do not wrap tiny pure helpers in `Result`.

## Mistakes to catch

1. `validateX(): boolean/void` plus `!` downstream -> replace with `parseX(): Result<StrongType, DomainError>` at entry.
2. Repeated `if (status === "a" && flagB && date != null)` -> discriminated union + Value Objects.
3. Callers computing transitions via `obj.setX(obj.getY()...)` or `a.getB().getC().updateD()` -> move behavior onto owner.
4. Float arithmetic on money or invoice splits that lose/create cents.
5. Missing value equality (`equals`/`hashCode`) or mutable setters on Value Objects.
6. Applying heavy tactical DDD aggregates to Generic/Supporting subdomains instead of starting with Transaction Script / Active Record.

Types hold only in memory — pair them with database constraints (`database-audit`) and avoid ceremony from tiny types.

## Quick Decision Checklist

- [ ] Is untrusted input parsed into a stronger type at the edge, not validated and discarded?
- [ ] Could a union or state-per-type replace flag + optional field combinations?
- [ ] Are IDs, emails, and money wrapped in self-validating immutable Value Objects with value equality?
- [ ] Does Money use integer minor units + currency, explicit rounding, and conserving allocation?
- [ ] Do database or API constraints back every invariant where data enters?
- [ ] Does the owning object enforce its transitions instead of callers chaining getters?
- [ ] Is tactical DDD effort matched to Core Domain differentiation, and was the decision checked for bias?

## Deep references

- [Mode: DDD Domain Heuristics & Architectural Debiasing](references/mode-ddd-domain-heuristics-debiasing.md) — read when classifying Core/Supporting/Generic subdomains, drawing Core Domain Charts, choosing implementation patterns, or running the 5-step Debiasing Decisions Checklist.
- [Parse, Don't Validate: mechanics and limits](references/parse-dont-validate-mechanics.md) — read for head/NonEmpty reasoning, two-phase design, and author caveats.
- [Tell-Don't-Ask, Law of Demeter, CQS and guard clauses](references/tell-dont-ask-demeter-cqs-guards.md) — read for source detail and Fowler's caveats.
- [Value objects, Money and state-shaped types: rules](references/value-objects-money-and-states-rules.md) — read for the full original rules and detection heuristics.
- [Value Object mechanics](references/value-object-mechanics.md) — read when writing equality/immutability, deciding value vs entity, or building a Range type.
- [Money, allocation and rounding](references/money-allocation-and-rounding.md) — read when implementing monetary arithmetic, tax/discount splits, or multi-currency code.
- [States as types](references/states-as-types.md) — read when a record has flags/optionals or a rule says "A or B or both".
- [Trigger evals](references/trigger-evals.md) — read when tuning the description.
- [Sources](references/sources.md) — read for fetch statuses, reading limits, and claims not adopted.
- [references/debiasing-checklist-in-depth.md](references/debiasing-checklist-in-depth.md) — read when you need Debiasing Decisions Toolkit in Depth.
- [references/subdomains-and-implementation-patterns.md](references/subdomains-and-implementation-patterns.md) — read when you need Decoupled DDD: Subdomain Roles and Implementation Patterns.
