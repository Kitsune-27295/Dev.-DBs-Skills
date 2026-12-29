# Billing

## Diagnose before acting
Show the customer's active and canceled subscriptions, invoices, payments and disputes. Classify:

| Case | Usual remedy |
|---|---|
| Accidental duplicate | cancel the extra, refund that charge only |
| Real multi-seat purchase | keep, explain the billing model |
| Failed or incomplete payment | send the hosted portal or payment update link |
| Cannot cancel | give the cancel path; file the product gap |
| Product failure | refund or credit, apologize, file the defect |

Two subscriptions do not prove a mistake. For annual, team or prorated plans read the contract terms first. A disputed charge follows the dispute process; do not also refund it without checking the provider's rules.

## Act safely (Stripe as example; check current docs)
- Prefer the hosted customer portal to custom account handling.
- Send an idempotency key on every POST, such as a refund, derived from the business event, so a retry cannot pay twice.
- Cancel at period end (`cancel_at_period_end`, deprecated in newer preview API versions in favor of `cancel_at`) is reversible until the period ends; immediate cancel is not.
- After a refund, check the subscription separately; after a cancel, check open invoices.
- State amount, currency, customer and effect before asking for approval.

## Revenue and product truth
- Say live or snapshot, with timestamp. Failed attempts are not revenue; net out refunds and disputes.
- Keep four things apart: revenue fact, customer impact, what the code enforces, recommendation.
- Say "per seat" only after following checkout quantity to the entitlement check.

Close with: customer state, action, money effect, message to send, product gap. Tax and accounting treatment needs a professional.
