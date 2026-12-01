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
