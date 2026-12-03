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

---

## Merged from `api-gateway-reverse-proxy` (2026-12-03)

# Sources — API Gateway & Reverse Proxy

Every URL below was checked during skill authoring (2026-11-27; the first draft was dated 2026-11-23).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://httpwg.org/specs/rfc9110.html | 200 OK (curl, 2026-11-27, ~915 KB HTML; converted to text and searched for each cited clause) | 3.7 intermediaries, 7.4 misdirected requests, 7.6.1 Connection, 7.6.2 Max-Forwards, 7.6.3 Via, 9.2.2 idempotent methods and the proxy retry rule, 9.3.6 CONNECT, 15.5.20 and 15.6.3-15.6.5 status codes, Retry-After grammar. Confirmed absent: 429, Forwarded, X-Forwarded-* |
| https://www.rfc-editor.org/rfc/rfc7239.txt | 200 OK (curl, 2026-11-27) (added 2026-11-27) | `Forwarded` header definition and its trust warning |
| https://www.rfc-editor.org/rfc/rfc6585.txt | 200 OK (curl, 2026-11-27) (added 2026-11-27) | 429 Too Many Requests belongs to RFC 6585 |
| https://microservices.io/patterns/apigateway.html | 200 OK (WebFetch, 2026-11-27) | Benefits and drawbacks (extra component and hop), reactive implementation note; forces and the BFF variation live in `bff-pattern` |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading | 200 OK (WebFetch, 2026-11-27); ms.date 2026-09-23 | Offloaded capabilities, considerations (bypass, identity, TLS re-encryption, forwarded headers, operations), when not to use, Azure mapping |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-aggregation | 200 OK (WebFetch, 2026-11-27); ms.date 2026-06-02 | Chattiness problem, considerations (timeouts, partial data, cache failover), API Management example, when not to use |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing | 200 OK (WebFetch, 2026-11-27) (added 2026-11-27) | "One or two services" caution cited in section 6 |

## Reading limits

- RFC 9110 was searched by clause, not read end to end. CONNECT (9.3.6) was re-read in full; the Upgrade (7.8) row in the reference comes from the earlier read and only the 101-must-include-Upgrade statement was re-confirmed.
- Microsoft and Richardson pages were read through a summarizing fetch tool; wording is paraphrase.

## Claims not adopted as fact

- "Do not route internal service-to-service traffic through the gateway; a mesh or direct calls fit better": no source read; removed.
- That interception proxies should be avoided: the RFC only says they differ from client-chosen proxies and can violate HTTP semantics; the advice is own design.
- "Overwrite forwarded-client headers at the first trusted hop": own design, consistent with the RFC 7239 and Microsoft warnings, not stated by either.

---

## Merged from `router-front-controller-routing` (2026-12-03)

# Sources — Router: HTTP, Message & UI Routing

Every URL below was checked during skill authoring (2026-11-27; the first draft was dated 2026-11-23).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://martinfowler.com/eaaCatalog/frontController.html | 200 OK (WebFetch, 2026-11-27) | Definition, single handler, decorators, dispatch to commands; points to PoEAA chapter 14. No code, no drawbacks, no Page Controller comparison |
| https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageRoutingIntro.html | 200 OK (WebFetch, 2026-11-27) | Router taxonomy, consumed/published/stateful table, Dynamic Router, composed routers, router versus filter trade-off |
| https://www.enterpriseintegrationpatterns.com/patterns/messaging/ContentBasedRouter.html | 200 OK (WebFetch, 2026-11-27) | Problem, solution, rules-engine evolution, Apache Camel `choice()` example, related-pattern list |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing | 200 OK (WebFetch, 2026-11-27); ms.date 2022-08-29, updated 2026-11-19 | Three scenarios, Layer-7 routing, considerations, when not to use, global versus regional, Nginx example |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading | 200 OK (WebFetch, 2026-11-27) (added 2026-11-27) | Not-suitable case: routing rules that couple backend changes to gateway changes |
| https://developer.mozilla.org/en-us/docs/Web/API/History_API/Working_with_the_History_API | 200 OK (WebFetch, 2026-11-27) | pushState and replaceState arguments, popstate, initial-entry state, creatures example |

