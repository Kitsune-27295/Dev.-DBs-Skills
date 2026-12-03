# Sources for the vertical-slice-architecture skill

Last verified 2026-11-27. All pages re-fetched with WebFetch on that date; summaries are in our own words.

| # | Source | Status | What the skill takes from it |
|---|---|---|---|
| 1 | Jimmy Bogard, "Vertical Slice Architecture" (2018-04-19), https://www.jimmybogard.com/vertical-slice-architecture/ | Read, 200 OK | The coupling rule ("Minimize coupling between slices, and maximize coupling in a slice"); critique of layered, onion and clean architectures; per-request use cases; commands and queries (CQRS from the start); start with Transaction Script and refactor as smells appear; needs a team that can refactor; about 7 to 8 years of use. |
| 2 | Jimmy Bogard, ContosoUniversityDotNetCore-Pages, https://github.com/jbogard/contosoUniversityDotNetCore-Pages | Read, 200 OK | README lists vertical slice architecture, CQRS and MediatR, AutoMapper, FluentValidation, HtmlTags, EF Core on ASP.NET Core 10 Razor Pages; has an Aspire app host and an `IntegrationTests` project with CI. |
| 3 | Milan Jovanovic, "Vertical Slice Architecture in .NET" (hub page, published 2026-07-10, updated 2026-07-14), https://milanjovanovic.tech/blog/vertical-slice-architecture-dotnet | Read, 200 OK; hub page, not the full article | Slice structure by feature; cross-cutting policy in pipeline behaviors, decorators, endpoint filters or middleware; shared service layer as a coupling point; test through the public boundary against a real database; slices organize behavior while Clean Architecture governs dependency direction; duplication named as the common criticism. |
| 4 | drveillard/software-architecture, vertical-slice-architecture.md, https://github.com/drveillard/software-architecture/blob/main/docs/vertical-slice-architecture.md | Read, 200 OK; link list (about 50 articles, 10 videos, 18 samples, 1 book) with almost no prose | Only as a reading map; entries are titles, not verified claims. |

## Reading limits

- Source 3 links to articles on REPR and on where shared logic lives; they were not opened, so REPR and Carter details are not claimed.
- Source 2: the README does not show folder layout, test framework or how tests run.
- Source 1 has no comments section.

## Claims not adopted

- "Code sharing is coupling" attributed to Bogard's Q&A: not on the page. The idea (share only when it is the same domain concept) is kept as our heuristic, labeled as such.
- Testcontainers in the reference repo: not shown in the README. The real-database test advice rests on source 3.
- "Slices must never call another slice" and "zero repository mocks": our rules, not in the sources.
- REPR as Bogard and Jovanovic doctrine: only a link title was read; REPR is mentioned in the skill as a common endpoint shape, unverified.
- The "1,500 lines of duplicated rules" figure: invented, removed.
- The "3+ slices" extraction threshold: our rule of thumb.

---

## Merged from `package-by-feature-component` (2026-12-03)

# Sources - Package by Feature & Package by Component (incl. Screaming Architecture)

One section per origin skill.

## Origin: package-by-feature-component

Every URL below was re-checked on 2026-11-27 (WebFetch; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://milanjovanovic.tech/blog/clean-architecture-the-missing-chapter | OK, read in full | Problems of Package by Layer, feature vs component definitions, `internal` and assembly limits, architecture tests, recommendation to start with components, "pragmatism beats purism" |
| https://medium.com/@akintopbas96/spring-boot-code-structure-package-by-layer-vs-package-by-feature-5331a0c911fe | 403 Forbidden, not read | Nothing adopted |
| https://github.com/drveillard/software-architecture/blob/main/docs/vertical-slice-architecture.md | OK, but a link list (titles only) | Only confirms that "Package by component and architecturally-aligned testing" exists as a title |
| https://www.codingthearchitecture.com/2015/03/08/package_by_component_and_architecturally_aligned_testing.html | 302 to simonbrown.je, no article text reachable | Nothing adopted |
| https://simonbrown.je/ | OK, home page lists a "Modular monolith and package by component" title only | Nothing adopted |

### Reading limits
Simon Brown's original text was not read; his position is reported only as Jovanovic describes it. No scripts or data files in this skill were run or re-verified.

### Claims not adopted as fact
- The quoted wording of the Common Closure Principle: removed; the principle belongs to `solid-principles` (itself labeled background knowledge).
- Medium-post claims (microservice extraction, package-private examples for Spring): unread.
- TypeScript barrel plus lint-boundary enforcement, and the "worth it above 3-4 domain concepts or 10 endpoints" threshold: unsupported by any source read; dropped.
- Test-benefit table and the "fake package by feature" label: own judgment, not sourced.

## Origin: screaming-architecture

Every URL below was re-checked on 2026-11-27 (WebFetch; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://blog.cleancoder.com/uncle-bob/2011/09/30/Screaming-Architecture.html | OK, read | Blueprint metaphor, Jacobson use-case view, "Frameworks are tools to be used, not architectures to be conformed to", web as delivery detail, testability without server or database |

### Reading limits
The fetch returned a summary, so the example systems and the skepticism wording are paraphrased. Jacobson's book was not read. No scripts in this skill.

### Claims not adopted as fact
- "Frameworks are tools, not ways of life": the earlier sources.md wording did not match the fetched text; replaced with the quote above.
- The stranger test and the diagnostic questions: own heuristics, labeled as such.
- Top-level domain slices vs `domain/application/adapters` as equally valid: inference, not stated by the post.

---

## Merged from `repository-root-monorepo-architecture` (2026-12-03)

# Sources - Repository Root & Monorepo Architecture

Every URL below was re-checked on 2026-11-27 (WebFetch; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://go.dev/doc/modules/layout | OK, read | Official Go layouts (package, command, supporting `internal/`, multiple commands, `cmd/`, server); no mention of `pkg/` |
| https://pkg.go.dev/cmd/go | OK, "Internal packages" section read (page truncated at first fetch, read on with an offset) | The exact `internal` import rule and example |
| https://github.com/golang-standards/project-layout | OK, README read | Self-declared not an official standard; `/pkg` and `/internal` descriptions |
| https://levelupgo.dev/blog/go-project-structure | OK, read (summary) | Start-flat advice, thin `main`, `pkg/` usually unnecessary, report of a Go tech lead's remark in issue #117 |
| https://github.com/korfuri/awesome-monorepo | OK, read | Tool index (build, ownership, CI, large-repo Git); no caching section |
| https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners | OK, read | CODEOWNERS location, pattern rules, precedence, branch-protection enforcement (added 2026-11-27) |
| https://learn.github.com/well-architected/architecture/recommendations/scaling-git-repositories/repository-architecture-strategy | Unreadable: only the title "GitHub Learn" | Nothing adopted |

## Reading limits
Issue #117 of golang-standards was not opened. No tool (Nx, Turborepo, Bazel) documentation was read, so tool capabilities are not verified. No scripts in this skill.

## Claims not adopted as fact
- The monorepo vs polyrepo advantages, challenges, "9-step activities" and checklist attributed to the GitHub Well-Architected page: unreadable, dropped; the decision table is own judgment.
- The phrasing "every non-internal directory is already importable" and the `madge --circular` / `nx graph` commands: unverified, removed.
- The four-stage escalation and the apps-import-packages-only rule: own synthesis.
- Affected-task graph as a named capability of Nx, Turborepo, Bazel, Buck2, Pants and Gradle: not verified from a read source.
