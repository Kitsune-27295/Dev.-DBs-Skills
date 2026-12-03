# Sources: Microservices Architecture (incl. SOA vs microservices)

One section per origin skill.

## Origin: microservices-architecture

Every URL below was fetched and read during the 2026-11-27 rebuild (WebFetch).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Lewis and Fowler, "Microservices", https://martinfowler.com/articles/microservices.html | 200, read 2026-11-27 (dated 2014-03-25) | Nine characteristics, ESB footnote, one-synchronous-call rule of The Guardian, Simian Army, two-pizza size sidebar, SOA sidebar, Tolerant Reader, merge co-changing services, closing caution |
| Fowler, "Microservices Resource Guide", https://martinfowler.com/microservices/ | 200, read 2026-11-27 | Microservice premium, link to Monolith First, behavior-then-data migration with one write copy. It does not list the three prerequisites (the earlier draft credited it wrongly) |
| Fowler, "Microservice Prerequisites", https://martinfowler.com/bliki/MicroservicePrerequisites.html | 200, read 2026-11-27 (dated 2014-08-28) | Rapid provisioning, basic monitoring, rapid application deployment |
| Richardson, "Pattern: Microservice Architecture", https://microservices.io/patterns/microservices.html | 200, read 2026-11-27 | Dark energy and dark matter forces, Assemblage, DORA, Team Topologies, drawbacks, distributed operations |
| Richardson, pattern language index, https://microservices.io/patterns/ | 200, read 2026-11-27 | Pattern categories and names |

### Reading limits

Only page text returned by the fetch tool was read. The Richardson page words CQRS like API composition, which looks like a copy error on the site, so CQRS is not defined from it. No scripts or data files exist in this skill. Tool summaries, not raw pages, were inspected.

### Claims not adopted as fact

- Distributed tracing and log aggregation as prerequisites: Richardson lists them as observability patterns, not Fowler as prerequisites; kept as labeled agent inference.
- Default of a modular monolith: Fowler's Monolith First view is owned by `monolith-architecture`; the default here is agent inference.
- Vendor or author claims of speed or cost gains are not adopted.

## Origin: soa-vs-microservices-architecture

Every URL below was fetched and read during the 2026-11-27 rebuild (WebFetch).

| Source | Retrieved status | What it contributed |
|---|---|---|
| IBM Think, "SOA vs microservices", https://www.ibm.com/think/topics/soa-vs-microservices | 200, read 2026-11-27 | Scope as the core difference, four SOA service roles, reuse versus duplication, ESB single point of failure, shared data, governance, when to pick each. Does not address SOA deployment |
| AWS, "Difference between SOA and microservices", https://aws.amazon.com/compare/the-difference-between-soa-microservices/ | 200, read 2026-11-27 | Dimension comparison (reuse, communication, protocols, data, granularity, deployment, speed, governance), inventory example, SOA limits. No migration section |
| Lewis and Fowler, "Microservices" SOA sidebar, https://martinfowler.com/articles/microservices.html | 200, read 2026-11-27 | SOA means many things; ESB-centric efforts failed; some see microservices as service orientation done right; smart endpoints over ESB |
| Richardson, pattern language index, https://microservices.io/patterns/ | 200, read 2026-11-27 | Names of Strangler Application and Anti-corruption layer |

### Reading limits

Tool summaries of pages were read, not raw HTML. No scripts or data files exist here. The IBM speed claim is a vendor statement and is not adopted as universal.

### Claims not adopted as fact

- Migration steps (untangle shared database first, ESB orchestration into sagas, big-bang avoidance): agent inference; neither IBM nor AWS describes a migration path.
- Specific enterprise examples (mainframe, SAP, Salesforce): illustrations, not source claims.
- "Entity Services" as an SOA role: not in IBM's list; removed.

---

## Merged from `serverless-architecture` (2026-12-03)

# Sources — Serverless Architecture

