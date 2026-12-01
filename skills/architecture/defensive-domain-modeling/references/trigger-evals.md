# Trigger Evals: defensive-domain-modeling

> **Scored run, 2026-12-01 (single blind pass).** A haiku-class router saw only the 112 name+description lines and the anonymized prompts of all 15 merged skills. Should-trigger passed 8/8; should-not-trigger passed 5/5 (a pass means the skill was, or was not, among the up to 3 skills chosen). Labels were derived from each case's `Expected` text; a few cases are mislabeled near-misses or sit between two skills, so read misses against the case, not as defects by default. One run per prompt, no train/validation split yet.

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
