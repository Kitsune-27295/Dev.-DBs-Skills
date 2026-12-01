# Trigger Evals: solid-principles

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 14/16 (train 8/10, validation 6/6); should-not-trigger 5/5 (train 3/3, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 (paper test against the descriptions; not run on a host). Near-misses between the merged modes added 2026-12-01.

## Should trigger: overview, Liskov, Interface Segregation, pure core
1. "Review this PR: every service got an `IFoo` with exactly one implementation. Is that SOLID?"
2. "Does my `ReadOnlyList` subclass break Liskov because `add` throws?"
3. "How do I split the pricing logic from the file reading so I can test it without mocks?"

## Should trigger: Single Responsibility and cohesion
1. "OrderService is touched by billing, shipping and compliance tickets every week. Should I split it?"
2. "A teammate says SRP means each class has one method. Is that right?"
3. "Two packages change together in almost every commit; merge them?" (CCP)

## Should trigger: Open-Closed and Strategy
1. "Every new shipping carrier means editing the same if/elif in checkout. How do I stop that?"
2. "Should this be a Strategy class or just a function parameter?"
3. "Our core imports every vendor SDK; how do I let vendors plug in without core edits?" (then `microkernel-plugin-architecture` for the whole-system shape)

## Should trigger: Dependency Inversion, DI, Composition Root
1. "OrderService calls `new SmtpMailer()` inside; how do I fix it?"
2. "Should this class take its repo in the constructor or through a setter?"
3. "We call `container.resolve(...)` from handlers. Is that OK?"

## Near misses between the merged modes (all stay in this skill)
1. "This class has a growing switch on payment type and also writes to the DB and sends email. Which principle do I fix first?" -> `solid-principles` (SRP block first, then OCP)
2. "I added an interface for the new payment provider; who should construct the concrete class?" -> `solid-principles` (OCP seam, then DIP and Composition Root)
3. "Is a one-implementation interface around pure code worth it, or is it ceremony?" -> `solid-principles` (no-ceremony rule)

## Near misses (other skills)
1. "These two validators look identical; should I merge them or keep both?" -> `ssot-and-dry`
2. "I have three near-copies of a helper and a boolean flag keeps growing; extract or not?" -> `kiss-yagni-aha`
3. "Reorganize the folders into feature packages instead of controllers/services/repos." -> `package-by-feature-component`
4. "The same limit is repeated in code, docs and schema." -> `ssot-and-dry`
5. "Should the domain layer import the ORM? Lay out the layers." -> `clean-architecture` or `hexagonal-architecture`
6. "Do we need an interface for this single class?" -> either `solid-principles` (no-ceremony test) or `kiss-yagni-aha`
