# Sources for the clean-architecture skill

Every URL below was re-fetched on 2026-11-27 with a page-reading tool (summaries, not raw text). Statements are in this pack's own words.

| # | Source | Retrieved status | What the skill takes from it |
|---|---|---|---|
| 1 | https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html | 200, read | Five properties, four circles, the Dependency Rule, control versus dependency direction via an output port and DIP, simple data across boundaries (entities and rows must not cross), circle count is schematic. |
| 2 | https://softengbook.org/articles/clean-architecture | 200, read | Goals (reusability, cohesion, technology independence, testability), layers with a university example, stability argument, mail-service inversion example, testing claim without evidence; "when not worthwhile" only posed as exercises. |
| 3 | https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures (en-us; the old pt-pt link was replaced) | 200, read (page dated 2026) | Application Core, Infrastructure, UI, composition root, compile-time versus runtime dependencies, unit versus integration testing, monolith versus microservices remarks. |
| 4 | https://github.com/jasontaylordev/cleanarchitecture | 200, read | Template versions, test libraries, database options, scaffold command. The src project list was not shown. |

## Reading limits
- Fetch tool summaries are paraphrases. The post's diagram (input port, interactor, presenter boxes) cannot be read as text.
- Source 4 is a moving repository page; versions were true on 2026-11-27 only.
- No scripts or data files in this skill; nothing to run.

## Claims not adopted as fact
- The earlier mapping of the circles to Domain, Application, Infrastructure and Web projects in Jason Taylor's template: the page did not list its projects, and the Microsoft guide points to a different template (ardalis). The mapping in the skill is the guide's Core, Infrastructure, UI.
- MediatR, AutoMapper, FluentValidation, Scalar, `ca-use-case`, Dev Container and `AGENTS.md` as template contents: not on the page read.
- The tests-per-circle table, "when it earns its keep" and the mistakes list: the skill's own judgment, not sourced claims.
- NetArchTest, ArchUnit and dependency-cruiser: named as tools only; not re-verified.

## Disagreements worth knowing
Martin's diagram has control flow through input port, interactor and output port to a presenter. Microsoft's guide and common templates let a handler return a response DTO to the controller. Both satisfy the rule while inner circles import nothing from outer ones.

---

## Merged from `hexagonal-architecture` (2026-12-03)

# Sources — Hexagonal Architecture

Every URL below was re-checked on 2026-11-27 (Last verified 2026-11-27). Fetched with WebFetch (Firecrawl had no credits); a small model summarized each page, so quotes are not verbatim.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://alistair.cockburn.us/hexagonal-architecture/ (added) | 200 | Original pattern: HaT report 2005.02 dated 2005-09-04, version 0.9; intent; primary and secondary ports; 2 to 4 ports typical; critique of layer drawings; inside/outside asymmetry. |
| https://jmgarridopaz.github.io/content/hexagonalarchitecture.html | 200 | Driver and driven actors, repository vs recipient, "for ...ing" port names, composition root steps, symmetry vs asymmetry, misconceptions, four-step build order, Pryce test types, pros, cons, when to use. |
| https://engsoftmoderna.info/artigos/arquitetura-hexagonal.html | 200 | Inbound and outbound port wording, inner and outer hexagon, domain independence, library example. |
| https://docs.aws.amazon.com/pt_br/prescriptive-guidance/latest/cloud-design-patterns/hexagonal-architecture.html | 200 (machine translation, English prevails) | Intent, applicability, DDD fit, testability, complexity, maintenance overhead, latency; Python Lambda sample structure. |
| https://github.com/aws-samples/aws-lambda-domain-model-sample | not fetched (linked from the AWS page) | Referenced only through the AWS page. |
| https://reflectoring.io/spring-hexagonal/ | 200 | Use cases, input and output ports, command validation, worth-it analysis. |
| https://github.com/jmgarridopaz/bluezone | 200 | Driver adapters, driven ports, adapter selection by properties file. GPL-3.0: ideas only. |
| https://github.com/emedina/hexagonal-spring-ref-app | 200 | Module layout, ArchUnit Hexagonal 1.0.0 rule list, in-memory repositories. MIT. |
| https://github.com/cod3rcursos/arq-hexagonal-simplificada | 200 | Two-module TypeScript example (core, adapters); no licence visible. |
| https://netflixtechblog.com/ready-for-changes-with-hexagonal-architecture-b315ec967749 | 403 (also curl) | Nothing adopted. |
| https://www.baeldung.com/hexagonal-architecture-ddd-spring | 403 (also curl) | Nothing adopted. |

## Reading limits

- Summaries came from a small model reading page text, not the raw pages. Code in the repositories was not read, only README-level descriptions.
- Scripts or data files: this skill has none; nothing was run.
- Third-party skill text: none reused. All wording is the skill author's own.