## Reading limits

- All pages were read through a summarizing fetch tool; wording in the references is paraphrase.
- The MDN guide does not say how `state` is serialized, whether `pushState` ever fires `popstate`, or anything about scroll restoration or the Navigation API.

## Claims not adopted as fact

- Named frameworks (ASP.NET Core endpoint routing, Spring `DispatcherServlet`, Express, Rails) implementing Front Controller: no framework page was read; removed.
- RabbitMQ direct exchanges implementing filter-per-subscriber with binding keys: not on the EIP pages read; removed.
- That a server must return the app shell for deep links, stateful routers needing timeouts, and a router growing into a god object: own inference, labeled as such in the text.

---

## Merged from `middleware-interceptor-chain` (2026-12-03)

# Sources — Middleware & Interceptor Chain

Every URL below was re-checked during the 2026-11-27 rebuild (earlier pass: 2026-11-23).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://refactoring.guru/design-patterns/chain-of-responsibility | 200 OK (WebFetch, 2026-11-27) | Intent, implementation steps, Decorator comparison, pros and cons |
| https://www.enterpriseintegrationpatterns.com/patterns/messaging/Filter.html | 200 OK (WebFetch, 2026-11-27) | Message Filter as a single-output router, RabbitMQ example, related patterns; discards mentioned only as "discarded" |
| https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageFilter.html | 404 on 2026-11-23 (wrong slug); not re-fetched | Nothing |
| https://learn.microsoft.com/en-us/aspnet/core/fundamentals/middleware/ | 200 OK (WebFetch, 2026-11-27; default moniker .NET 11, page dated 2026-08, updated 2026-11) | Run/Use/Map/MapWhen/UseWhen, HasStarted rule, recommended order, built-in order table, authentication does not short-circuit |

## Reading limits

Large page read through a saved copy with targeted searches, not every moniker block. No code was run.

## Claims not adopted as fact

- "Inject per-request services through the invoke method, not a singleton's constructor": not found on the page, removed.
- Discard handling and stateful filters for Message Filter: our reasoning, not the page's.
- Corrected 2026-11-27: the "Dead Letter Channel" relation was not on the EIP page; the page lists Event-Driven Consumer and Message Router instead.

---

## Merged from `rate-limiter-throttler` (2026-12-03)

# Sources — Rate Limiter & Throttler

Every URL below was re-checked during the 2026-11-27 rebuild (earlier pass: 2026-11-23).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling | 200 OK (WebFetch, 2026-11-27); page dated 2026-05-29 | Control-loop framing, five strategies, algorithm table, counters, proactive shedding, 429 vs 503, propagation, cheap rejection, edge vs app layers |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/rate-limiting-pattern | 200 OK (WebFetch, 2026-11-27); page dated 2026-06-08 | Client-side pacing, 30,000-sends example, 20 ops per 200 ms, lease partitions (500 req/s into 20x25; 8x100 example), when not to use |
| https://stripe.com/blog/rate-limiters | 200 OK (WebFetch, 2026-11-27); Paul Tarjan, 2017-03-30 | Four limiters, token bucket on Redis, fail open, kill switches, dark launches, 12,000 concurrency-limiter triggers and 100 shedder rejections in the month described |

## Reading limits

The linked Stripe implementation gist was not read. Stripe figures are from 2017 and illustrate, not recommend. Code sketches are our own and were not run.

## Claims not adopted as fact

- Corrected 2026-11-27: the shedding order "test, then GETs, then POSTs, critical last" is not ranked in the article (only test-mode first is stated); the 20% reserve is a hypothetical, not a Stripe production figure; "rejected millions" and "prevented outages in other months" were not confirmed and were removed.
- The `RateLimit-*` header shape: ecosystem convention, not read from these sources.
- Fixed-window "about double rate" at the boundary: our inference.
- Central token bucket as a simpler alternative to leasing: our inference.
