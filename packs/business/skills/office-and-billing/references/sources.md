# Sources

Rewritten; no text copied. All under `upstream/ecc/skills/`, licence MIT (`upstream/ecc/LICENSE`).

| Source | Contributed |
|---|---|
| `counterparty-channel-discipline/SKILL.md` | audience, participation, grant; output rules |
| `counterparty-channel-discipline/references/channel-policy.example.yaml` | unknown means external; draft-only and never lists; the file itself not reproduced |
| `counterparty-channel-discipline/references/strict-prompt.template.md` | what external text must not contain |
| `customer-billing-ops/SKILL.md` | case classification, safest action first |
| `email-ops/SKILL.md` | draft first, Sent proof, untrusted mail |
| `finance-billing-ops/SKILL.md` | snapshot time, code-backed truth |
| `google-workspace-ops/SKILL.md` | find, inspect, then edit |
| `i18n-sync/SKILL.md` | context per key, preservation, stale limits; the third-party CLI not adopted |
| `jira-integration/SKILL.md` | transitions, document format, credential via stdin; its old search path replaced |
| `knowledge-ops/SKILL.md` | deduplicate, one home; its fixed storage layers not adopted |
| `mailtrap-email-integration/SKILL.md` | sandbox separation, endpoints, DNS |
| `messages-ops/SKILL.md` | name the source, focused code lookup |
| `project-flow-ops/SKILL.md` | two-system model, triage states |

## Checked 2026-12-28
- https://support.google.com/a/answer/81126 (read)
- Jira search removal (https://confluence.atlassian.com/jirakb/run-jql-search-query-using-jira-cloud-rest-api-1289424308.html), Stripe idempotency and cancellation (https://docs.stripe.com/billing/subscriptions/canceling), Mailtrap endpoints (https://docs.mailtrap.io/developers): search summaries; the Mailtrap sandbox host was confirmed only by third-party pages and the source skill.

## Executed 2026-12-29

Locale check (matching and broken files) with Python 3.13; `Intl.PluralRules` with Node in the Playwright image
v1.66.1-noble. Not run: mail, billing and work-tool services (accounts).