## Claims not adopted as fact

- Netflix numbers (a data-source swap in 2 hours, about 3000 specs in 100 s) and its three-layer test split: page unreachable.
- Baeldung claims (aggregate root invariants, manual domain-service wiring, swapping persistence and REST for CLI): page unreachable.
- The earlier draft's claim that the Medina project returns errors as `Either` values, and that the BlueZone README states fare rules: not visible on the pages read.
- The earlier draft's statement that Hombergs accepts framework annotations on use-case services and defers mapping strategies to his book: not visible in the page read.
- The earlier draft's attribution to Garrido of "the use case implements the driver port": Garrido defines the driver port as the API; the use-case-implements-port reading is Hombergs.
- Any measured benefit or cost of the pattern: every source argues costs without measurement.
- The earlier draft's section on one specific repository's folder layout: removed as project-internal.

---

## Merged from `layered-n-tier-architecture` (2026-12-03)

# Sources — Layered & N-Tier Architecture

Every URL below was checked during skill authoring (2026-11-27, re-fetched with a web fetch tool; earlier text was a draft).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier | 200 OK, read in full; page dated 2025-08-15, metadata updated 2026-10-11 | Layers vs tiers, closed/open and strict/relaxed models, when to use, benefits, challenges, best practices, VM reference deployment |
| https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/ | 200 OK, read in full; dated 2025-09-25 | N-tier fit (low update frequency, limits agility), styles as constraints, big ball of mud warning |
| https://engsoftmoderna.info/cap7.html | 200 OK, read (summary-level, Portuguese) | Layered and three-tier architecture, MVC dates, big ball of mud case (2.5M to 25M lines, onboarding 3 to 7 months), THE system, example business rules |
| https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures | 200 OK, read in full (English edition; the earlier draft cited the Portuguese edition) | N-layer UI/BLL/DAL, dependency direction defect, clean architecture contrast, layers vs tiers note |

## Reading limits

- Pages were read through a summarizing fetch tool, so exact wording of long passages was not compared. Numbers and named examples were checked explicitly.
- The Valente chapter is in Portuguese; its wording is paraphrased.
- Scripts or tools mentioned (`dependency-cruiser`, `ArchUnit`) were not run.

## Claims not adopted as fact

- "Sinkhole anti-pattern" with an 80/20 split of pass-through requests: the Azure guide never uses the term or a percentage; it says only that a CRUD-only middle tier adds latency and complexity. The term stays as a pack label, the percentage was dropped.
- Strict layers as the default: this is the pack's recommendation; the guide treats strict and relaxed as valid with different costs.
- The first draft's "architecture erosion" wording is not Valente's; he describes the Big Ball of Mud.
- Fixes for poor layering by moving to microservices relocating the mess (inference, not sourced).

---

## Merged from `mvc-architecture` (2026-12-03)

# Sources: MVC Architecture

Every URL below was re-fetched on 2026-11-27 with WebFetch (Firecrawl had no credits).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://martinfowler.com/eaaDev/uiArchs.html | 200 OK; first published 18 July 2006, self-described draft | Separated Presentation, Observer Synchronization, section list of GUI styles, Humble View as a testability strategy |
| https://martinfowler.com/eaaCatalog/modelViewController.html | 200 OK | One-line definition (three roles) and Reenskaug's late-1970s Smalltalk origin |
| https://developer.mozilla.org/en-US/docs/Glossary/MVC | 200 OK | Web-oriented role definitions, the data-change and display-only flows, MVVM/MVP/MVW, AngularJS and Ember mention, IndexedDB |
| https://engsoftmoderna.info/cap7.html | 200 OK; section 7.3 (Portuguese) | MVC = (View + Controllers) + Model, Web MVC flow, three-tier comparison, Vue temperature example, Gmail as SPA, two-way binding |

## Reading limits

- Fowler's essay says its descriptions rely on common accounts and are not authoritative; the style table in the lineage reference is my own synthesis, built from the page's section names only.
- The Valente text was read through a summarizing fetch, not verbatim; the figures and examples listed were confirmed present.
- Code sketches in the references are my own and were not executed.

## Claims not adopted as fact

- "Fowler calls MVC one of the most quoted and most misquoted patterns" (earlier draft): not found on the pages read.
- "Fowler and Beck" as the source of the MVC benefits list (earlier draft): the benefits are attributed to Valente only.
- Forms-and-Controls "three copies of data" and the Smalltalk-MVC and VisualWorks weakness cells (earlier draft): not confirmed; kept only as marked inference.
- "MDN says MVC imposes more rigid structure than web code usually has" (earlier draft): not found.
- MVVM equal to Presentation Model: treated as a close relative (inference); MDN lists MVVM only as MVC-based.
