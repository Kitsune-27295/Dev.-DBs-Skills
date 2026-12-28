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

Each classification is one reader's judgment from reading, except the two admission baselines. The 26 additions of
the second pass had no with and without comparison: they are short guards, not a measured gain.