Every URL below was fetched and read during the 2026-11-27 rebuild (WebFetch).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Roberts, "Serverless Architectures", https://martinfowler.com/articles/serverless.html | 200, read 2026-11-27 except the last 2,865 characters (dated 2018-05-22) | BaaS and FaaS definitions, cold starts, five-minute 2018 duration cap, account-wide concurrency, no-ops rebuttal, drawbacks, testing in the cloud |
| Janakiraman, "Serverless", https://martinfowler.com/bliki/Serverless.html | 200, read 2026-11-27 (dated 2016-06-20) | Client-side control flow, per-request pricing, conceptual overhead, broad stack tests, semantic monitoring |
| AWS Lambda timeout page, https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html | 200, read 2026-11-27 | Current timeout: default 3 s, maximum 1,800 s |
| AWS Serverless Applications Lens, welcome page, https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/welcome.html | 200, read 2026-11-27 | Lens dated 2022-07-14, scope |
| Same lens, failure management, https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/failure-management.html | 200, read 2026-11-27 | DLQ, stream retry controls, partial failures, Step Functions, Express versus Standard |
| Same lens, security pillar, https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/security-pillar.html | 200, read 2026-11-27 | Five security areas, OS patching removed, OWASP still applies |

## Reading limits

Tool summaries of pages were read, not raw HTML. No scripts or data files exist here. The lens pillars on cost, performance and operations were not read.

## Claims not adopted as fact

- Least-privilege IAM per function, idempotent handlers and module-scope client reuse: standard practice stated in the skill as guidance, not confirmed on the pages read.
- Connection exhaustion of relational databases by concurrent functions and RDS Proxy as the fix: reasoning from limits, not read on a page here.
- Steady 24/7 workloads being cheaper on reserved compute: inference, no price data read.

---

## Merged from `actor-model-space-based-architecture` (2026-12-03)

# Sources for the actor-model-space-based-architecture skill

Every URL below was re-fetched on 2026-11-27 with a page-reading tool (summaries, not raw text). Statements are in this pack's own words.

| # | Source | Retrieved status | What the skill takes from it |
|---|---|---|---|
| 1 | https://doc.akka.io/libraries/guide/concepts/akka-actor.html | 200, read | Actors enforce encapsulation without locks; sending a message does not transfer the sender's thread; domain task errors are ordinary replies, internal faults go to supervision; actors form a tree, a parent chooses restart or stop per failure, stopping a parent stops descendants, restarts are invisible to collaborators. No mailbox, backpressure, resume or escalate text. |
| 2 | https://doc.akka.io/libraries/akka-core/current/typed/fault-tolerance.html (added 2026-11-27) | 200, read | Resume, restart, stop (default); no escalate; watch, `ChildFailed`, death pact. |
| 3 | https://doc.akka.io/libraries/akka-core/current/typed/mailboxes.html (added 2026-11-27) | 200, read | Unbounded by default; bounded mailbox options and overflow behavior. |
| 4 | https://learn.microsoft.com/en-us/dotnet/orleans/overview | 200, read (page dated 2026) | Virtual actors, grains, silos, lifecycle, runtime services, version notes for 9.x and 10.0. |
| 5 | https://en.wikipedia.org/wiki/Space-based_architecture | 200, read | Tuple-space definition, Microsoft origin (1997-98), processing unit, three grids, SLA-driven container. No data pump or write-behind. |
| 6 | https://github.com/ahmedhammad97/Software-Architecture-Patterns-Notes | 200, read | Four-part middleware list, central store updated asynchronously, spiky-load fit. No pros and cons. |
| 7 | https://github.com/kbtale/awesome-architecture-patterns | 200, first 100,000 of 261,450 characters read | Units co-locating logic and in-memory partitioned data; data grid products named; no trade-offs. |

## Reading limits
- Summaries came from a fetch tool that answers a prompt over the page, so quotes are paraphrases. The rest of source 7 was not read.
- Akka Typed pages describe the Typed API; classic Akka and Erlang/OTP supervision were not read, so OTP claims are not made.
- The test-kit and in-process test cluster names are product vocabulary; only the Orleans test cluster is on a page read.
- No scripts or data files in this skill; nothing to run.

## Claims not adopted as fact
- Escalate as a supervisor directive (not on the Akka pages read); removed from the skill.
- "Write-behind", "data pump", "at least two replicas", and the old "10k+ concurrent bids" figure: not on any page read; kept only as labeled design judgment or dropped.
- Actors processing exactly one message at a time, and Hewitt as origin: not stated on the pages read. Orleans only says the model dates from the early 1970s.
- Combining actors inside processing units: inference.
- Trade-offs of SBA (memory cost, collisions, testing): inference except where secondary notes cite data collisions; the cited notes are covered by `architecture-decision-trees-tradeoffs`.

## Disagreements worth knowing
Classic Akka has you spawn actors, hold references and build supervision trees; Orleans addresses grains by key and the runtime owns activation, placement and recovery. Both rely on message-only access to state.
