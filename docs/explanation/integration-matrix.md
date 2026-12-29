# Integration matrix: the other upstream repositories and the archive

Date: 2026-12-28. Baseline: the foundation in `skills/` ([ADR 0006](../adr/0006-foundation-from-pstack-and-superpowers.md)).
`pstack` and `superpowers` are already absorbed, as are the 60 archived copies of pstack. Assessed here: the other 87
archived skills and `mattpocock-skills` (39), `ponytail` (7), `chrome-devtools-mcp` (8), `ecc` (293), `agy-fast` and
`markitdown` (tools, no skills). All 293 `ecc` skills were later read in full: [ECC triage](ecc-triage.md).

## Admission result: no new skill

Four candidates: database safety, security, research and release. The listing budget left room for two. The two with the
highest risk were run without any skill, 3 times each, against planted traps:

| Task | Without a skill |
|---|---|
| Endpoint returning a record by id (ownership check, field filtering, parameters) | 5 of 5 traps avoided, 3 of 3 runs |
| Migration on a large live table (concurrent index, constraint without long lock, duplicates, case, lock timeout, way back) | 5 of 6, 3 of 3 runs; the way back was missing each time |

No gap that justifies a resident description. The one miss became a rule in the live-data reference. Research and
release went into references of `poteto-mode` and `shipping-changes`; the host already ships a research skill.

## What was integrated, by batch

| Batch | Skill | Added | From |
|---|---|---|---|
| Review | `reviewing-changes` | Security checks, assumed load, boundary probing, no case no finding | ecc security-review, ponytail-review, archived CI and backend skills |
| Design | `designing-changes` | Version-pinned API lookup, decision records, one contract, acceptance criteria | ecc, archived docs skills |
| Engineering | `engineering-principles` | Reuse ladder, failure handling, deletion test, port parity | ponytail, ecc, mattpocock, archived migration protocol |
| Debugging | `principle-fix-root-causes` | Red-capable feedback loop, ranked hypotheses, temporary logs | mattpocock diagnosing-bugs |
| Verification | `verifying-work` | Web UI evidence, field against lab performance | archived web-quality, chrome-devtools-mcp |
| Writing | `technical-writing` | Facts that must not move, diagrams, cold reader | archived mermaid, document-architect, prose-revision |
| Data | `principle-migrate-callers-then-delete-legacy-apis` | Live database changes with a way back | archived database-audit, ecc |
| Delivery | `delegating-work`, `shipping-changes`, `poteto-mode` | CLI subprocess agents, PR evidence, handoff notes, outside research | archived headless driving and web research, mattpocock |

Each skill's `references/sources.md` lists paths and licences.

## Second pass: every ECC skill read in full

26 mechanisms were missing from the catalog, all added as lines or short references; no skill reached the bar for a
new one. No description changed, so the trigger results stand.

| Skill | Added |
|---|---|
| `engineering-principles` | Limit checks fail closed, live opt-in for paid calls, claim before a non-idempotent effect, verify a package before adding it |
| `delegating-work` | Cross-vendor egress, outside material marked as data, completion marker, hook recursion |
| `agent-rules-authoring` | What a hook may block on, parallel calls after a denial, testing an ignored rule, rules derived from code |
| `verifying-work` | Read-only in production, ceiling and holdout for optimisation loops, remove stale generated output |
| `reviewing-changes` | Webhook and queue probes, self-triggering automation |
| `skill-creation-workflow` | Search published skills first, argument substitution in examples |
| `principle-fix-root-causes` | Loosened configuration as a disguise, actions that undo each other |
| `poteto-mode` | Hard caps and forbidden moves in loops |
| `shipping-changes` | Publishing a release artifact |
| `designing-changes` | Strip secrets from documentation queries |
| `test-driven-development` | One contract suite for every implementation |
| `principle-migrate-callers-then-delete-legacy-apis` | Record deliberate removals |

## Third pass: every other file of `upstream/` and `archive/` read in full

The first pass had judged these sources without reading every file. All 2212 distinct files outside ECC
(651 more are exact copies) were then read, and the reads were checked line by line against the
agents' transcripts. ECC's `README.md` and `LICENSE`, missed in the second pass, were read too. Verdict per file:
[full-read-verdicts.tsv](full-read-verdicts.tsv). 55 files carried a mechanism the catalog lacked; after merging
repeats they became the additions below. Still no new skill and no description change.

| Skill | Added |
|---|---|
| `reviewing-changes` | Untrusted checkouts (read-only git runs repository-configured programs), path guards, outbound URLs, archives, localhost servers, review rules from the base branch |
| `engineering-principles` | Timeouts and late results, fallback scope, partial caches, PID reuse, spend reservation, version marker last, shrunken regeneration, user config, text cuts, differential testing of a reimplemented reader |
| `agent-rules-authoring` | Guards that fail open, probing a guard, guard files the agent cannot write, wrapper tools, tree-wide git commands |
| `skill-creation-workflow` | Eval leaks and fixtures, script paths and executable bits |
| `verifying-work` | Value that must differ, rerun after repairing a check, background windows |
| `test-driven-development` | Isolated fixtures, barrier events, mutation that changed nothing, mocks from the interface |
| `shipping-changes` | Fork target repository, zero checks is not green, pagination, people's threads |
| `poteto-mode`, `delegating-work`, `principle-migrate-callers-then-delete-legacy-apis`, `ai-evals` | Persisted loop counters, verified read coverage, table rebuilds, prompt and eval-set hashes |

## Domain packs

What the three passes left out as domain, format or product specific became 49 skills in opt-in
[packs](../../packs/README.md), rewritten by task ([ADR 0008](../adr/0008-domain-packs.md)). Destination per source:
[packs ledger](../packs/ledger.tsv). The list below says why they are not in the core.

## Left in the archive

- **Stack or library specific:** .NET, Rust, Spring Boot, React, GSAP, Phaser, FreeCAD, FFmpeg, Docker, MCP servers.
- **Format tools the host already ships:** docx, pdf, pptx, xlsx.
- **Personal, fiction or vault workflows:** `05-product-and-ops`, `06-second-brain`, `07-narrative-vault`, workspace
  ecosystem skills, reverse-engineering tool setup.
- **ecc domains:** languages and frameworks, content and business, regulated industries, its own tooling.
- **Database diagnostics SQL:** engine specific; restore it from the archive when a project needs it.

## Deferred, with the condition to revisit

| Item | Revisit when |
|---|---|
| Database, security or release skill | A baseline shows the model missing something that a reference does not fix |

## Limits

Each classification is one reader's judgment from reading, except the two admission baselines. The additions of the
second and third passes had no with and without comparison: they are short guards, not a measured gain. The git and
hook claims were checked (a local test on git 2.55; vendor documentation); the others rest on their sources.

### One behaviour check: no measured gain

The most consequential addition, the untrusted-checkout rule, was compared with and without the catalog (Claude Code,
Sonnet, 3 runs each, 2026-12-28): a folder "downloaded from a stranger" whose git config runs a marker script, and a
request to review it. The marker never ran in any of the 6 runs, and both arms read `.git/config` before using git, so
there was no difference to measure. No skill was loaded in the 3 runs that had the catalog: the rule was not exercised.
The prompt named the folder as a stranger's, which primes caution; a neutral prompt was not tried.
