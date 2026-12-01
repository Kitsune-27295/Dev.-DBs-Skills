# Sources: SOLID Principles

One section per origin skill. In the origin text, owner names were rewritten to this skill (`solid-principles`) where they pointed at the merged skills.

## Origin: pragmatic-solid-and-ssot

Every URL below was checked during skill authoring (2026-11-27), read with WebFetch.

| Source | Retrieved status | What it contributed to `SKILL.md` |
|---|---|---|
| [The Pragmatic Programmer, 20th Anniversary Edition, "The Evils of Duplication" (PDF excerpt)](https://media.pragprog.com/titles/tpp20/dry.pdf) | 200 OK; body text readable only after local PDF text extraction, WebFetch alone returned binary | DRY as a single, unambiguous, authoritative representation of knowledge; the acid test (one change, several places and formats); duplication of intent, not only of code; Uniform Access (Meyer) via accessors. |
| [Martin Fowler, Bounded Context](https://martinfowler.com/bliki/BoundedContext.html) | 200 OK, dated 15 Jan 2014 | Terms differ across contexts; Evans: total unification of a large domain model is not feasible or cost-effective; contexts keep their own models and map between them. (Used by the pointer in section 1; the deep treatment is in `ssot-and-dry`.) |
| [Robert C. Martin, SOLID Relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) | 200 OK | What each principle means; ISP matters most in statically typed, separately built code; LSP concerns subtyping including duck typing; thesis that "just be simple" needs principles. |
| [Robert C. Martin, The Single Responsibility Principle](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html) | 200 OK on the author's slug (`SingleReponsibilityPrinciple`, missing "s"); the correctly spelled slug was not retried this time | "One and only one reason to change", explained through the people who ask for changes; Parnas and Dijkstra lineage. |
| [Robert C. Martin, The Open Closed Principle](https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html) | 200 OK | Meyer's version versus Martin's restatement; plugin architectures; dependencies across a boundary point toward the core. |
| [Robert C. Martin, Interface Considered Harmful](https://blog.cleancoder.com/uncle-bob/2015/01/08/InterfaceConsideredHarmful.html) | 200 OK, dated 8 Jan 2015 | A Socratic dialogue about the `interface` keyword (abstract class vs interface, the diamond problem, Observer); it never discusses single-implementation interfaces or test doubles. |
| [Harvard Kempner Institute, Software Design Principles](https://handbook.eng.kempnerinstitute.harvard.edu/s2_swe_for_research/software_design_principles.html) | 200 OK, sections 6.1 to 6.13 | KISS, pure core with thin I/O wrapper, dependency injection, Open/Closed, functions and dataclasses over deep inheritance, specific error messages, layers. |

### Reading limits
- Pages were read through WebFetch summaries, not word for word; quotes are kept short.
- Rows removed on 2026-11-27: Fowler's Yagni and RuleOfThree pages, Metz's Wrong Abstraction and Dodds's AHA. The skill no longer restates their content; the owner is `kiss-yagni-aha` (its sources file records their statuses, including the 404 for the Rule of Three page).
- No scripts, SQL or data files exist in this skill.

### Claims not adopted as fact
- "Imposed, inadvertent and inter-developer duplication" (the old row): that is the first-edition taxonomy; the 20th-edition excerpt names interdeveloper duplication and accessors, and the full list is kept in `ssot-and-dry`.
- Martin argues against single-implementation `IFoo`/`Foo` pairs: the article does not; the no-ceremony rule is this skill's own, supported by `codebase-design`.
- The handbook names "composition over inheritance" or "fail fast": it names neither.
- "SRP means responsible to one actor": the 2014 post says "one reason to change", explained by people; the actor phrasing is a later formulation and is not used.

## Origin: single-responsibility-cohesion

Every URL below was checked during skill rebuild (2026-11-27).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Robert C. Martin — SRP, requested slug `.../2014/05/08/SingleResponsibilityPrinciple.html`](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleResponsibilityPrinciple.html) | **404 Not Found** (WebFetch) | Nothing; the slug does not exist. |
| [Robert C. Martin — SRP, canonical slug `.../2014/05/08/SingleReponsibilityPrinciple.html`](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html) ("Responsibility" misspelled in the URL) | **200 OK** (WebFetch); dated 8 May 2014 | Parnas 1972, Dijkstra two years later, Constantine's coupling/cohesion, "who is the program responsible to", bug fixes and refactorings do not count, the CFO/COO/CTO `Employee` example and its hyperbole footnote, the mechanic analogy, SQL-in-JSP and mixed-concern symptoms, the "vague feeling" about Meyer, the "gather things that change for the same reasons" restatement. It does NOT use the word "actor", Conway's law or Common Closure. |
| [Wikipedia — Single-responsibility principle](https://en.wikipedia.org/wiki/Single-responsibility_principle) (added 2026-11-27) | 200 OK (WebFetch); secondary source | The later "actor" formulation from *Clean Architecture* (the page cites 2018), the accountant/DBA example, SRP as based on cohesion. No mention of CCP. |
| [Wikipedia — Package principles](https://en.wikipedia.org/wiki/Package_principles) (added 2026-11-27) | 200 OK (WebFetch); secondary source | Confirms the principles exist and names Martin's 1996 "Granularity" article; gives no CCP statement. |
| [Martin Fowler — CommonClosurePrinciple](https://martinfowler.com/bliki/CommonClosurePrinciple.html) | **404 Not Found** (WebFetch); re-checked 2026-11-27 | Nothing. CCP material in `cohesion-and-common-closure.md` is labeled background knowledge. |
| [Parnas — On the Criteria To Be Used in Decomposing Systems into Modules (scan)](https://wstomv.win.tue.nl/edu/2ip30/references/criteria_for_modularization.pdf) | 301 to this URL, then 200 OK; scanned image PDF, **not readable** by WebFetch | Nothing; the Parnas claim is taken only as reported by Martin's article. |

### Reading limits

- Firecrawl has no credits; WebFetch summaries were used. Martin's *Clean Architecture*, his 1996 "Granularity" article and Parnas's paper were not read.
- Shell commands in the references are the author's own and were not run.
- Recipes, thresholds and the layered-vs-feature remarks are the author's inference.

### Claims not adopted as fact

- The exact wording of the Common Closure Principle and any exact quote of it: no readable primary source.
- That "actor" is Martin's 2014 wording: it is not on the 2014 page.
- The year of Dijkstra's paper: the page says only "two years later" than Parnas (1972).

## Origin: open-closed-principle

Every URL below was checked during skill rebuild (2026-11-27).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Robert C. Martin — The Open Closed Principle (2014)](https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html) | 200 OK (WebFetch); dated 12 May 2014 | Meyer's 1988 origin and what open/closed mean, why Martin calls it dated, "extend without modifying", shotgun surgery contrast, IDE/plugin evidence, inverted dependencies across boundaries, the plugin-architecture conclusion. It does not mention a "polymorphic OCP". |
| [Refactoring.Guru — Strategy](https://refactoring.guru/design-patterns/strategy) | 200 OK (WebFetch) | Intent, navigator problem, participants, applicability, implementation steps, pros and cons, relations with Bridge, State, Command, Decorator, Template Method. |
| [Wikipedia — Open-closed principle](https://en.wikipedia.org/wiki/Open%E2%80%93closed_principle) (added 2026-11-27) | 200 OK (WebFetch); secondary source | Distinction between Meyer's inheritance-based reading and the 1990s "polymorphic" reading built on abstract interfaces; the page itself flags unsourced statements. |

### Reading limits

- Firecrawl has no credits; WebFetch summaries were used, not raw HTML. The Meyer book and Martin's 1996 article were not read.
- Python and TypeScript samples in the references are the author's illustrations and were not run.
- Recipes, thresholds, the map-of-functions shortcut and the expression-problem remark are the author's inference.

### Claims not adopted as fact

- That Martin's 1996 article introduced the polymorphic reading: stated by Wikipedia, not verified in a primary source.
- Any claim that OCP means inheritance: Martin's page ties it to dependency management, not to inheritance.
- The airport analogy and the Add/Subtract/Multiply pseudocode from the earlier draft: not re-confirmed on the Strategy page, removed.

## Origin: dependency-inversion-composition-root

Every URL below was checked during skill authoring (re-fetched 2026-11-27; first authored 2026-11-23).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Martin Fowler — Inversion of Control Containers and the Dependency Injection pattern](https://martinfowler.com/articles/injection.html) | 200 OK (WebFetch, 2026-11-27; Firecrawl has no credits) | MovieLister/MovieFinder example, naming of DI, constructor/setter/interface injection, Service Locator variants, locator vs injection comparison, constructor vs setter trade-offs, code vs configuration files, separation of configuration from use. |
| [Mark Seemann — Composition Root (2011)](https://blog.ploeh.dk/2011/07/28/CompositionRoot/) | 200 OK (WebFetch, 2026-11-27) | Definition, placement near entry point, per-framework entry points, Pure DI vs container, Register-Resolve-Release, only applications have a root, libraries do not, comment-thread positions (one root per process, modules not self-registering, duplicated registrations). |
| [Mark Seemann — Service Locator is an Anti-Pattern (2010)](https://blog.ploeh.dk/2010/02/03/ServiceLocatorisanAnti-Pattern/) | 200 OK (WebFetch, 2026-11-27) | OrderProcessor example, run-time `KeyNotFoundException`, hidden dependencies, breaking-change analysis, concrete vs abstract locator, constructor injection as remedy, later SOLID (2014) and encapsulation (2015) update notes, reader counterarguments. |

### Reading limits

Pages were read as small-model extractions, not line by line; wording is paraphrased. Fowler's article date and exact Spring/PicoContainer details were not re-checked. Detection table, migration steps and modern-framework entry points are the author's inference.

### Claims not adopted as fact

- "Support both constructor and setter when you build a container" (Fowler): not re-confirmed, removed.
- Fowler's remark on multiplying per-component config files, and the `internal`-hiding and shared-registration comment positions: not re-confirmed, removed.
- "Compose no later than the first request": inference.
