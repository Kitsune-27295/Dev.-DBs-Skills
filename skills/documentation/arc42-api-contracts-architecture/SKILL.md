---
name: arc42-api-contracts-architecture
description: "Author and review architecture documentation, executable API contracts, decision records, and diagrams: the 12-section arc42 template; OpenAPI 3.1/3.2 and AsyncAPI 3.x contracts validated and diffed in CI plus hand-written operational prose; Architecture Decision Records (Nygard/MADR, decision log, superseding); C4 hierarchical diagrams (Context, Container, Component, Code); and validated Mermaid diagrams (flowchart, sequence, ER, state, C4, architecture-beta, quoting and mmdc checks). Not for Diataxis page classification or writing workshops (use `diataxis-documentation-architecture`), prose polish (use `text-quality-gate`) or choosing between architectural options (use `architecture-decision-trees-tradeoffs`). Use when structuring arc42 docs, wiring OpenAPI/AsyncAPI CI checks, writing or superseding an ADR, drawing C4 levels, or authoring and fixing Mermaid diagrams."
---

# arc42 Architecture Docs, API Contracts, ADRs, C4 & Mermaid

One idea: **keep architecture comprehensible with the 12-section arc42 map, hand interface details to CI-validated OpenAPI/AsyncAPI contracts, record significant choices as immutable ADRs, and illustrate structure with zoom-disciplined C4 and validated Mermaid diagrams.** Sources and unadopted claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode | Focus | Where to go |
|---|---|---|
| **arc42 & executable API contracts** (core) | 12-section arc42 map, OpenAPI 3.1/3.2 & AsyncAPI 3.x CI validation/diffing, six hand-written operational gaps | Follow sections 1–5 below |
| **Architecture Decision Records (ADRs)** | When to write an ADR, Nygard/MADR sections (Context, Considered Options, Decision, Consequences, Confirmation), superseding | Read [ADR architecture](references/mode-adr-architecture.md) when recording, reviewing, or superseding an architecturally significant decision |
| **C4 model diagramming** | Four abstractions (Person, System, Container, Component/Code), four zoom levels, notation rules, docs-as-code pipeline | Read [C4 model architecture](references/mode-c4-model-architecture.md) when planning or reviewing hierarchical C4 architecture diagrams |
| **Mermaid diagram engineering** | Diagram type selection, zero ASCII art, quoting/escaping invariants, reserved-word traps, `mmdc` validation and repair loop | Read [Mermaid diagram engineering](references/mode-mermaid.md) when authoring, formatting, validating, or fixing any Mermaid diagram |

Boundaries: page forms (tutorial, how-to, reference, explanation) and writing workflows belong to `diataxis-documentation-architecture`; prose quality belongs to `text-quality-gate`; trade-off analysis between competing designs is `architecture-decision-trees-tradeoffs`; single source of truth is `ssot-and-dry`.

## 1. The 12-section arc42 map

Section names follow arc42.org and docs.arc42.org; the "Linked artifacts" column is this pack's convention.

| # | Section | What belongs here | Linked artifacts |
|---|---|---|---|
| 1 | Introduction and Goals | Requirements overview, top 3–5 quality goals, stakeholders | Product vision |
| 2 | Constraints | Technical, organizational and regulatory limits | Compliance rules |
| 3 | Context and Scope | Business context (partners/data), technical context (channels), external interfaces | C4 level 1 + external OpenAPI / AsyncAPI |
| 4 | Solution Strategy | Fundamental decisions and quality strategies | Tech-stack summary |
| 5 | Building Block View | Static decomposition, black box to white box | C4 levels 2–3 + internal contracts |
| 6 | Runtime View | Important scenarios, error paths, startup | C4 dynamic or sequence diagrams |
| 7 | Deployment View | Infrastructure, environments, block-to-node mapping | C4 deployment diagram, IaC links |
| 8 | Crosscutting Concepts | Recurring patterns: auth, logging, error handling, transactions | Shared pattern guides |
| 9 | Architecture Decisions | The decision log | `docs/adr/` ([mode-adr-architecture.md](references/mode-adr-architecture.md)) |
| 10 | Quality Requirements | Quality tree and measurable scenarios (stimulus, response, measure) | Load, chaos, security test links |
| 11 | Risks and Technical Debt | Known risks and prioritized debt | Risk register |
| 12 | Glossary | Domain and technical terms | Glossary table |

