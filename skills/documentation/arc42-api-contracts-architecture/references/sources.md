# Sources - arc42, OpenAPI and AsyncAPI contracts

Every URL below was checked during skill authoring (2026-11-22; re-fetched and rewritten 2026-11-27 with WebFetch or curl).

| Source | Retrieved status (2026-11-27) | What it contributed |
|---|---|---|
| [arc42 overview](https://arc42.org/overview/) | 200 OK via WebFetch | The 12 section names, the Canvas, CC BY-SA 4.0, "since 2005", authors Hruschka and Starke |
| [docs.arc42.org home](https://docs.arc42.org/home/) | 200 OK via WebFetch | Open-source docs, 12 sections, same licence; no Canvas mention |
| [arc42 section 1](https://docs.arc42.org/section-1/) | 200 OK via WebFetch | Top three (max five) quality goals; ISO/IEC 25010:2023 as an example |
| [arc42 section 3](https://docs.arc42.org/section-3/) | 200 OK via WebFetch | Business and technical context, interfaces; no C4 mention |
| [arc42 section 10](https://docs.arc42.org/section-10/) | 200 OK via WebFetch | Quality tree, short and long scenario forms |
| [OpenAPI specification index](https://spec.openapis.org/oas/) | 200 OK via WebFetch | Versions (3.2.1, 3.1.2, 3.0.4 latest), `schema` versus `schema-base`, artifact dates, "latest date is most correct", "text is presumed correct" |
| [OAS 3.1.2 (HTML)](https://spec.openapis.org/oas/v3.1.2.html) | 200 OK via curl; grepped | `webhooks` and `jsonSchemaDialect` fields exist in 3.1 |
| [AsyncAPI specification 3.0.0](https://www.asyncapi.com/docs/reference/specification/v3.0.0) | 200 OK via WebFetch; last ~13,000 characters not read | Operation `action` send or receive, channel `$ref`, bindings, components |
| [AsyncAPI specification latest](https://www.asyncapi.com/docs/reference/specification/latest) | 200 OK via WebFetch; last ~13,600 characters not read | 3.1.0 is the top navigation entry; protocol-agnostic with listed examples (AMQP, MQTT, WebSockets, Kafka, STOMP, HTTP, Mercure) |
| [AsyncAPI Generator - document](https://asyncapi.com/docs/tools/generator/asyncapi-document) | 200 OK via WebFetch | Parser flow, plugin schemas, `originalAsyncAPI` versus `asyncapi` |
| [asyncapi/parser-js](https://github.com/asyncapi/parser-js) | 200 OK via WebFetch | Validation powered by Spectral; parser-js 3.x reads spec 2.x and 3.x; custom schema parsers |
| [Fern - AsyncAPI documentation generator](https://buildwithfern.com/post/asyncapi-documentation-generator) | 200 OK; WebFetch returned only a placeholder, so the page HTML was read with curl and a script | Dated 31 July 2026; six operational gaps, 2.x versus 3.0.0 operations, 3.1.0 current, pipeline stages. Vendor blog |
| [docToolchain discussion 1177](https://github.com/docToolchain/docToolchain/discussions/1177) | 200 OK via WebFetch | May 2023, unanswered; one workaround; 2023 tooling |
| [VickyBytes architecture documentation guide](https://vickybytes.com/blog/software-architecture-documentation-guide) | 200 OK; WebFetch returned no body, so the HTML source was read with a script | Just enough, freshness rules, common mistakes; general overview, not normative |
| [oasdiff](https://github.com/oasdiff/oasdiff) | 200 OK via WebFetch | Breaking-change and changelog commands, CI forms |
| [Spectral](https://github.com/stoplightio/spectral) | 200 OK via WebFetch | Lints OpenAPI 3.x; README and About line disagree on AsyncAPI versions |

## Reading limits

- Pages fetched with WebFetch are model-written extracts; exact wording was cross-checked only where a raw page was also read (Fern, VickyBytes, OAS 3.1.2).
- The AsyncAPI spec pages were read to about 100,000 of 113,000 characters.
- The OpenAPI 3.2 specification text itself was not read; 3.2 claims come from the registry index.
- AsyncAPI 3.0.0 versus 3.1.0 differences were not diffed.
- No validator, linter or generator was run.

## Corrections on 2026-11-27

- Removed "Server-Sent Events" from the AsyncAPI protocol list (the spec page lists other protocols; SSE was not found).
- Removed the ISO 25010 claim as a fixed rule (arc42 names it as an example) and the stimulus-response-metric phrasing (two documented forms).
- Dropped "Dr." titles, the unverified "alt text" diagram habit and the ADR and C4 notation text now owned by `adr-architecture` and `c4-model-architecture`.
- Idempotency-Key and partition-key advice moved to pointers (`write-integrity-fix`); partition-key advice was an unsourced addition and is not adopted.

## Claims not adopted as fact

- Which C4 level maps to which arc42 section is this pack's convention.
- Spectral support for AsyncAPI 3.x.
- Any claim that tools in the Fern article beyond the spec-level facts are best choices; it is a vendor source.
- That generated AsyncAPI docs always omit all six gaps; the article says "consistently", which is not measured.

## Merge from ECC observation (2026-12-01)

| Origin (ECC) | Ficha | Licence | Taken as |
|---|---|---|---|
| `contract-first` (skill; rejected as a new skill, about 60% covered here, in `parallel-change-expand-contract` and in `dto-mapper-anti-corruption-layer`) | ECC-skills-S01.md, 'MERGE / REJECT (resumo)' | ok per ficha; the ECC slice ships no licence file; no text copied | Contract rule 5: one canonical versioned artefact per boundary, consumer-first, minimal and task-oriented, propose-approve-migrate, no private fields, skip inside one module. |

Already covered, not duplicated: generating stubs and SDKs from the spec and failing the build on drift (rule 2); supplier verified against the contract (section 4, "Implementation versus contract"). Evolution of an existing contract stays in `parallel-change-expand-contract` (linked only).

---

## Merged from `adr-architecture` (2026-12-03)

# Sources — ADR Architecture

Every URL below was re-checked on 2026-11-27 (Last verified 2026-11-27). Fetched with WebFetch (Firecrawl had no credits); a small model summarized each page, so quotes are not verbatim.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions | 200 | Motivation, significance criteria, five parts and style rules, numbering, superseding, compounding effect, short anecdotal trial. |
| https://adr.github.io/ | 200 | Definitions of AD, ASR, ADR, decision log; credits Nygard; mentions a seven-template comparison. Does not itself describe MADR or the Y-statement. |
| https://adr.github.io/adr-templates/ (added) | 200 | MADR and Nygard summaries, Y-statement short and long forms, ISO/IEC/IEEE 42010 Annex A note. |
| https://adr.github.io/madr/ (added) | 200 | MADR sections, status values, file naming, version 4.0.0 (2024-09-17), MIT or CC0-1.0. |
| https://github.com/architecture-decision-record/architecture-decision-record | 200 | Naming, when to write, lifecycle and acceptance examples, mutability notes, review cadence, template list. Licence not stated on the page. |
| https://medium.com/olzzio/y-statements-10eb07b5a177 (added) | 403 | Nothing adopted; Y-statement info came from adr.github.io. |

## Reading limits

- Summaries came from a small model reading page text, not the raw pages.
- Henderson's licence was not confirmed; only facts and ideas are used, in the skill author's own words.
- Scripts or data files: this skill has none; nothing was run.
- Third-party skill text: none reused.

## Claims not adopted as fact

- The earlier draft's rule of thumb "if reversing takes more than a day it is significant": not in any source; dropped.
- The earlier draft's claim that adr.github.io integrates with Azure Well-Architected and AWS Prescriptive Guidance: not on the page read.
- The earlier draft's claim that engineers "frequently omitted" rejected alternatives in the Nygard format, motivating MADR: no source states it. The skill adds Considered Options as its own recommendation.
- The earlier draft's absolute "immutable once Accepted": Henderson reports dated amendments worked better in practice; the skill now forbids only changing the decision text.
- The exact wording of the Y-statement template: originating article unreachable; only the short and long forms are described.
- Any measured benefit of ADRs: Nygard's experience is anecdotal.

## Merge from ECC observation (2026-12-01)

| Origin | Kind | Licence | Ficha | What changed here |
|---|---|---|---|---|
| `architecture-decision-records` (ECC) | skill, idea only | ok per ficha; the ECC slice ships no licence file; no text copied | ECC-skills-S00.md, 'MERGE / REJECT (deltas e razoes)' | Explicit trigger phrases (section 2), numbered index (section 4). "Alternatives considered as a required section": already covered (section 3, item 2). |

---

## Merged from `c4-model-architecture` (2026-12-03)

# Sources — C4 Model Architecture

Every URL below was checked during skill rebuild (2026-11-27) with WebFetch.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://c4model.com/ | 200 OK, 2026-11-27 | Five pillars, abstraction list, core and supporting diagram names |
| https://c4model.com/introduction | 200 OK, 2026-11-27 | Ad hoc diagram problems, benefits and uses, level descriptions |
| https://c4model.info/ | 200 OK, 2026-11-27 | Person, system, container, component definitions; audiences per level |
| https://c4model.com/abstractions/container | 200 OK, 2026-11-27 | Container examples, non-examples, rulings on SPAs, managed services, shared runtimes |
| https://c4model.com/diagrams | 200 OK, 2026-11-27 | Use only levels that add value; context plus container suffice for most teams |
| https://c4model.com/diagrams/notation | 200 OK, 2026-11-27 | Title, element, relationship and key rules; one-way lines |
| https://github.com/milanm/architecture-docs | 200 OK, 2026-11-27 | Example Structurizr, arc42, AsciiDoc pipeline; Apache-2.0 |

## Reading limits

Pages were read through a summarizing fetch, not verbatim. The dynamic, deployment, landscape, microservices and queues pages were not read in detail (the diagrams page gives only examples). The DSL sketch and any scripts were not re-verified or run.

## Claims not adopted as fact

- That arc42 sections map to C4 levels: the repo README does not say so; the convention is owned by `arc42-api-contracts-architecture`.
- Dynamic diagrams use numbered steps, and deployment diagrams use deployment nodes: the pages read do not explain either.
- Mermaid C4 syntax and Structurizr or PlantUML specifics: not read here; `mermaid` owns Mermaid.
- Earlier draft claims that Level 4 includes database tables and that components are never separately deployable: not stated by the sources read; removed.

---

## Merged from `mermaid` (2026-12-03)

# Sources — Mermaid Diagram Engineering

Every URL below was re-fetched and checked during the 2026-11-27 rebuild. Last verified 2026-11-27. The Mermaid docs read were version 12.4.0 (the page links a v13 alpha guide).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://mermaid.js.org/intro/syntax-reference.html | 200 (summarizing fetch tool) | Frontmatter must start on line 1, `%%` comments, silent failure of misspelled parameters, directives |
| https://mermaid.js.org/config/schema-docs/config.html | 200 (first 100,000 of 438,467 characters read) | `maxTextSize` 50000, `maxEdges` 500, theme list, default theme `default`, look `classic`, layout `elk` |
| https://mermaid.js.org/config/theming.html | 200 | Eleven themes, only `base` customizable, hex colors only, v12.0.0 default shift |
| https://mermaid.js.org/config/layouts.html | 200 | ELK bundled and default from v12.0.0, tiny build falls back to Dagre, mindmap layout; ELK tuning options NOT found |
| https://mermaid.js.org/syntax/flowchart.html | 200 | `end` and `o`/`x` pitfalls, `@{ shape }` v11.3.0+, collapsible subgraphs v11.17.0+, per-edge curve v11.10.0+, step animation v12.3.0+, `defaultRenderer` removed |
| https://mermaid.js.org/syntax/sequenceDiagram.html | 200 | Stereotypes, create/destroy v10.3.0+, box colors, arrows (bidirectional v11.0.0+, half-arrows v11.12.3+), autonumber args v11.15.0+, escaping, config defaults |
| https://mermaid.js.org/syntax/entityRelationshipDiagram.html | 200 | Cardinality markers and aliases, `PK`/`FK`/`UK`, nullable `?` v11.16.0+, subgraphs v11.17.0+ |
| https://mermaid.js.org/syntax/stateDiagram.html | 200 | Composite-state rule, choice/fork/join, concurrency, classDef contradictions |
| https://mermaid.js.org/syntax/classDiagram.html | 200 | Visibility, classifiers, generics without commas, eight relations, namespaces v11.15.0+, `hideEmptyMembersBox` |
| https://mermaid.js.org/syntax/c4.html | 200 | Five types, macro list, unsupported features, `c4.wrap` since v11.17.1 |
| https://mermaid.js.org/syntax/architecture.html | 200 | Beta warning, ports, `{group}`, `align` v11.16.0+, `randomize` v11.14.0+, layout tuning v11.15.0+, `seed` |
| https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams | 200 | Rendering surfaces, `info` version check, geoJSON/topoJSON/STL fences, third-party plugin caveat |
| https://docs.github.com/en/copilot/tutorials/copilot-cookbook/communicate-effectively/creating-diagrams | 200 | Fence format, non-determinism, the example's date inconsistencies |
| https://github.com/mermaid-js/mermaid-cli | 200 | `mmdc` usage, markdown transform, stdin, `npx` form, Docker/Podman notes, MIT, Homebrew unsupported |

Method and semantic-preservation checklist originally adapted from the official Mermaid Chart VS Code extension (MIT); account-bound features omitted. The gate and type-per-need table were adapted, method only and rewritten, from an internal documentation workflow of an internal project; no text, names or product examples were reused.

## Reading limits

- Pages were read through a summarizing fetch tool, not raw HTML; the config schema page was read only in its first 100,000 characters.
- Facts here track Mermaid 12.4.0; GitHub, Obsidian and other hosts may bundle older versions, hence the `info` check.
- This skill has no scripts or data files; none were edited or run.

## Claims not adopted

- ELK options `mergeEdges`, `nodePlacementStrategy` values and default, `nodePlacementAlignment`, `elk.preset`: not found on the layouts page; removed.
- A default-gradient detail for the `base` theme: not re-verified; removed.
- `architecture-beta` introduced in v11.1.0: the page gives no such version; removed.
- Exit-code behavior of `mmdc`, the GHCR image name, `--cssFile` and `--size` effects, Docker `-u` flag, Linux sandbox guides: not in the README read; removed or softened.
- Font-weight defaults in the sequence config table: the page's table looked wrong; not used.
- The 25 to 30 node threshold and 15+ node ELK advice: this pack's judgement, not documented by Mermaid.
