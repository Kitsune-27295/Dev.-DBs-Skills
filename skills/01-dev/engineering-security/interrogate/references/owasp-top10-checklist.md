# OWASP Top 10:2025 delta checklist

Read when a review or audit must be reported against the OWASP Top 10, or when you want a quick pass for the categories `security-attack-classes.md` treats only in passing. Procedure and admissibility rules stay in `security-audit-method.md`; a hit here is a lead until its source trace is complete. Category names follow the public OWASP Top 10:2025 (see `fundamentals-sources.md`); the wording below is this pack's own.

## Coverage map

| OWASP 2025 | Already in `interrogate` | This file adds |
|---|---|---|
| A01 Broken Access Control | `security-attack-classes.md` sections 2 and 3 (access control, data isolation, object ids) | nothing |
| A02 Security Misconfiguration | scattered flags ("obvious and odd", cloud row) | section A02 |
| A03 Software Supply Chain Failures | supply chain and release row | nothing |
| A04 Cryptographic Failures | one line in cross-cutting classes | section A04 |
| A05 Injection | cross-cutting injection class | nothing |
| A06 Insecure Design | threat modeling, business logic | section A06 |
| A07 Authentication Failures | web protocol and authentication row | nothing |
| A08 Software or Data Integrity Failures | release attestation, webhook signature | section A08 |
| A09 Security Logging and Alerting Failures | nothing | section A09 |
| A10 Mishandling of Exceptional Conditions | "failure paths deny" | section A10 |

Four categories are covered in full, five in part and one not at all; use the rows marked "nothing" from the existing files, not from here.

## A02 Security misconfiguration

- **Look for:** defaults left on (sample users, open admin consoles, verbose error pages), a hardened setting present in one environment file and absent in a sibling, permissive cross-origin or storage policy, features enabled that nothing uses, a framework debug mode reachable in a release build.
- **Read-only check:** render the final configuration per environment and diff production against the base; search for debug and sample switches; list every listening port and exposed route in the manifests.

## A04 Cryptographic failures

- **Look for:** sensitive data stored or sent in clear (tokens in URLs, logs or local storage), passwords hashed with a fast general-purpose digest, home-made primitives, fixed or reused initialization values and keys, randomness from a non-secure generator for secrets, certificate checks switched off, keys in the repository.
- **Read-only check:** list every place a secret, token or personal field is created, stored, transmitted and logged; for each, name the algorithm and the key source; grep for verification-off flags and for weak-digest and non-secure-random calls on secret paths.

## A06 Insecure design

- **Look for:** a flaw no line fix removes: a trust boundary missing from the design, a workflow whose steps can be skipped or replayed, a limit (quantity, rate, spend) enforced only on the client, a recovery path that is weaker than login, a feature with no abuse case written down.
- **Read-only check:** write the abuse case for the riskiest flow (who, what they control, what they must not reach) and find where the design enforces it; if only the UI does, the finding is the design, not a bug.

## A08 Software or data integrity failures

- **Look for:** objects deserialized from an untrusted source into a type the sender picks, updates, plugins or scripts fetched and run without a signature or pinned digest, a build step that pulls mutable references, a CI job that trusts artifacts from a lower-trust job, client-held state (cookies, hidden fields) accepted as authoritative without a server-side signature.
- **Read-only check:** list each place the program loads code or structured data from outside its own build; for each, find the line that verifies origin and integrity before use.

## A09 Security logging and alerting failures

- **Look for:** no record of sign-ins, denials, privilege changes and high-value actions; records without actor, time or target; user input written to a log unescaped (forged or split entries); secrets or personal data in logs; logs only on the local disk of a disposable host; no alert path, so a recorded attack is never read.
- **Read-only check:** pick three security-relevant events and trace each to the log line that records it and the rule or person that would notice it; search log calls for tokens, passwords and raw request bodies.

## A10 Mishandling of exceptional conditions

- **Look for:** a failed check that lets the request continue, an error swallowed and treated as success, a partial transaction left committed, a resource not released on the error path, an error message that exposes internals, a catch-all that hides a security exception, unhandled null, timeout or malformed-input states at a trust boundary.
- **Read-only check:** for each authorization, validation or verification call, read the failure branch and confirm it denies and cleans up; feed one malformed and one empty input through the boundary and compare the outcome with the intent.

## Reporting

Report by OWASP id only as a label on a finding that meets the finding definition in `security-audit-method.md` (principal, input, control, boundary, resource, result). A missing log or header alone is a hardening note, not a finding. Say which categories were not read.