Write "just enough": document what readers need and skip what code already shows (or use the one-page arc42 Canvas for small systems). Details: [arc42 sections and just-enough docs](references/arc42-sections-and-just-enough-docs.md).

## 2. Contract rules

1. **Pair the spec with the communication style.**
   - **OpenAPI (3.2.1 / 3.1.2 / 3.0.4):** synchronous request-response HTTP (`paths`, `components.schemas`, security schemes, `webhooks` since 3.1). Validate 3.1+ with `schema-base` (plain `schema` skips Schema Objects).
   - **AsyncAPI 3.x (3.1.0 newest):** message-driven APIs (AMQP, MQTT, WebSockets, Kafka, STOMP, etc.). Separate `channels` from `operations` (`action: send` / `receive`). Never hack topics/WebSockets into OpenAPI or use 2.x `publish`/`subscribe` in 3.x.
2. **Treat specs as build inputs, not wiki pages.** Lint and validate on every commit; generate stubs/SDKs/docs or export from typed schemas and fail CI on uncommitted diffs or breaking changes (`oasdiff`, `asyncapi validate`, `@asyncapi/parser`).
3. **Write the six operational gaps by hand** beside the generated reference (arc42 section 6 or 8, or an API guide):
   - **Connection lifecycle:** subscribe frame, who speaks first, handshake timeout, heartbeats.
   - **Authentication handshake:** upgrade URL, `Authorization` header, or first frame (auth rules: `authn-authz-guard`).
   - **Reconnection and resumption:** cursor/sequence replay or gap restart, backoff rules.
   - **Error frames and close codes:** exact envelope and custom close codes (HTTP errors: `error-handling-problem-details`).
   - **Ordering and delivery:** at-least-once vs at-most-once, per-channel vs global order (dedup: `write-integrity-fix`).
   - **Backpressure:** buffer, drop, or disconnect slow consumers.
4. **Embed contracts in the docs build.** Store `openapi.yaml` and `asyncapi.yaml` in the repo, link from sections 3 and 5, and render in one pipeline; never copy field tables into prose (`ssot-and-dry`).
5. **One consumer-driven, versioned contract per boundary.** Each boundary with an independent consumer gets one minimal, task-oriented contract; generate consumer types and verify the supplier against it (translation at the seam: `validator-input-parser`; breaking-change rollout: `twelve-factor-cloud-native`). Skip inside a single module with no independent consumer.

## 3. ADRs, C4 & Mermaid (summary)

- **ADRs:** write one short version-controlled file per architecturally significant decision (Context, Considered Options incl. "do nothing", Decision, positive/negative/neutral Consequences, Confirmation); never overwrite an accepted decision — supersede it with a new linked record ([mode-adr-architecture.md](references/mode-adr-architecture.md)).
- **C4 diagrams:** keep every diagram at one zoom level (Context -> Container -> Component -> Code), label every element with type/responsibility/technology and every arrow with purpose/protocol, include a key, and store as text in git ([mode-c4-model-architecture.md](references/mode-c4-model-architecture.md)).
- **Mermaid:** zero ASCII art; pick the right diagram keyword, quote labels with spaces/punctuation, avoid raw HTML and lowercase `end` collisions, keep diagrams focused (≤ 25–30 nodes), validate with `mmdc` when available, and state what was checked ([mode-mermaid.md](references/mode-mermaid.md)).

## 4. Building order & verification

1. Create the arc42 skeleton (`docs/architecture/`). Fill sections 1, 2, 3, 4 and 12 first.
2. Author external/internal OpenAPI and AsyncAPI contracts; fill sections 5–9 linking C4 diagrams, ADRs, and contracts.
3. Wire CI verification:

| Artifact | Check | Mechanism |
|---|---|---|
| OpenAPI 3.1 / 3.2 | Structure + Schema Object validation; breaking-change diff | `schema-base` validation, linter, `oasdiff` |
| AsyncAPI 3.x | Channel/operation validation; payload schema check | `asyncapi validate` or `@asyncapi/parser` |
| Implementation vs contract | Real responses and emitted events match schemas | Contract/integration tests against staging |
| arc42 docs, ADRs & diagrams | Relative links resolve; Mermaid parses cleanly | Link checker in CI; `mmdc` validation |

A green schema check proves the document is well formed, not that the service matches it.

## 5. Gotchas

