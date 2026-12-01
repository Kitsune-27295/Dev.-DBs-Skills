# Sources - api-design

## Origin
Idea from an internal ficha of a third-party skill collection (MIT-licensed source; ficha ECC-skills-S00, entry "api-design"), rewritten in the maintainer's own words. No third-party text, lists or examples were copied. Status code and method semantics follow general HTTP knowledge; no external URL was fetched for this skill.

## Licence
Source collection MIT, no restriction on ideas. This skill's text is original.

## Admission: neighbour coverage measurement (drop rule: 60% or more means do not create)
The ticket's six behaviours were checked against `arc42-api-contracts-architecture`, `api-gateway-reverse-proxy`, `parallel-change-expand-contract`, `error-handling-problem-details` and `rate-limiter-throttler` by reading their bodies and searching the pack for pagination, naming and status-code content.

| Behaviour | Covered by a neighbour? |
|---|---|
| 1 Resource names, verbs, status code per case | No. Gateway covers only `502/503/504`; error taxonomy lists codes only per error class, not naming or success codes |
| 2 Pagination and filters contract | No at API level. Only keyset paging on the database side (`database-audit`) |
| 3 Uniform error shape | Yes, `error-handling-problem-details` |
| 4 Versioning and deprecation | Mostly, `parallel-change-expand-contract` (rollout; not a version-scheme choice) |
| 5 Documented rate limits | Yes, `rate-limiter-throttler` |
| 6 Findings list with fixes | No |

Result: 3 of 6 behaviours covered (about 50%), the three open ones are exactly the ones this skill owns. Below 60%, so the skill is created and the covered three are links. Not a scored per-token measurement.

## Baseline gaps (what an agent without the skill does)
Analytical baseline from the three admission requests; no scored with/without run has been executed yet.
1. "Review the endpoints of this service": the agent comments on style in prose, mixes in error format and security, and gives no consistent rule list or fix per finding.
2. "How do I paginate and filter this listing?": the agent suggests offset/limit by default and no maximum page size, tie-breaker or unknown-filter rule.
3. "How do I version without breaking clients?": the agent proposes `/v2` paths and stops; it skips the expand/contract rollout and deprecation announcement.
Gaps: no fixed rule set, no stable collection contract, no status code table, no findings output.

## Claims not adopted
- A required version mechanism (path versus header): left to the team, stated once.
- HATEOAS or hypermedia requirements: not part of the practical review.
- Framework-specific advice from the source: removed.

## Reading limits
Neighbour skill bodies read in this pack; the pack was searched by keyword, which can miss indirect mentions.
