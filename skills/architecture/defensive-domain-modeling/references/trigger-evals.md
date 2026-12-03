# Trigger Evals: defensive-domain-modeling

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 8/8 (train 5/5, validation 3/3); should-not-trigger 5/5 (train 3/3, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 (near-misses between the two modes added at merge)

## Should trigger: defensive modeling, parsing, Tell Don't Ask
1. "Our Order class has isPaid, paidAt and receiptId all optional and bugs keep appearing. Redesign it so bad combinations cannot exist."
2. "Callers do order.getCustomer().getWallet().withdraw(x). How should I restructure this?"
3. "Refactor validateEmail(): void plus non-null assertions into something where the compiler carries the proof."

## Should trigger: Value Objects, Money, state-shaped types
1. "Our invoice split divides by 3 and rounds each share, and the total is off by a cent."
2. "This `User` has `isVerified`, `verifiedAt?` and `token?`; can the type prevent bad combinations?"
3. "Make `DateRange` immutable with proper equality so it works in a Set."

## Near misses between the two modes (both stay here)
1. "Wrap our ids and emails in types and make sure they are parsed at the edge, not just validated." -> `defensive-domain-modeling` (parse section, then value-object reference)
2. "Is a phone number a value object, and where should its validation live?" -> `defensive-domain-modeling`

## Near misses (other skills)
1. "Add allowlist and size-limit validation to our webhook endpoint." -> `validator-input-parser`
2. "Return RFC 9457 problem details for domain errors." -> `error-handling-problem-details`
3. "Make the DB reject negative amounts and null currencies." -> `database-audit`
4. "Model the order lifecycle with guards and transitions." -> `state-machine-workflow-engine`
5. "Chain fallible steps with bind/map and a Result type." -> `error-handling-problem-details`

---

## Merged from `ddd-domain-heuristics-debiasing` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27

Should trigger `ddd-domain-heuristics-debiasing`:
1. "We have eight modules. Which are core and which should we buy instead of build?"
2. "Do we really need aggregates and repositories for this admin CRUD module?"
3. "Before we approve this microservice split, run a bias check on the decision."

Near misses (expected skill):
1. "Write the ADR file with status, context and consequences." -> `adr-architecture`
2. "Model Order as an aggregate that protects its invariants." -> `defensive-domain-modeling`
3. "Design the event store and snapshots for this aggregate." -> `event-sourcing-pattern`