- Copying request/response fields into prose tables that drift instead of linking the spec.
- Modeling Kafka topics or bidirectional WebSockets in OpenAPI, or using AsyncAPI 2.x tooling on a 3.x spec.
- Validating OpenAPI 3.1+ against `schema` instead of `schema-base`.
- Filling all 12 arc42 chapters with boilerplate on day one, or writing ADRs with no downsides (advocacy).
- Mixing C4 levels on one diagram, shipping unvalidated Mermaid syntax, or drawing ASCII box-and-arrow diagrams.

## Quick Decision Checklist

- [ ] Goals, constraints, context, strategy, and glossary filled first ("just enough")?
- [ ] Schemas kept in OpenAPI/AsyncAPI files and linked, never copied into prose?
- [ ] OpenAPI 3.1+ validated with `schema-base`, AsyncAPI 3.x validated with 3.x tooling, CI fails on breaking changes or drift?
- [ ] Six operational gaps written by hand next to generated API references?
- [ ] Significant decisions recorded as immutable ADRs with options, downsides, and confirmation?
- [ ] C4 diagrams stay at one zoom level with types, technologies, labeled arrows, and a key?
- [ ] Mermaid diagrams use the right type, quoted labels, no ASCII art, and report validation status?

## Deep references

- [ADR architecture](references/mode-adr-architecture.md) — read when writing, reviewing, or superseding Architecture Decision Records (Nygard/MADR).
- [C4 model architecture](references/mode-c4-model-architecture.md) — read when planning or reviewing C4 Context, Container, Component, or Code diagrams.
- [Mermaid diagram engineering](references/mode-mermaid.md) — read when authoring, styling, validating (`mmdc`), or repairing Mermaid diagrams.
- [arc42 sections and just-enough docs](references/arc42-sections-and-just-enough-docs.md) — read when deciding which of the 12 sections to write and how C4 and ADRs fit.
- [OpenAPI schema registry and validation](references/openapi-schema-registry-and-validation.md) — read when wiring OpenAPI validation into CI (`schema` vs `schema-base`).
- [AsyncAPI document model and pipeline](references/asyncapi-document-model-and-pipeline.md) — read when modeling events or WebSockets in AsyncAPI 3.x and choosing generator stages.
- [Generated-docs gaps and docs-as-code integration](references/generated-docs-gaps-and-docs-as-code-integration.md) — read when authoring the operational guide beside generated docs or embedding OpenAPI in arc42 builds.
- [Trigger evals](references/trigger-evals.md) — read when tuning or checking the description.
- [Sources](references/sources.md) — read for retrieved statuses, reading limits, and unadopted claims.
- [references/adr-team-governance-and-enforcement.md](references/adr-team-governance-and-enforcement.md) — read when you need ADR Teamwork, Governance, Templates and Enforcement.
- [references/c4-abstractions-and-levels.md](references/c4-abstractions-and-levels.md) — read when you need C4 Abstractions, Levels and Diagram Hygiene.
- [references/c4-and-architecture-diagrams.md](references/c4-and-architecture-diagrams.md) — read when you need C4 and Architecture (`architecture-beta`) Diagrams.
- [references/c4-docs-as-code-pipeline.md](references/c4-docs-as-code-pipeline.md) — read when you need C4 as Docs-as-Code: One Example Pipeline.
- [references/diagram-gate-and-type-per-need.md](references/diagram-gate-and-type-per-need.md) — read when you need Does the Diagram Earn Its Place? Gate and Type-per-Need.
- [references/er-state-class-diagram-details.md](references/er-state-class-diagram-details.md) — read when you need ER, State, and Class Diagrams: Detail Reference.
- [references/flowchart-edges-subgraphs-and-styling.md](references/flowchart-edges-subgraphs-and-styling.md) — read when you need Flowchart: Edges, Chaining, Subgraphs, Styling, Escaping.
- [references/github-rendering-and-mmdc-validation.md](references/github-rendering-and-mmdc-validation.md) — read when you need GitHub Rendering, Copilot Workflow, and `mmdc` Validation.
- [references/nygard-original-adr-form.md](references/nygard-original-adr-form.md) — read when you need Nygard's Original ADR: Rationale, Form, Style.
- [references/parsing-config-looks-and-layouts.md](references/parsing-config-looks-and-layouts.md) — read when you need Parsing Rules, Frontmatter, Looks, and Layout Engines.
- [references/sequence-diagram-details.md](references/sequence-diagram-details.md) — read when you need Sequence Diagrams: Participants, Arrows, Blocks, Config.
- [references/syntax-cheatsheet-per-type.md](references/syntax-cheatsheet-per-type.md) — read when you need Syntax Cheatsheet per Diagram Type.
