---
name: diataxis-documentation-architecture
description: "Classify, structure, write, split or audit technical documentation with the Diataxis framework and the explore/exploit writing workflow: place content into tutorial, how-to guide, reference or explanation using the two-question compass (action/cognition, study/work), fix mixed-form pages, decide join vs split, audit doc sets read-only, and draft long-form pieces through separate explore (fragments) and exploit (shape or beats, concept grounding) phases. Not for architecture chapters, ADRs, C4 or Mermaid diagrams (use `arc42-api-contracts-architecture`), prose tightening on a finished draft (use `text-quality-gate`), agent instructions (use `clean-code-for-agents`) or pre-build plan grilling (use `grilling`). Use when organizing or auditing developer docs or library doc sites, deciding where content belongs, splitting pages, or drafting an article from raw fragments."
---

# Diátaxis & Technical Writing Workflow

One idea: **documentation confuses readers when one page tries to teach, solve, list, and debate at once — separate pages into four Diátaxis forms (tutorial, how-to, reference, explanation) and draft long-form pieces by keeping exploration (mining fragments) strictly separate from exploitation (shaping grounded prose).** Sources, statuses and unadopted claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode | Focus | Where to go |
|---|---|---|
| **Diátaxis classification & docs audit** (core) | Four-form compass (action/cognition, study/work), form rules, join vs split, library docs sites, read-only docs audit | Follow sections 1–5 below |
| **Writing workflow (explore / exploit)** | Two-phase drafting: mine unstructured fragments first, then exploit via paragraph-by-paragraph **shape** or **beats** with concept grounding | Read [Writing workflow](references/mode-writing-workflow.md) when drafting a technical article, guide, or explanation from scratch or raw notes |

Boundaries: architecture chapters, ADRs, C4, and Mermaid diagrams belong to `arc42-api-contracts-architecture`; tightening sentences and removing filler from a finished draft is `text-quality-gate`; agent instructions and skills are `clean-code-for-agents`; pre-build plan interrogation is `grilling`.

## 1. The map and the compass

| Form | Informs | Serves | Reader's question |
|---|---|---|---|
| Tutorial | action | study | "Lead me through a lesson so I learn by doing." |
| How-to guide | action | work | "How do I achieve this specific goal?" |
| Reference | cognition | work | "What are the exact facts?" |
| Explanation | cognition | study | "Why is it this way, and how does it connect?" |

Compass, asked of any page or paragraph: does it inform what the reader **does** or what they **know**; does it serve **acquiring** a skill (study) or **applying** it (work)? Most documentation faults come from crossing or blurring these boundaries. Detail and a worked split: [references/four-forms-map-and-compass.md](references/four-forms-map-and-compass.md).

## 2. Rules per form

- **Tutorial:** the writer owns what the learner learns. Every step produces a visible, comprehensible result with expected output shown. Leave out side paths and alternatives; link out for explanation.
- **How-to guide:** starts from a real goal and is titled for exactly what it shows ("How to integrate monitoring", not a bare noun). Assumes a competent reader; no teaching, no digression, no full option tables (link to reference). Conditional branches ("if x, do y") belong here, not in a tutorial.
- **Reference:** neutral description only — no instruction, explanation, opinion, or speculation. Consistent patterns mirroring the product's structure, with short usage examples. Auto-generated output alone is not enough.
- **Explanation:** understanding-oriented and topic-bounded — why things are this way, history, constraints, alternatives, reasoned trade-offs. Read away from the product. Architecture chapters and decision records live in `arc42-api-contracts-architecture`.

## 3. Workflow: iterate structure, separate explore from exploit

For existing docs (iterate, do not scaffold):
1. Look at the documentation in front of you (or note there is none).
2. Ask whether it could be better using the two-question compass.
3. Pick one small change and make it; repeat. Avoid creating four empty top-level folders before content exists.

For drafting new long-form pieces: never mix **explore** (gathering raw fragments with no outline) and **exploit** (shaping an argument or journey from a fixed pile while grounding every concept before leaning on it). Follow [Writing workflow](references/mode-writing-workflow.md).

Whether new content warrants its own page: [references/new-page-or-not-join-vs-split.md](references/new-page-or-not-join-vs-split.md).

## 4. Gotchas & review table

| Symptom | Fix |
|---|---|
| A tutorial assumes setup or explains theory mid-lesson | Keep one guided path; move theory to an explanation page and link |
| A how-to teaches basics or lists every parameter | Cut to the goal; move parameter tables to reference |
| Reference tells a story or argues | Strip to neutral facts; move stories to how-to, arguments to explanation |
| Explanation buried in a procedure | Move the why to its own page; leave a one-line link |
| Vague heading ("Webhooks") | Name the form: "Tutorial: build your first webhook", "How to rotate webhook secrets", "Webhook payload reference", "Why webhooks deliver at least once" |
| Imposing an outline while exploring, or leaning on ungrounded concepts | Separate explore and exploit; ground prerequisites or introduce concepts first ([mode-writing-workflow.md](references/mode-writing-workflow.md)) |

## 5. Optional: read-only docs audit and routing

Only when the user asks for an audit of the whole doc set, never as a side effect of editing one page. First write a map of document roles (tutorial, how-to, reference, explanation, decision records, generated output, scratch), then check read-only: links and anchors resolve, the ADR index lists every decision record with no orphans, and evidence claims (test, benchmark, ticket) point to paths that exist. Report findings with file and line; change nothing without a separate request, and keep the map out of the repo unless asked.

Route before building: use the smallest existing skill that fits (`arc42-api-contracts-architecture` for architecture/ADRs, `text-quality-gate` for prose) rather than inventing a parallel docs process.

## Quick Decision Checklist

- [ ] Answered both compass questions before writing or editing?
- [ ] Each page belongs to exactly one Diátaxis form, with contaminating blocks moved and linked?
- [ ] Tutorial has one guided path with visible results and no explanation; how-to starts from a goal; reference is neutral?
- [ ] Checked whether a new page is justified vs a section in an existing page?
- [ ] For new long-form drafts: separated explore (fragments) from exploit (shape/beats) and tracked grounded concepts?
- [ ] If asked for an audit: role map first, read-only checks only, smallest existing skill used?

## Deep references

- [Writing workflow (explore / exploit)](references/mode-writing-workflow.md) — read when drafting an article, guide, or explanation from raw ideas or fragments.
- [Four forms, map and compass](references/four-forms-map-and-compass.md) — read when classifying or splitting documentation pages.
- [Should this be a new page? Join versus split](references/new-page-or-not-join-vs-split.md) — read before creating a page, folder, or section, or when splitting/merging pages.
- [Library docs site target state](references/library-docs-site-target-state.md) — read when writing or auditing a library's docs site (quick starts, Learn, Guides, Reference) or adding doc-sync checks.
- [Trigger evals](references/trigger-evals.md) — read when tuning or checking the description.
- [Sources](references/sources.md) — read for retrieval statuses, reading limits, and unadopted claims.
- [references/beats-journey.md](references/beats-journey.md) — read when you need Beats (exploit): assemble raw material into a journey of beats.
- [references/fragments-explore.md](references/fragments-explore.md) — read when you need Fragments (explore): mine raw material, no structure yet.
- [references/shape-article-by-paragraph.md](references/shape-article-by-paragraph.md) — read when you need Shape (exploit): raw material into an article, paragraph by paragraph.
