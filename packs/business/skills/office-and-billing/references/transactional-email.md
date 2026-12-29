# Transactional email from an application

## Environments
Non-production never reaches real inboxes: use a sandbox with its own token, and fail closed when the environment is unknown (default to sandbox, not production). With Mailtrap (check current docs): production `POST https://send.api.mailtrap.io/api/send`, sandbox `POST https://sandbox.api.mailtrap.io/api/send/<inbox_id>`, `Authorization: Bearer <token>`; promotional bulk uses a separate stream.

## Domain and deliverability
Publish SPF, DKIM and DMARC and align the From domain before real sending. Gmail's rules for senders of 5,000 or more messages a day also require one-click unsubscribe on marketing and subscribed mail (`List-Unsubscribe` plus `List-Unsubscribe-Post: List-Unsubscribe=One-Click`), a visible link, and a spam rate below 0.30% (checked 2026-12-28). DNS changes and the first real send need approval.

## Reliability
- API acceptance is not delivery; consume bounce and complaint events and suppress those addresses.
- A timeout may have sent. Store an outbox row keyed by the business event, retry a bounded number of times with backoff, and do not retry permanent 4xx errors.
- Escape user data in HTML and reject line breaks in subject and addresses.
- Log message ID, template, status and time; not tokens, bodies or reset links.
