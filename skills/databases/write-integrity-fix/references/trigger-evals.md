# Trigger evals: write-integrity-fix

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 10/10 (train 6/6, validation 4/4); should-not-trigger 4/5 (train 3/3, validation 1/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 (merged 2026-12-01). Manual cases; scored run below.

## Should trigger

1. "Checkout creates the order, then decrements stock; if stock fails we keep an order with no items. Fix it." Expected: `write-integrity-fix` (block A).
2. "A money transfer debits one account and credits another in two calls. Make it all or nothing." Expected: `write-integrity-fix` (block A).
3. "Signup writes users, profiles and settings; sometimes only the user row exists." Expected: `write-integrity-fix` (block A).
4. "We sometimes sell more tickets than seats; two buyers get the last seat." Expected: `write-integrity-fix` (block B).
5. "A coupon with one use was redeemed twice when users double-clicked at the same moment." Expected: `write-integrity-fix` (block B).
6. "Should I add a Redis lock around the stock decrement?" Expected: `write-integrity-fix` (block B).
7. "Our payment webhook sometimes runs twice and customers get two welcome emails." Expected: `write-integrity-fix` (block C).
8. "How do I make my POST /orders endpoint safe if the client retries after a timeout?" Expected: `write-integrity-fix` (block C).
9. "Audit our Stripe webhook handler: signature check, duplicates, retries." Expected: `write-integrity-fix` (block C).
10. "The webhook grants credits and writes an invoice; a retry after a crash gives double credits or a credit with no invoice." Expected: `write-integrity-fix`, blocks A + C (+ B for the concurrent duplicate).

## Near-miss (should not trigger)

1. "Order service and payment service must stay consistent; design the compensation flow." Expected: `saga-transactional-outbox-pattern`.
2. "Design a distributed lock service with leader election across regions." Expected: `background-worker-job-scheduler` or an architecture skill, not this one.
3. "Design reliable event publishing between services with an outbox and saga." Expected: `saga-transactional-outbox-pattern`.
4. "Which index should I add to speed up this slow orders query?" Expected: `database-audit`.
5. Between modes (route inside the skill, not away): "two requests hit the stock decrement together" is block B even if a transaction is mentioned; "the same webhook id arrives twice a minute apart" is block C, not B (no limited resource); "crash after INSERT order, before INSERT items" is block A, not B (single request).
