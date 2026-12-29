# Notice: where these skills come from

> Since v7.0.0 only `skill-creation-workflow` and `agent-rules-authoring` are active, in `skills/`. Everything else
> below is under `archive/skills/` with its original path; earlier sections describe the layout of their date.

This repository distributes **self-contained engineering and domain skills** across several scoped categories. The current catalog (v6.0.0) is founded on all 60 skills from `cursor/plugins/pstack` (MIT) plus `agent-rules-authoring`, `skill-creation-workflow` and the pack-original `knowledge-map`, with ideas and guardrails synthesized from `dietrichgebert/ponytail` (MIT), `mattpocock/skills` (MIT), Lauren Tan / SpaceXSI (`O_zcc6Xl12g`), and the mined prior `main` (`a13b0d2`) catalog documented in sections 1–6 and 8 below:

## 1. Software Architecture, Design Principles & Documentation Skills (65 skills)

Distilled from canonical software architecture literature, official cloud architecture guides, reference repositories, and primary engineering blogs/handbooks. Each skill folder carries its own `references/sources.md` table mapping specific claims, URLs (including retrieval HTTP status), and trade-offs to their primary authors:

- **`solid-principles`**: Thomas & Hunt (*The Pragmatic Programmer* 20th Anniv. — DRY chapter), Martin Fowler (*BoundedContext*, *Yagni*), Robert C. Martin (*SOLID Relevance*, *SRP*, *OCP*, *Interface Considered Harmful*), Sandi Metz (*The Wrong Abstraction*), Kent C. Dodds (*AHA Programming*), and Harvard Kempner Institute (*Software Design Principles*).
- **`defensive-domain-modeling`**: Alexis King (*Parse, Don't Validate*), Scott Wlaschin (*Designing with Types: Making Illegal States Unrepresentable*, *Railway Oriented Programming*, *Recipe Part 2*, example repo), Martin Fowler (*ValueObject*, *TellDontAsk*, *CommandQuerySeparation*, *Guard Clauses*), Lieberherr & Holland / C2 Wiki (*Law of Demeter*).
- **`mermaid`**: Official Mermaid syntax docs (Flowchart, Sequence, ER, State, Class, C4, Architecture, Syntax Reference), GitHub Docs (*Creating diagrams*, *Copilot Cookbook*), `mermaid-js/mermaid-cli` (`mmdc`), and workflow/semantic-preservation rules adapted from the official Mermaid Chart VS Code extension (MIT; account-bound features omitted).
- **Software Components & Foundational Principles (19 skills: `router-front-controller-routing` … `error-handling-problem-details`)**: sources listed per skill in `references/sources.md` (Martin Fowler's EAA catalog, Enterprise Integration Patterns, Microsoft Azure Architecture Center, OWASP Cheat Sheets, IETF/HTTPWG RFCs 9110, 9111, 9457, 9700, 6749, Robert C. Martin, Mark Seemann, Sandi Metz, Scott Wlaschin, Alexis King, OpenFeature, Stately). Pages were read through WebFetch digests; unread pages are flagged in each file.
- **Remaining Architecture, Cloud-Native, Evolution, Testing & Docs skills (36 skills)**: Alistair Cockburn, Martin Fowler, Robert C. Martin, Sam Newman, Simon Brown, Daniele Procida, Mark Richards & Neal Ford, Vlad Khononov, Jimmy Bogard, Chris Richardson, Gregor Hohpe, Eric Evans, Microsoft Azure Architecture Center, AWS Well-Architected, Google / OpenTelemetry / Anthropic guidelines (see each skill's `references/sources.md`).

## 2. Engineering Fundamentals, Security & Database Diagnostics Skills (18 skills)

The fifteen engineering fundamentals and database governance skills are procedures distilled from three videos of the channel "mano deyvin" and their published prompts. The three database engine diagnostic skills come from the pack author's own SQL Server 2022 best-practice DDL/SQL files (private, not published), later ported to SQL Server 2019 and 2025 and followed by PostgreSQL and SQLite; official engine documentation was used afterwards only to verify claims:

| Source | Used for |
|---|---|
| "FUNDAMENTOS DE ENGENHARIA DE SOFTWARE PARA VIBE CODERS" (mano deyvin, 2026-10-27), https://www.youtube.com/watch?v=G8SeOH0qerk, and its prompts post | `fundamentals-audit`, `write-integrity-fix`, `never-trust-the-client`, `layered-refactor`, `integration-tests` |
| "USOU VIBE CODING? TÁ CORRENDO RISCO" (mano deyvin, 2026-08-10), https://www.youtube.com/watch?v=6DJFl-g83dM | `security-audit`, and the second pass of `never-trust-the-client` |
| "BANCO DE DADOS - FUNDAMENTOS PARA VIBE CODERS #EP2" (mano deyvin), https://www.youtube.com/watch?v=TL4T9ZESamI, and its handout of prompts | `database-audit`, `write-integrity-fix`, `database-audit` |
| The pack author's SQL Server 2022 best-practice files (private); SQL Server 2019/2025 ports; PostgreSQL and SQLite follow-ups. Verification sources, read 2026-11-16 and 2026-11-24: Microsoft Learn (SQL Server 2019, 2022, 2025), PostgreSQL 16-18 documentation, sqlite.org | `sql-server-diagnostics`, `postgres-diagnostics`, `sqlite-diagnostics`: original queries over documented views; the official pages confirm the documented behavior and version differences (see each skill's `references/sources.md`), and the scripts were run as each README states |
| Martin Kleppmann, "How to do distributed locking" (2016), cited inside `write-integrity-fix` | the reasoning for a database-side check instead of an external lock |

Facts about PostgreSQL (money and timestamp types, foreign-key indexes, `CREATE INDEX CONCURRENTLY`, `pg_dump`/`pg_restore`), the Firebase budget alerts, the Google Cloud billing overrun (The Register, 2020), the GitLab 2017 postmortem and the UpGuard Supabase count were checked against their public pages on 2026-11-16; the SaaStr database deletion is the founder's account, not verified.

Statistics and empirical anecdotes quoted in sources are marked as claims (`*claim*`) in `references/sources.md` or left out.

## 3. AI Engineering Workflow & Deep-Module Design Pack (22 skills, adapted from `mattpocock/skills`)

Adapted and integrated from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22) covering the interactive spec-to-code-review construction workflow highlighted in Felipe Borges ("As 5 Melhores Skills da Nova Era do Claude Code", 2026-08-13):

- **`triage`**, **`wayfinder`**, **`retro`**, **`handoff`**, **`prototype`**, **`domain-modeling`**, **`git-guardrails-claude-code`**, **`wizard`**, **`setup-ts-deep-modules`**, **`setup-pre-commit`**, **`to-questionnaire`**, **`wait-what`** (added 2026-11-24, upstream `skills/*` verified in the repository tree, MIT, Copyright (c) 2026 Matt Pocock): each carries its own `references/sources.md` with attribution; scripts were safety-hardened and every change is recorded there.
- **`diagnosing-bugs`** (added 2026-11-24, upstream `skills/engineering/diagnosing-bugs`, MIT): six-phase bug diagnosis starting from a red-capable feedback loop; see its `references/sources.md`.
- **`grill-me`** & **`grilling`**: design-tree interview in frontier rounds with fresh-context fact lookup.
- **`setup-matt-pocock-skills`**: per-repo scaffolding for issue tracker (GitHub, GitLab, local `.scratch/`), triage labels, and `GLOSSARY.md` / `docs/adr/` domain docs.
- **`to-spec`**: conversation synthesis into spec + testing seams without re-interviewing.
- **`to-tickets`**: tracer-bullet vertical slices with `Blocked by` edges and expand–contract wide-refactor exception.
- **`implement`**: vertical red-green TDD slices + pack design/security guardrails + two-axis review.
- **`tdd`**: seam-oriented red → green loop (`tests.md`, `mocking.md`), cross-linked with `codebase-design` and `integration-tests`.
- **`code-review`**: clean/fresh-context parallel **Standards** (repo standards + Fowler's 12 smells + pack security/DB cross-checks) and **Spec** subagents.
- **`codebase-design`**: Ousterhout deep-module / seam / Deletion Test vocabulary (`DEEPENING.md`, `DESIGN-IT-TWICE.md`).

## 4. 2026-12 synthesis (8 new skills, ideas rebuilt clean-room)

Twelve skills were designed (eight kept here) in December 2026 from ideas observed in the project "ECC" (`ecc-universal` 2.2.3, MIT License, Copyright (c) Affaan Mustafa) and in audits of other open-source repositories. The ideas were rebuilt in this pack's own words and structure (clean-room): no text or code was copied, which was checked by comparing 8-grams against the reviewed material. Existing skills were also revised during the same synthesis.

New skills:

- **cloud-native-ai:** `council`, `prompt-caching-strategy`, `regex-vs-llm-structured-text`.
- **engineering-security:** `change-impact`, `module-regression`, `test-collaboration`, `benchmark-optimization-loop`.
- **components:** `api-design`.

Four further module skills from the same synthesis (agent-eval-harness, rule-compliance-measurement, safe-hook-authoring, fact-forcing-pretool-gate) live in the capability-ecosystem repo, inside its packages, and are not part of this catalog.

Each of these skills carries a `references/sources.md` with the origin and license of what informed it.

Correction (2026-12-22): none of the eight skills listed above is in `skills/` today; they were removed in the consolidations of commits `337776b` and `30df008` (sections 7 and 15). The current homes of ECC ideas are listed in section 20.

## 5. 2026-12-02 synthesis (2 new skills, 2 skills extended)

Ideas restated in this pack's own words (no source text or code redistributed); attribution per skill in `references/sources.md`.

- **`frontend-design-craft`** (new): Hallmark (MIT, Hallmark contributors) and Impeccable (Apache-2.0).
- **`obsidian-vault-cli`** (new): Obsidian Help pages *CLI* and *Connectors* as clipped 2026-12-02, and the public video walkthrough; file-format rules stay with `obsidianmd/obsidian-skills`.
- **`security-audit`** (extended, `references/full-audit-protocol.md`): cloudflare/security-audit-skill (MIT, Cloudflare, Inc.).
- **`kiss-yagni-aha`** (extended, `references/shortcut-debt-ledger-and-levels.md`): DietrichGebert/ponytail (MIT).

## 6. 2026-12-02 second pass: user-level copies folded into the catalog, and the five source repos read in full by ledger

Ledger: every one of the 6,409 file paths of the five repos was accounted for (read in full, read by diff, sampled, binary or generated). Ideas restated in this pack's own words; upstream text kept near-verbatim only for mattpocock/skills (MIT, Copyright (c) 2026 Matt Pocock). Attribution per skill in `references/sources.md`.

- **New, from mattpocock/skills:** `ask-matt`, `grill-with-docs`, `implement-spec`, `improve-codebase-architecture`, `migrate-to-shoehorn`, `scaffold-exercises`, `software-factory`, `teach`; `writing-workflow` merges writing-fragments, writing-shape and writing-beats.
- **Folded into neighbours:** `pr` into `git-commits-and-prs`, `claude-handoff` into `handoff`, `research` into `deep-web-research`, `writing-for-agents` into `skill-creation-workflow`, `chief-of-staff` into `multi-agent-coordination`, `loop-me` into `grilling`, `perfect-docs` into `diataxis-documentation-architecture`.
- **Deepened:** `security-audit` (Cloudflare, MIT: references, ten domain companions, validators and schema as scripts), `frontend-design-craft` (Hallmark MIT, Impeccable Apache-2.0, Copyright 2025 Paul Bakaus), `simplification-audit` and `kiss-yagni-aha` (ponytail, MIT), `fundamentals-audit`, `ui-audit`, `context-and-harness-engineering`, `agent-config-migration`, `benchmark-optimization-loop`, `skill-creation-workflow`.

## 7. Current Catalog Consolidation (`pstack` foundation + multi-source synthesis)

- **Foundation (60 skills, intact):** All 60 skills from [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) (MIT License) across `pillars`, `architecture`, `principles`, `cloud-native-ai`, `documentation`, `workflow-mattpocock`, and `engineering-security`.
- **Companion harness skills (+2 skills):** `agent-rules-authoring` and `skill-creation-workflow` (under `cloud-native-ai/`), kept alongside the 60 `pstack` skills for AGENTS.md/CLAUDE.md authoring and strict frontmatter/packaging validation.
- **Sequential absorption & `a13b0d2` mining:**
  - `dietrichgebert/ponytail` (MIT): laziness-first sizing, shortcut debt ledger, and deletion discipline integrated into `principle-laziness-protocol`, `principle-subtract-before-you-add`, `no-comments`, `interrogate`, `correct`, and `poteto-mode` (see section 15 for the current per-skill map).
  - `mattpocock/skills` (MIT): spec-driven interrogation, tracer-bullet vertical slicing, seam-oriented TDD, and fresh-context review integrated into `interrogate`, `sharpen`, `tdd`, `architect`, and `benchmark-checklist`.
  - Lauren Tan / SpaceXSI (`https://www.youtube.com/watch?v=O_zcc6Xl12g`): deliberate agent-workflow modes and verification-first discipline integrated into `poteto-mode`, `create-verification-skill`, and `principle-guard-the-context-window`.
  - Prior `main` (`a13b0d2`) mined audit & database rules (`fundamentals-audit`, `database-audit`, SQL/PostgreSQL/SQLite diagnostics, and ECC clean-room patterns): integrated into `interrogate`, `principle-model-the-domain`, `principle-make-operations-idempotent`, `architect`, `correct`, `poteto-help`, `setup-pstack`, `principle-guard-the-context-window`, `why`, and `benchmark-checklist`.

## 8. 2026-12-09 pack-original skill: `knowledge-map`

`architecture/knowledge-map` is original to this pack and is not a `pstack` clone. Its text and its bundled script (`scripts/`, Python standard library only) were written for this pack and adapt concepts, techniques and designs from the projects below, with credit. A scan found no line of 45 or more characters shared between the skill's code and those projects' source trees. Adapted from:

- `graphify` (`graphifyy` 0.9.127, Apache-2.0, with an MIT file; Copyright (c) 2026 Safi Shamsi): provenance tiers on edges, vocabulary-closed queries, read-coverage and shrink guards, incremental updates, communities.
- `codegraph` (`@colbymchenry/codegraph` 1.6.7, MIT License, Copyright (c) 2026 Colby Mchenry): answers that include verbatim source, a freshness warning, an `affected` command, a `cycles` command, generated files ranked last.
- Smart Connections 4.7.2 (custom licence, Copyright (c) 2025 Jobsi, Inc., restricting competing general-purpose Obsidian products): ideas only, namely local-first processing and human pin/hide curation; none of its code or text is used.
- The maintainer's own `capability-ecosystem` workspace: link resolution, bounded context assembly, query safety gate.

Retrieved statuses, reading limits and the claims deliberately not adopted are in `skills/01-dev/architecture/knowledge-map/references/sources.md`.

## 9. 2026-12-10 pack-original skills: `ai-evals` and `deliverable-formats`

Both are original to this pack and are not `pstack` clones; the `pstack` foundation is untouched.

- `cloud-native-ai/ai-evals`: ideas from the video "AI Evals Full Course" by Marina Wyss (2026-12-08) and from the structure of her companion repository `MarinaWyss/evaluating-ai-systems`, restated in this pack's own words. **That repository has no LICENSE file, so no code or text from it was copied.** `scripts/eval_stats.py` (Python standard library only) was written from textbook formulas (Cohen's kappa, exact McNemar test, Wilson interval, Rogan-Gladen correction, unbiased pass@k) and is verified by its own `--selftest`.
- `cloud-native-ai/deliverable-formats`: a router for Doc, Slides, Design, Motion, Dashboard, Sheet and Whiteboard deliverables, built from public documentation only. No Anthropic skill text and no hidden product instructions were copied; the licences read and the unverified items are listed in `references/fallbacks-and-sources.md`.

Sources, retrieved statuses and reading limits: each skill's `references/sources.md` (ai-evals) and `references/fallbacks-and-sources.md` (deliverable-formats).

## 10. 2026-12-10 vendored upstream skills (unmodified)

Eleven skills are copied byte-for-byte into `skills/01-dev/documentation/` (sections 10 & 15) with their own licence files and an `UPSTREAM.md` recording source, commit, licence and what was omitted:

- From [anthropics/skills](https://github.com/anthropics/skills) at commit `c82f95bc` (2026-12-04), Apache License 2.0, copyright holder Anthropic, PBC: `docx`, `pptx`, `xlsx`, `pdf`, `frontend-design`, `theme-factory`. The Apache-2.0 files keep their licence inside this MIT repository; no file was modified. The `scripts/office/schemas/` folder (ISO/IEC 29500, ECMA-376 and Microsoft `.xsd` files, licence not stated upstream) was **not** redistributed. The Anthropic and Claude names and trademarks are not licensed (Apache-2.0 section 6).
- From [greensock/gsap-skills](https://github.com/greensock/gsap-skills) at commit `aed9cfd` (2026-04-21), MIT License, Copyright (c) 2026 GreenSock: `gsap-core`, `gsap-timeline`, `gsap-performance`. The GSAP library itself is not included and has its own terms.

Folders with unclear terms (fonts, GPL dependencies, trademarks, no licence file) were left out; reasons are in `skills/01-dev/cloud-native-ai/deliverable-formats/references/fallbacks-and-sources.md`.

## 11. 2026-12-10 security-audit consumption (ideas only)

Ideas from [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) (MIT License, Copyright (c) 2025-2026 Cloudflare, Inc.; commit `b76cf16`) were restated in this pack's own words in three references; no file or text was copied and none of its code or data is bundled:

- `skills/01-dev/engineering-security/interrogate/references/security-audit-method.md` and `security-attack-classes.md` (the `interrogate` SKILL.md itself is untouched);
- `skills/01-dev/cloud-native-ai/skill-creation-workflow/references/skill-effect-measurement-harness.md`.

The authors' cost and detection figures are theirs and are not verified here.

## 12. 2026-12-10 pack-original skill: `mermaid-diagram`

`documentation/mermaid-diagram` was synthesized from three of the repository owner's own skills, with the owner's consent, and checked against the upstream method: the official [Mermaid Chart VS Code extension](https://github.com/Mermaid-Chart/vscode-mermaid-chart) v2.8.4 (MIT License, Copyright (c) 2023 Mermaid Chart; `LICENSE` read on 2026-12-10). Ideas and syntax facts are restated in this pack's own words; nothing of the extension is bundled and its account-bound features are not replicated. Project-specific content of the owner's sources was left out. Details, verification and limits: `skills/documentation/mermaid-diagram/references/sources.md`.

## 13. 2026-12-10 restored skills: `database-audit` and the fundamentals audit

Both were pack-original skills removed in the 60-skill consolidation and are restored from the pack's own history (commit `337776b`, their last full version), with neighbour names re-pointed to current skills:

- `engineering-security/database-audit` is a standalone skill again; its area references are unchanged apart from the re-pointing, and `SKILL.md` no longer repeats the area steps.
- The fundamentals audit lives as references of `interrogate` (`fundamentals-audit-method.md`, `project-foundations-checklist.md`, `common-failure-scenarios.md`, `fundamentals-sources.md`, `fundamentals-trigger-evals.md`); the `interrogate` SKILL.md is untouched.

Their sources (a course handout and video, the Impeccable project under Apache-2.0, Kleppmann's essay) were restated in the pack's own words; provenance is in the two `sources` files.

## 14. 2026-12-10 restored skill: `database-diagnostics`

`engineering-security/database-diagnostics` merges the three engine skills (`postgres-diagnostics`, `sql-server-diagnostics`, `sqlite-diagnostics`) removed in the 60-skill consolidation, restored from the pack's own history (commit `337776b`). The shared rules are stated once in `SKILL.md`; each engine keeps one guide and its scripts. The per-version script copies were dropped where they differed only by a comment header (only the differing files remain under `pg16/`, `pg18/` and `sql2025/`; `sql2019` needs no folder). The scripts were written from official vendor documentation and the author's own material; third-party tools (First Responder Kit, Ola Hallengren, a third-party skill collection) were read for ideas only and no text was copied. Provenance is in each engine's `sources.md`.

## 15. 2026-12-11 foundation restored intact; per-skill map of the absorbed repositories

The 60 `pstack` skills keep the upstream `SKILL.md` text (`cursor/plugins` main). The only differences are the pack's own `description` line and mechanical link changes the category layout needs: a link to another skill becomes its name in backticks, and `../../docs/...` becomes `references/docs/...`. Everything the pack had written into those bodies moved to a pack-added `references/pack-synthesis.md` in the same skill, so nothing was lost and the core text is again the upstream one. Sections 3 and 6 describe earlier catalogs; the map below is the current home of every upstream skill of the absorbed repositories. Ideas restated in this pack's own words; MIT licences confirmed in each repository's `LICENSE`.

| Upstream skill | Current home |
|---|---|
| mattpocock `diagnosing-bugs` | `why` (`references/diagnosing-bugs.md`) |
| mattpocock `to-spec`, `to-tickets`, `triage`, `wayfinder`, `implement`, `implement-spec`, `setup-matt-pocock-skills`, `prototype`, `handoff`, `claude-handoff` | `poteto-mode` (`references/spec-to-ticket-flow.md`) |
| mattpocock `codebase-design`, `improve-codebase-architecture` | `architect` (`references/deep-modules-and-architecture-review.md`) |
| mattpocock `domain-modeling`, `grill-with-docs` | `principle-model-the-domain` (`references/pack-synthesis.md`) |
| mattpocock `grilling`, `grill-me`, `loop-me`, `to-questionnaire` | `sharpen` (`references/pack-synthesis.md`) |
| mattpocock `retro` | `reflect` (`references/pack-synthesis.md`) |
| mattpocock `wait-what` | `bro` (`references/pack-synthesis.md`) |
| mattpocock `wizard` | `setup-pstack` (`references/pack-synthesis.md`) |
| mattpocock `setup-ts-deep-modules` | `typescript-best-practices` (`references/pack-synthesis.md`) |
| mattpocock `git-guardrails-claude-code`, `retro` (pre-commit rule) | `correct` (`references/pack-synthesis.md`) |
| mattpocock `tdd` | `tdd` (`references/pack-synthesis.md` adds real-boundary, pre-agreed seams, anti-tautology & mock-drift rules) |
| mattpocock `teach` (personal HTML curriculum) | not adopted: `documentation/teach` is `pstack`'s code-explainer (`how` + `why`), kept distinct to avoid collision |
| mattpocock `software-factory` | `principle-foundational-thinking` (`references/pack-synthesis.md`) |
| mattpocock `ea` (formerly `chief-of-staff`) | `poteto-mode` (`references/pack-synthesis.md`) |
| mattpocock `writing-fragments`, `writing-shape`, `writing-beats`, `perfect-docs`, `pr` | `technical-writing` (`references/pack-synthesis.md`) |
| mattpocock `writing-for-agents` | `skill-creation-workflow` (`references/writing-for-agents-pointers-and-pruning.md`) |
| mattpocock `code-review` | `interrogate` (`references/pack-synthesis.md`, two-axis review) |
| mattpocock `research` | `why` (`references/pack-synthesis.md`) |
| mattpocock `ask-matt`, `scaffold-exercises`, `migrate-to-shoehorn` | not adopted: a persona router and tools specific to the author's own courses and library |
| ponytail `ponytail` | `principle-laziness-protocol` (`references/pack-synthesis.md`) |
| ponytail `ponytail-review` | `interrogate` (`references/pack-synthesis.md`, six review axes + boundary probing + `shortcut:` exemption) |
| ponytail `ponytail-audit` | `interrogate` (`references/repo-quality-audit.md`) & `principle-subtract-before-you-add` (`references/pack-synthesis.md`, consumer-evidence deletion) |
| ponytail `ponytail-debt` | `no-comments` (`references/pack-synthesis.md`) |
| ponytail `ponytail-gain` | `principle-subtract-before-you-add` (`references/pack-synthesis.md`, honesty boundary on savings claims) |
| ponytail `ponytail-task-to-pr` | `git-branch-and-pull-requests` (`references/pr-review-loop.md`) |
| ponytail `ponytail-help` | not adopted: a router for the ponytail skills; `poteto-help` routes this pack |
| cloudflare `security-audit` | `interrogate` references (section 11), with severity anchors, run profiles, repeat runs, organization context and fixes added on 2026-12-11 (`security-audit-method.md` section 9). Vendoring the full skill was considered and declined: it would duplicate the folded method in a second owner (about 78,000 words), and its scripts assume orchestration tooling (planners, gates, merge scripts) a skill alone does not provide (`security-audit-method.md` section 8) |
| anthropics/skills `doc-coauthoring` | `technical-writing` (`references/doc-coauthoring-workflow.md`), ideas only in own words: the upstream folder has no LICENSE file (read 2026-12-11, commit `c82f95bc`), and the repository README calls only "many" of its skills Apache-2.0 |
| anthropics/skills `canvas-design` | vendored unmodified as `canvas-design` (Apache-2.0, see its `UPSTREAM.md`); its `canvas-fonts/` folder is not redistributed (binaries with per-font OFL texts; restore steps in `UPSTREAM.md`). Replaces the 2026-12-10 "not vendored" decision recorded in `deliverable-formats` |
| greensock/gsap-skills `gsap-plugins` | vendored unmodified in `documentation/gsap-plugins` at commit `aed9cfd` (MIT License, Copyright (c) 2026 GreenSock; see `UPSTREAM.md`) |
| `self-improving-agent` (`alirezarezvani/claude-skills`, MIT) | folded clean-room into `reflect` (`references/memory-curation-and-graduation.md`, `references/pack-synthesis.md`) + pointer in `agent-rules-authoring` |
| `refactoring-guru` (`agent-rules-books` outline) | folded clean-room into `poteto-mode` (`references/smell-to-refactoring-catalog.md`, `references/pack-synthesis.md`); smell review stays in `interrogate` |
| `clean-code` (`agent-rules-books` outline) | folded clean-room into `architect` (`references/clean-code-and-readability.md`, `references/pack-synthesis.md`), reconciled with `principle-minimize-reader-load` |
| `using-superpowers` (`obra/superpowers`, MIT) | folded clean-room start-of-turn anti-rationalization discipline into `poteto-help` (`references/orchestration-and-routing.md`); TDD-for-skills stays in `skill-creation-workflow` |
| `docker-development` (`alirezarezvani/claude-skills`, MIT) & `podman` | rebuilt clean-room as `cloud-native-ai/docker-and-podman` with Python stdlib `scripts/container_lint.py` (Podman Quadlets verified via `docs.podman.io`) |
| `vercel-react-best-practices` (`vercel-labs/agent-skills`, no upstream LICENSE) | rebuilt clean-room as `engineering-security/react-nextjs-performance` (no copied text/code; React 19 & Next.js facts verified via `react.dev` / `nextjs.org`) |
| `ui-design-system` (`alirezarezvani/claude-skills`, MIT) | rebuilt clean-room as `documentation/ui-design-system` with Python stdlib `scripts/design_tokens.py` implementing W3C WCAG 2.1 contrast math |
| archify (tt-a1i, Apache-2.0; original by Cocoon AI) | `diagramming-systems` (`references/html-explainer-layout.md`), ideas restated in the pack's own words; the Node renderer, update check, brand marks and code-analysis module are not adopted (2026-12-18) |
| addyosmani/web-quality-skills `accessibility`, `performance`, `seo`, `core-web-vitals`, `best-practices`, `web-quality-audit` (MIT, Copyright (c) 2026 Addy Osmani, commit `afa8da94`) | Vendored as a set in `01-dev/web-quality/` with `LICENSE.txt` and `UPSTREAM.md` per skill. Changes, all listed in each `UPSTREAM.md`: cross-skill links turned into skill names (the pack rejects links that leave a skill folder) and the `best-practices` description narrowed to browser-side scope with a "Not for ... (use `interrogate`)" clause, so a search for a security audit still returns `interrogate` first (2026-12-18) |
| alirezarezvani/claude-skills `research/deepread` (MIT, Copyright (c) 2025 Alireza Rezvani, commit `40b19f3`) | Vendored in `06-second-brain/deepread/` with `LICENSE.txt` and `UPSTREAM.md`. Changes, listed in `UPSTREAM.md`: the cross-references to `meta-research`, `product-team/research-summarizer` and `notebooklm` (skills this pack does not ship) now name `web-research-agent`, `source-ingest` and `technical-writing` (2026-12-18) |
| Orchestra-Research/AI-Research-SKILLs `brainstorming-research-ideas`, `creative-thinking-for-research` (MIT, Copyright (c) 2025 Claude AI Research Skills Contributors, commit `773a529`) | Lens ideas (analogy transfer, constraint manipulation, negation, combination, abstraction laddering, adjacent possible) restated in own words with new examples in `reframe/references/ideation-lenses.md`; nothing copied. Not adopted: the research-paper workflow and the other frameworks. The pointer lives in `reframe/references/pack-synthesis.md` because `reframe` is a locked foundation skill (2026-12-18) |
| `rate-limiting` (origin and licence not found) and public standards | Ideas only from the unlicensed skill (nothing copied). `backend-and-api-engineering/references/rate-limiting.md` takes its numbers and headers from RFC 6585, RFC 9110 section 10.2.3, `draft-ietf-httpapi-ratelimit-headers-12` (an Internet-Draft) and the Stripe engineering post on rate limiters, all cited in `sources.md` (2026-12-18) |
| phuryn/pm-skills `pm-toolkit/skills/grammar-check` (MIT, Copyright (c) 2026 Pawel Huryn, commit `9af7bfd0`) | Restated in own words as `technical-writing/references/copyedit-report.md`; nothing copied (2026-12-18) |
| kostja94/marketing-skills `skills/content/translation` (MIT, Copyright (c) 2025 kostja94, commit `1fd979a0`) | Restated in own words as `technical-writing/references/translation-lifecycle.md`; the SEO and localization-strategy parts are not adopted (2026-12-18) |
| `research-proposal` (origin and licence not found) | Ideas only from a lead summary, nothing fetched or copied: `technical-writing/references/citation-integrity-gate.md` (2026-12-18) |
| `repo-onboarding` (tinh2/skills-hub-registry, no licence file) | Ideas only, own words: pin the onboarding page to a commit SHA, label each command VERIFIED, FAILED or NOT-RUN, detect a stale page by SHA. Folded into `technical-writing/references/codebase-and-api-docs.md` section 3; no new skill because `technical-writing` already owns onboarding docs (2026-12-18) |
| supabase/agent-skills `supabase-postgres-best-practices` (MIT, Copyright (c) 2026 Supabase, commit `c9be0e9`) | RLS policy performance, index types (GIN, BRIN, GiST, JSONB, full-text) and data-access patterns restated in own words in `database-audit/references/` (`rls-policy-performance.md`, `index-types-jsonb-and-text-search.md`, `data-access-patterns.md`). Schema, key, foreign-key, pagination, upsert and N+1 content was already covered and is not adopted; Supabase product notes are left out (2026-12-18) |
| `owasp` (tinh2/skills-hub-registry, no licence file) and the public OWASP Top 10:2025 | Ideas only from the unlicensed skill (no text, code or structure used); `interrogate/references/owasp-top10-checklist.md` is grounded in the public OWASP Top 10:2025 (owasp.org/Top10/2025, CC BY 3.0), no text copied; only the categories `interrogate` did not cover are added (2026-12-18) |
| davepoon/buildwithclaude `youtube-transcript` (MIT, Copyright (c) 2025 davepoon, commit `492a1ef`) | Not adopted as a skill. Its security pattern (transcript is untrusted data, consent before sending an e-mail, key from the environment) is restated in own words in `skill-creation-workflow/references/example-untrusted-transcript-provider.md`; the source-URL cache rule is a pack addition (2026-12-18) |
| `prompt-engineering` (tinh2/skills-hub-registry, no licence file) | Ideas only, own words, nothing copied: `agent-rules-authoring/references/prompt-patterns.md` (prompt and rule structure, examples versus rules, constraint phrasing, output contracts, test by eval) (2026-12-18) |
| `skill-finder` (tinh2/skills-hub-registry, no licence file) | Ideas only, own words: a resumable-orchestration section in `poteto-mode/references/pack-synthesis.md` (per-stage ledger, hand-off note, an ambiguous result is never a success, one retry then pause). The routing part is left to `poteto-help`; the `poteto-mode` foundation `SKILL.md` is untouched (2026-12-18) |
| morluto/rea `reverse-engineer-anything` (MIT, Copyright (c) 2026 morluto; `main` archive of 2026-12-19, package version 7.1.0, no commit id in the archive) | Vendored unmodified in `01-dev/reverse-engineering/reverse-engineer-anything/` with `LICENSE` and `UPSTREAM.md`. The setup and environment knowledge that skill leaves to the product docs is in the pack-original `rea-setup-and-environment` (2026-12-19) |
| morluto/rea `rea-analysis-optimization`, `rea-artifact-format`, `rea-bug-fix`, `rea-changelog-update`, `rea-ci-tests-audit` | Not adopted: maintainer skills for developing the REA product itself; product-specific procedures belong in the product's own repository (2026-12-19) |
| morluto/rea `rea.tools` site (i18n, SEO, Cloudflare Worker) | Not adopted: product website maintenance, no task of this pack fails without it (2026-12-19) |
| storytold/craft-anything `crates/setup/src/skill.md`, the skill the product installs (MIT OR Apache-2.0; texts in `LICENSE-MIT` and `LICENSE-APACHE`; `main` archive of 2026-12-19, no commit id) | Vendored unmodified as `01-dev/reverse-engineering/craft-anything/` (the file renamed to `SKILL.md`, bytes identical) with both licence texts and `UPSTREAM.md`. Not included: the rest of the repository, the upstream `NOTICE` file and per-asset licences, and the ArtCraft brand and raven icon, which are not open source (2026-12-19) |
| morluto/rea documentation and source (install, client configuration, CLI, doctor, providers, limits; MIT, Copyright (c) 2026 morluto; read 2026-12-19, package 7.1.0) | Facts restated in own words as the pack-original `reverse-engineering/rea-setup-and-environment` (install, register, boot, verify, diagnose, update and uninstall REA, plus the external engines it needs), with `scripts/check_env.py` written for the pack. No REA text block or script copied; product error strings kept only as short identifiers. IDA, Hopper and JEB are commercial and are not provided or bypassed (2026-12-19) |
| storytold/craft-anything documentation, setup crate and CLI source (MIT OR Apache-2.0; read 2026-12-19, `main` archive, no commit id) | Facts restated in own words as the pack-original `reverse-engineering/craft-anything-setup-and-operation` (install, configure, connect, verify, operate and remove the tool, with the safety and supply-chain review owed first), with `scripts/check_env.py` written for the pack. No file, prompt or table copied; quotes of at most about 15 words. Not used: fonts, icon set, vendored crates, `CONTRIBUTORS.md` and the ArtCraft brand (2026-12-19) |
| storytold/craft-anything rebuild loop (Study, Build, Check, Refine until Ready), spend and limits, stacks and toolchains (MIT OR Apache-2.0; read 2026-12-19, `main` archive, no commit id) | Facts restated in own words as the pack-original `reverse-engineering/craft-anything-rebuild-workflow`, with `scripts/check_toolchains.py` written for the pack. No file, prompt or table copied. Not used: fonts, icon set, vendored crates and the ArtCraft brand (2026-12-19) |
| morluto/rea guides on differential verification with an external oracle, reconstruction obligation ledgers, the testing guide and game-reconstruction method notes (MIT, Copyright (c) 2026 morluto; read 2026-12-19) | Method ideas restated in own words in `codebase-migration-protocol` (`references/oracle-verification.md`): seal before reveal, zero tolerance, test the oracle with deliberate failures, vacuous passes, stale proof, reporting. The worked float-literal failure and the obligation-ledger rules are kept in one home, `clean-room-reimplementation`, which the file points to. No text or code copied; third-party case-study material (GPL, BSD or proprietary parts) not used (2026-12-19) |
| morluto/rea game-reconstruction method notes and obligation-ledger reference (MIT, Copyright (c) 2026 morluto), storytold/craft-anything clean-room mode and rebuild notes (MIT OR Apache-2.0); read 2026-12-19 | Method ideas restated in own words as the pack-original `reverse-engineering/clean-room-reimplementation` (licence triage, observable contract, golden baseline, observer and builder separation, sealed oracle tested with deliberate failures, obligations ledger, stop limits), with `scripts/seal_oracle.py` written for the pack. Not legal advice. No text or code copied; case-study code, brand assets and fonts not used (2026-12-19) |
| storytold/craft-anything `crates/ai/src/cli_agents/` (runner, adapters, ACP client, grants table), key handling, spend and failure modules (MIT OR Apache-2.0; production code read 2026-12-19) | Interfaces and ideas restated in own words as the pack-original `cloud-native-ai/headless-agent-driving` (drive a coding-agent CLI as an unattended subprocess: headless invocation, approval routing, grants, flag verification, secrets, spend guards, supervision), with `scripts/check_agents.py` written for the pack. No code, prompt wording, price table or model list copied; the approval-disabling flags the source uses for some agents are documented as hazards, never as recipes. The ArtCraft brand is not used (2026-12-19) |
| morluto/rea tool-design guide, limits and recovery reference, MCP contract reference and client configuration guide (MIT, Copyright (c) 2026 morluto; read 2026-12-19) | Design ideas restated in own words in `mcp-server-architect` (`references/evidence-returning-tools.md`): one contract for tool, CLI and guide, summary first and paging under a delivery budget, typed errors, coverage and absence, untrusted-content marker, hot and cold catalogs, client tool-count caps, effect-derived annotations. Tool and field names, per-client paths and version numbers not adopted; client caps not re-verified against the clients' own docs (2026-12-19) |
| morluto/rea setup, doctor and uninstall layers (MIT); storytold/craft-anything setup crate and its installed skill text (MIT OR Apache-2.0); read 2026-12-19 | Operations ideas restated in own words in `mcp-server-architect` (`references/safe-client-config-merge.md`): plan-first registration, ownership by saved launcher, absolute launcher, exclusive backup, atomic write, read-back and restore, uninstall of owned entries only, the repair-command trap. Client path tables and code not adopted (2026-12-19) |
| affaan-m/ECC v2.2.3 `deep-research`, `research-ops`, `scientific-thinking-literature-review` (MIT, Copyright (c) 2026 Affaan Mustafa, commit `c05b2d6`) | `web-research-agent` (`references/research-method.md`, `report-and-ledger.md`, `systematic-review-protocol.md`), own words (2026-12-22) |
| `web-research-agent.skill` 2.0 package (supplied by the maintainer; package licence not stated; its `reach.py` adapts Agent-Reach, MIT, Copyright (c) 2025 Agent Eyes) | Merged into `web-research-agent`, ideas only; `scripts/check_research_ledger.py` written for the pack. Not adopted: `reach.py`, `check_report.py`, the Agent Reach CLI and hosted connector (security review in the skill's `sources.md`) (2026-12-22) |
| affaan-m/ECC v2.2.3 `architecture-decision-records`, `living-docs-governance` (MIT) | `technical-writing` (`references/adr-and-living-docs.md`), own words; `architect` points to it (2026-12-22) |
| affaan-m/ECC v2.2.3 `loop-design-check`, `agent-introspection-debugging`, `santa-method` (dual-reviewer gate only) (MIT) | `poteto-mode` (`references/agent-loops-design-and-recovery.md`), own words (2026-12-22) |
| affaan-m/ECC v2.2.3 `context-budget`, `strategic-compact`, `iterative-retrieval` (MIT) | `principle-guard-the-context-window` (`references/resident-context-and-retrieval.md`), own words (2026-12-22) |
| affaan-m/ECC v2.2.3 `agent-architecture-audit` (MIT; its frontmatter names `oh-my-agent-check` as origin, not checked) | `ai-evals` (`references/agent-stack-layer-audit.md`), own words (2026-12-22) |
| affaan-m/ECC v2.2.3 `contract-first`, `database-migrations`, `click-path-audit`, `scientific-thinking-scholar-evaluation` (MIT) | `backend-and-api-engineering` (`references/consumer-first-contract-change.md`), `database-audit` (`references/expand-contract-migrations.md`), `interrogate` (`references/click-path-audit.md`), `technical-writing` (`references/scholarly-work-review-rubric.md`) | Own words, ideas only, 2026-12-22 second pass. The `database-migrations` text follows a later upstream revision that corrected its lock and rewrite claims; ORM command sections not adopted |
| storytold/craft-anything nightly packaging, signing scripts, release tests and workflow files (MIT OR Apache-2.0); morluto/rea CI pins, scripts and testing guide (MIT, Copyright (c) 2026 morluto); read 2026-12-19 | Release-pipeline ideas restated in own words in `github-actions-security-and-ci` (`references/three-role-signing.md`): build without secrets, sign without building, verify without secrets, mutation tests that prove the split, per-download SHA-256 pins and publish hygiene, review points. Certificate subjects, key fingerprints, team ids, account names, branding and code not adopted; no pipeline was run (2026-12-19) |
| affaan-m/ECC (hooks, install profiles) and agy-fast (Antigravity plugin), both MIT; ideas restated, no code copied | `agent-harness-setup` (own skill) |

## 16. Upstream Reference Mirrors & Unlicensed Local Backup

- Verified MIT skill trees from `cursor/plugins` (`pstack/skills`, 60 skills), `DietrichGebert/ponytail` (7 skills), `mattpocock/skills` (39 skills in current pinned mirror) and `affaan-m/ECC` (`skills/`, pinned to tag `v2.2.3`; reference mirror only: no ECC file is vendored into `skills/`, ideas restated per section 20) are mirrored with their `LICENSE` files and pinned commit SHAs under `upstream/` (`upstream/upstream.lock.json`), kept isolated from `skills/` and validated by `scripts/upstream_sync.py` (`--check-lock`, `verify-foundation`, `--selftest`).
- `MarinaWyss/evaluating-ai-systems` still carries no `LICENSE` file (`null`), so its files are **excluded** from the public repository and backed up locally inside git-ignored `.upstream-local/` (`python scripts/upstream_sync.py sync --include-local`) and privately at `Kitsune-27295/evaluating-ai-systems-mirror` (`private: true`); clean-room theoretical syntheses live in `skills/01-dev/cloud-native-ai/ai-evals/references/`.

## 17. Scoped Reorganization (`01-dev` + `NN-*`), Sub-MCP Fleet & 57-Skill Consolidation

All 83 existing development skills remain preserved under `skills/01-dev/`, while non-development scopes (`02-media-and-video`, `03-game-dev`, `04-cad-and-3d`, `05-product-and-ops`) sit at top level inside `skills/` and are served independently by parameterized sub-MCP entrypoints (`bin/mcp-server.mjs --scope <NN-...>` and `bin/mcp-<NN-...>.mjs`).

The 57 reviewed skills were processed sequentially via `skill-creation-workflow` (clean-room own wording, no external unverified script assumptions or broken links):

| Submitted Skill(s) | Disposition in `Dev.-DBs-Skills` |
|---|---|
| `senior-backend`, `backend-development`, `api-scaffold`, `senior-fullstack`, `django-python`, `replica-architect` | Synthesized clean-room into `01-dev/architecture/backend-and-api-engineering` |
| `migrate-to-rust` (methodology) + `rust-best-practices` | Generalized migration method created as `01-dev/architecture/codebase-migration-protocol`; Rust idioms & LLVM PGO placed in `01-dev/engineering-security/rust-best-practices` |
| `remotion-docs` (official-docs lookup methodology) | Generalized clean-room into `01-dev/documentation/official-docs-research` (plus `.md`/search notes for `motion-graphics`) |
| `archify`, `draw-io-diagram-generator` | Synthesized clean-room into `01-dev/documentation/diagramming-systems` |
| `dotnet-best-practices`, `mvvm-toolkit` | Synthesized clean-room into `01-dev/engineering-security/dotnet-csharp-patterns` |
| `java-springboot` | Rebuilt clean-room as `01-dev/engineering-security/spring-boot-java` |
| `github-actions-hardening`, `github-actions` | Synthesized clean-room into `01-dev/engineering-security/github-actions-security-and-ci` |
| `github`, `git-commit`, `prepare-pr`, `finishing-a-development-branch` | Synthesized clean-room into `01-dev/workflow-mattpocock/git-branch-and-pull-requests` |
| `clean-architecture`, `improve-codebase-architecture`, `common-architecture-audit`, `architecture-designer` | Folded non-overlapping structural/NFR checks into `01-dev/architecture/architect/references/pack-synthesis.md` |
| `hunt-captcha-bypass` (defensive server checks only), `requesting-code-review`, `understand-diff`, `the-judge`, `code-review-and-quality`, `open-code-review` | Offensive CAPTCHA bypass rejected per safety guardrails; defensive server checks & consolidated PR review gates folded into `01-dev/engineering-security/interrogate` (`references/security-attack-classes.md`, `references/pack-synthesis.md`) |
| `code-documentation`, `acquire-codebase-knowledge`, `github-deep-research` | Folded repo onboarding & API reference checklist (`[TODO]`/`[ASK USER]`) into `01-dev/documentation/technical-writing/references/codebase-and-api-docs.md` |
| `brainstorming`, `writing-plans`, `egm-draft`, `kiro-spec-driven`, `code-to-prd` | Folded critique-first stress-testing, EARS `WHEN/SHALL`, and route/mock inventory gates into `01-dev/workflow-mattpocock/sharpen/references/pack-synthesis.md` |
| `agy-delegate`, `automation-builder`, `web-design-reviewer` | Folded into `poteto-help` (`antigravity.md`), `automate-me` (`pack-synthesis.md`), and `ui-design-system` (`visual-verification-checklist.md`) |
| `ffmpeg`, `svg-character-animation`, `motion-graphics`, `image`, `imagegen` | Rebuilt clean-room under `02-media-and-video/` (`ffmpeg`, `svg-character-animation`, `motion-graphics`, `raster-image-workflows`) |
| `animations` (`phaser`) | Rebuilt clean-room under `03-game-dev/phaser-animations` |
| `freecad-scripts` | Rebuilt clean-room under `04-cad-and-3d/freecad-python-scripting` |
| `capture`, `meeting-minutes`, `founder-plan`, `launch-strategy`, `common-store-changelog` | Rebuilt clean-room under `05-product-and-ops/` (`brain-dump-capture`, `meeting-minutes`, `product-launch-and-store-notes`) |
| `youtube-full`, `supermemory`, `google-ads-api-mcp-setup`, `reverse-engineer-anything` | Not admitted to pack: first three are single-vendor proprietary API/MCP setup guides failing portable admission criteria; `reverse-engineer-anything` is already served externally by the dedicated `rea` plugin/MCP ecosystem |

## 18. Centralized Ecosystem Skills (`01-dev/workspace-ecosystems`, `06-second-brain`, `07-narrative-vault`)

- **Workspace & Ecosystem Ops (`01-dev/workspace-ecosystems`):** migrated `package-authoring`, `verify-cap`, and `workspace-ops` from `Novo` (`capability-ecosystem`) plus `component-authoring`, `ecosystem-ops`, and `verify-nv` from `narrative-vault-ecosystem` (`meta` profile).
- **Second Brain & Shared Vault Workflows (`06-second-brain`):** migrated `json-canvas`, `obsidian-bases`, `obsidian-markdown`, `second-brain-harness`, `verify-sb`, and `weak-signal-synthesizer` from `Second_Brain-Template-Framework`, and unified `document-architect`, `source-ingest`, and `web-research-agent` across `Second_Brain-Template-Framework` and `narrative-vault-ecosystem`.
- **Narrative Vault (`07-narrative-vault`):** migrated all 19 narrative/storytelling skills from `narrative-vault-ecosystem` (`vault` profile) so all three consumer repositories seed their `.agents/skills/` and `.claude/skills/` directly from `Dev.-DBs-Skills`.

## 19. 2026-12-18 review of a 57-skill external candidate list

A list of 57 published skills (two entries named `youtube-transcript` from different origins) was read against the pack. Licences were checked with the repository licence endpoint on 2026-12-18; each skill was read in its origin repository, not only in the list.

| Disposition | Skills | Basis |
|---|---|---|
| Already covered by a pack skill, nothing added | `pptx`, `docx`, `xlsx`, `canvas-design`, `theme-factory`, `doc-coauthoring`, `ui-design-system`, `web-research-agent`, `code-review`, `diagram`, `skillify`, `skill-writer`, `markitdown`, `research-lookup` | Existing owners (see section 15 for the vendored `anthropics/skills` folders). `doc-coauthoring` has no licence file upstream, so nothing was taken from it |
| Vendored, MIT | `accessibility`, `performance`, `seo`, `core-web-vitals`, `best-practices`, `web-quality-audit` | Section 15 row for `addyosmani/web-quality-skills` |
| Vendored, MIT | `deepread` | Section 15 row for `alirezarezvani/claude-skills` |
| Not adopted: vendor product, paid third-party API or outside the pack's scope | `perplexity-search`, `you-web-search`, `youtube-research`, `youtube-transcript` (both), `app-store-publish`, `unsloth`, `autogpt-agents`, `langchain`, `model-pruning`, `moe-training`, `web-artifacts-builder`, `workflow-builder`, `workshop-generator`, `course-builder`, `social-media-manager`, `financial-analyst`, `internal-comms`, `unit-test`, `getting-started`, `quickstart` | Nothing copied. The security pattern of one `youtube-transcript` (untrusted transcript, consent before sending an e-mail or key) is the only idea reused; see its row in section 15 |
| Not adopted: vendor brand | `brand-guidelines` | Product-brand content; the pack carries no vendor brand names in skill names |
| Ideas only, own words, no text or code taken | `research-proposal`, `rate-limiting`, and the `tinh2/skills-hub-registry` skills read for method (`owasp`, `repo-onboarding`, `skill-finder`, `prompt-engineering`) | No licence file or no origin found. Each reuse is a section 15 row naming the pack skill that absorbed it |

`broken-links` was read and not folded in this round: no gap was shown against the existing `technical-writing` references (not verified line by line). Reuse of `supabase-postgres-best-practices`, `brainstorming-research-ideas`, `creative-thinking-for-research`, `grammar-check` and `translation` (all MIT) is restated in the pack's own words and recorded as separate section 15 rows with the upstream commit.

## 20. 2026-12-22 ECC v2.2.3 synthesis and the `web-research-agent` merge (ideas only)

The 293 `SKILL.md` files of the pinned mirror `upstream/ecc/skills/` (affaan-m/ECC tag `v2.2.3`, commit `c05b2d6`, MIT License, Copyright (c) 2026 Affaan Mustafa) were classified by frontmatter against the pack: 12 complements folded in, 4 complements deferred (`contract-first`, `scientific-thinking-scholar-evaluation`, `database-migrations`, `click-path-audit`), 78 duplicates of an existing owner, 199 out of scope (ECC product tooling, a single language or framework, or a domain such as healthcare, finance, logistics or networking). No gap needed a new skill. The 12 complements and the supplied `web-research-agent.skill` package were read in full and restated in this pack's own words; no ECC paragraph, table or code block and no package text or script was copied. Homes are the section 15 rows dated 2026-12-22; per-skill provenance is in each skill's `references/sources.md` or `references/trigger-evals.md`.


Second pass (2026-12-22): the 4 deferred complements above were folded in as references (see the section 15 row dated 2026-12-22). With the 12 first-pass complements, 16 of the 293 skills are now absorbed; no new skill folder was created.

## 21. 2026-12-23 external audit folded into existing skills

No new skill and no changed description. Own words; no code or text copied.

| Source | Licence | Home |
|---|---|---|
| `mksglu/context-mode` | Elastic License 2.0: ideas only | `principle-guard-the-context-window` (`references/tool-output-offload.md`) |
| `thedotmack/claude-mem` | Apache-2.0 | `principle-guard-the-context-window` (`references/context-harness-and-rag.md`); the system itself not adopted |
| `pbakaus/impeccable` | Apache-2.0 | `ui-design-system` (`references/visual-verification-checklist.md`); engine not adopted |
| `obra/superpowers` | MIT | `poteto-mode` (`references/implementer-reviewer-handoff.md`) |

Second pass, same day: tool input limits went to `mcp-server-architect` (`references/evidence-returning-tools.md`), index invariants to `ai-evals` (`references/components-and-agents.md`), outbound request and archive contracts to `interrogate` (`references/security-attack-classes.md`), and the shared-workspace observations, from our own container trial, to `docker-and-podman` (`references/dockerfile-and-compose.md`). The defects behind them were seen in `openclaw`, `firecrawl-mcp`, `context-mode`, `blinko` and `open-notebook` (ideas only).

## 21. 2026-12-28 upstream mirrors: superpowers, chrome-devtools-mcp, markitdown

Reference copies under `upstream/`, not served and not installed: `obra/superpowers` (MIT, Copyright (c) 2025 Jesse
Vincent), `ChromeDevTools/chrome-devtools-mcp` (BSD-3-Clause, Copyright (c) The Chromium Authors) and
`microsoft/markitdown` (MIT, Copyright (c) Microsoft Corporation). Each folder keeps the upstream `LICENSE`.

## 22. 2026-12-28 skill frameworks folded into `skill-creation-workflow` (ideas only)

`obra/superpowers` (MIT, Copyright (c) 2025 Jesse Vincent) and `cursor/plugins` pstack (MIT) informed
`references/skill-frameworks.md` and `references/discipline-skills.md`, restated in new words. Per-skill findings:
[docs/explanation/agent-framework-audit.md](docs/explanation/agent-framework-audit.md).

## 23. 2026-12-28 unlicensed source as a submodule

`MarinaWyss/evaluating-ai-systems` has no licence. `upstream/evaluating-ai-systems` is a git submodule pointer to the GitHub
fork `Kitsune-27295/evaluating-ai-systems`: this repository contains its address and commit, and none of its content.

## 24. 2026-12-28 foundation skills

Thirteen skills in `skills/` were synthesised, in new words, from `obra/superpowers` (MIT, Copyright (c) 2025 Jesse
Vincent) and `cursor/plugins` pstack (MIT, Copyright (c) 2026 Lauren Tan). Each skill lists its sources in
`references/sources.md`.

## 25. 2026-12-28 enrichment of the foundation (ideas only)

| Upstream skill | Now in |
|---|---|
| ecc `security-review`, ponytail `ponytail-review` | `reviewing-changes` |
| ecc `intent-driven-development`, `contract-first` | `designing-changes` |
| ecc `error-handling`, ponytail `ponytail`, mattpocock `codebase-design` | `engineering-principles` |
| mattpocock `diagnosing-bugs` | `principle-fix-root-causes` |
| chrome-devtools-mcp skills (BSD-3-Clause, The Chromium Authors) | `verifying-work` |
| ecc `database-migrations` | `principle-migrate-callers-then-delete-legacy-apis` |
| mattpocock `pr`, `handoff` | `shipping-changes`, `poteto-mode` |

MIT sources: ecc (Affaan Mustafa), ponytail (DietrichGebert), mattpocock/skills (Matt Pocock); licences in `upstream/`.
What was not adopted: [integration matrix](docs/explanation/integration-matrix.md).

## 26. 2026-12-28 full read of ECC (MIT)

All 293 skills of `upstream/ecc` (MIT, Copyright (c) 2026 Affaan Mustafa) were read. 26 mechanisms were restated in this
library's own words; no text or script was copied. Sources per skill: each `references/sources.md`; verdicts:
`docs/explanation/ecc-triage.md`.

## 27. 2026-12-28 full read of the other upstream repositories and the archive

Every file was read. The additions restate mechanisms in this library's own words from `upstream/agy-fast` (MIT),
`upstream/chrome-devtools-mcp` (BSD-3-Clause), `upstream/markitdown` (MIT, Microsoft), `upstream/pstack`,
`upstream/superpowers`, `upstream/ponytail`, `upstream/mattpocock-skills` (MIT) and `archive/`. Nothing was taken from
`upstream/evaluating-ai-systems`. Sources per skill: each `references/sources.md`.

## 28. 2026-12-28 full parity with pstack and superpowers (MIT)

Every rule of the two sources was carried into `skills/` in this library's own words. Scripts were vendored, with
changes, where portable: `skills/designing-changes`, `executing-plans`, `formal-verification`, `poteto-mode`,
`principle-fix-root-causes`, `shipping-changes` and `skill-creation-workflow`, each with `scripts/UPSTREAM.md` holding
the source path, the changes and the licence text. Copyright (c) 2025 Jesse Vincent (superpowers), 2026 Lauren Tan
(pstack). Rule-by-rule record: `docs/parity/ledger.tsv`.

## 29. 2026-12-28 domain packs

`packs/` holds skills rewritten in this library's words from sources left out of the core; no file was copied from
them. Per skill sources and licences: each `references/sources.md`; per source destination: `docs/packs/ledger.tsv`.

- `upstream/ecc` (MIT, Copyright (c) 2026 Affaan Mustafa).
- `upstream/mattpocock-skills` (MIT), `upstream/chrome-devtools-mcp` (BSD-3-Clause, The Chromium Authors),
  `upstream/ponytail` (MIT).
- `archive/skills` (MIT, this repository), including folders that came from third parties under their own licences:
  `anthropics/skills` (`docx`, `pptx`, `xlsx`, `pdf`, `frontend-design`, `theme-factory`, `canvas-design`,
  Apache-2.0, Anthropic, PBC; see section 15 onwards), the GSAP skills, web-quality skills and reverse-engineering
  folders (MIT or Apache-2.0, as their own licence files state).
