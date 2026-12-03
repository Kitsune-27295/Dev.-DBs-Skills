# Sources: Defensive Domain Modeling (incl. Value Objects and type invariants)

One section per origin skill.

## Origin: defensive-domain-modeling

Every URL below was re-checked on 2026-11-27 with WebFetch.

| Source | Retrieved status | What it contributed to `SKILL.md` |
|---|---|---|
| [Alexis King — Parse, Don't Validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) | 200 OK, claims confirmed | Parser vs validator, shotgun parsing (LangSec), head/NonEmpty, "push the burden of proof upward", authorization-before-parsing footnote. |
| [Scott Wlaschin — Designing with Types: Making Illegal States Unrepresentable](https://fsharpforfunandprofit.com/posts/designing-with-types-making-illegal-states-unrepresentable/) | 200 OK | Union-based illegal-state example, phrase credited to Yaron Minsky, validated `create` functions. It does not cover String50-style wrappers or legacy invalid records. |
| [Martin Fowler — ValueObject](https://martinfowler.com/bliki/ValueObject.html) | 200 OK | Equality by value, immutability, aliasing example, advice to replace common primitives. |
| [Martin Fowler — TellDontAsk](https://martinfowler.com/bliki/TellDontAsk.html) | 200 OK | Co-locating data and behavior; Fowler does not use the slogan himself; Getter Eradicator caveat. |
| [Lieberherr & Holland — Law of Demeter, general formulation](https://www2.ccs.neu.edu/research/demeter/demeter-method/LawOfDemeter/general-formulation.html) | 200 OK | Class form: own class, argument classes, immediate parts (stored or computed), created objects. Object form is only linked. |
| [C2 Wiki — Law of Demeter](https://wiki.c2.com/?LawOfDemeter) | 200 OK but unreadable (JavaScript-required shell) | Nothing. |
| [Martin Fowler — CommandQuerySeparation](https://martinfowler.com/bliki/CommandQuerySeparation.html) | 200 OK | Queries vs modifiers; `pop` exception. |
| [Refactoring Catalog — Replace Nested Conditional with Guard Clauses](https://refactoring.com/catalog/replaceNestedConditionalWithGuardClauses.html) | 200 OK | Code example only, almost no prose. |
| [Scott Wlaschin — Railway Oriented Programming](https://fsharpforfunandprofit.com/rop/) | 200 OK | bind, Kleisli, map, tee, `&&&` parallel validation; "don't take it to extremes" warning. tryCatch, doubleMap and plus are not on this page. |
| [Scott Wlaschin — A Recipe for a Functional App (Part 2)](https://fsharpforfunandprofit.com/posts/recipe-part2/) | 200 OK | `plus`/`&&&` validation, `doubleMap`, `tee` + `tryCatch` around a database step. |

### Reading limits
Pages were summarized by a fetch tool, not read verbatim. TypeScript snippets are the skill's own.

### Claims not adopted as fact
- Nat Pryce's fluency/value-object exception to Demeter (C2 page unreadable): kept only as "common reading".
- Wrapping primitives as `String50`-style single-case types and the legacy-record state: not on the pages read; marked as own advice.
- The term "boolean blindness" and "primitive obsession" are not used on the cited King and Fowler pages.

## Origin: value-objects-type-invariants

Every URL below was checked during skill authoring (re-fetched 2026-11-27; first authored 2026-11-23).

Note: Firecrawl had no credits on the verification date, so pages were read through WebFetch (markdown conversion plus extraction by a small model). Content is paraphrased from those extractions.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://martinfowler.com/bliki/ValueObject.html | 200 OK (WebFetch, 2026-11-27) | Definition (equal by property values), equality in Clojure/Java/Ruby/JS, aliasing bug with dates, immutability via no setters / Object.freeze / copy-on-assign, contextual value vs reference (address), small-object guidance (phone number, money, range), DTO terminology clash, Range exercise |
| https://martinfowler.com/eaaCatalog/money.html | 200 OK (WebFetch, 2026-11-27) | Only a brief overview: money not first-class, currency mixing problem, rounding to smallest unit losing pennies, Money class as solution, pointer to PoEAA ch. 18. Allocation/minor-unit details are NOT on this page; they appear in the skill marked as background knowledge / own synthesis |
| https://fsharpforfunandprofit.com/posts/designing-with-types-making-illegal-states-unrepresentable/ | 200 OK (WebFetch, 2026-11-27) | Contact example (email or postal or both), over-strict vs over-loose modeling, union redesign, helper functions returning option, update across three cases, warning on unsafe `.Value`, benefits (rule documented, compile-time breaks on rule change). Re-checked 2026-11-27: the post has no verification-workflow example and no state machine (a later post in the series is named but unread), so the email-verified example is own illustration |

### Reading limits

Pages were read as small-model extractions, not line by line; wording is paraphrased. PoEAA chapter 18 was not read. No scripts in this skill.

### Claims not adopted as fact

- Allocation algorithm, minor-unit representation, currency scale table (JPY 0, EUR 2, KWD 3), rounding-mode advice: background knowledge or own synthesis, not from the Money catalog page.
- Range operations list and "value objects anchor simplifying refactorings": not re-confirmed on the ValueObject page.
- State-per-type as an operation-level extension: own extension beyond the F# post.

---

## Merged from `ddd-domain-heuristics-debiasing` (2026-12-03)

# Sources for the ddd-domain-heuristics-debiasing skill

Every URL below was re-checked on 2026-11-27 with WebFetch (first authored 2026-11-22 via a scraper). Statements summarize the sources in the skill's own words.

| # | Source | Retrieved status | What the skill takes from it |
|---|---|---|---|
| 1 | Vlad Khononov, "Tackling Complexity in the Heart of Domain-Driven Design" (2016-04-05), https://vladikk.com/2016/04/05/tackling-complexity-ddd/ | 200 OK, claims confirmed | Ubiquitous Language as core, Bounded Contexts as supporting, implementation patterns as generic; the four named patterns; pattern fits complexity and can change later. No per-pattern thresholds in the article. |
| 2 | DDD Crew, Core Domain Charts, https://github.com/ddd-crew/core-domain-charts | 200 OK | Differentiation vs complexity chart; portfolio, Team Topologies and migration variants; three complexity kinds; clue lists. No quadrant names, no build/buy advice. License text inconsistent (page says CC BY 4.0, sidebar CC-BY-SA-4.0). |
| 3 | DDD Crew, Debiasing Decisions Toolkit, https://github.com/ddd-crew/debiasing-decisions-toolkit | 200 OK | Five steps, ten biases and their step placement, ADR snippet, two-way-door question, CC BY-SA 4.0. Author surname spelled inconsistently on the page. |

## Reading limits
Pages were read through a summarizing fetch tool, not verbatim. The README pitfall list of the charts repo was not re-confirmed. This skill has no scripts.

## Claims not adopted as fact
- Quadrant labels and build/buy sourcing per quadrant (inference, marked as such in the skill).
- Pattern-to-complexity thresholds and upgrade signals (own heuristic).
- Effectiveness of debiasing (Morewedge et al.; Soll, Milkman and Payne; Adams et al.): the toolkit's claims, papers not read.
- Pattern definitions beyond the four names (general Fowler knowledge, not read from the article).
