---
name: skill-creation-workflow
description: "Owns the lifecycle of an Agent Skill (SKILL.md), sets of skills that work as one, and agentskills.io spec facts: intent and baseline, admission, folder design, trigger-focused description, validation, trigger and output evals, packaging, redundancy review, maintenance and retirement, client implementation, runtime, approval and supply chain. Not for instruction files (`agent-rules-authoring`), context-window curation, skill routing, or model/budget setup. Use when asked to create, write, scaffold, test, tune the description of, package, publish, install or port a skill, prune its wording, keep it in sync with code, retire it, choose its kind or output format, chain skills into a workflow or agent framework with subagents and handoffs, fix a rule agents skip, decide whether something should be a skill, check what the spec allows (name length, frontmatter keys, 500 lines), explain why an installer skips a skill (YAML), add skills support to an agent, or audit third-party skills."
---

# Skill Creation Workflow

One idea: **a skill is shipped like code: define the behavior it must change, measure it against a no-skill baseline, keep it small, and test its trigger separately from its output.** Every specification number lives in exactly one file, [references/skill-spec-and-authoring-rules.md](references/skill-spec-and-authoring-rules.md); this file gives the order of work and points there. Sources, retrieved statuses and unverified claims: [references/sources.md](references/sources.md).

> **Scope boundary:** instruction files: `agent-rules-authoring`.

## Use cases

| Task or symptom | Go to |
|---|---|
| "Create / scaffold / write a skill for X" | Steps 1 to 3, then the checklist |
| "Is this worth a skill, or a rule or hook?" | Admission (step 2) |
| "Why doesn't my skill trigger?" / "tune the description" | Description (step 4), then the trigger-eval reference |
| "How long can the name / description / body be? Which frontmatter keys?" | Spec reference (single owner) |
| "Does the skill beat no skill? Compare two versions" | Evaluate (steps 7 and 8) and the isolation checklist |
| "Package / install / port to Codex, Claude.ai, API, Antigravity" | Package (step 9) and the host-paths reference |
| "Host skills or add skills support to an agent" / "is this third-party skill safe?" | Runtime, client implementation and supply chain (step 10) |
| "Our skill pack has overlapping rules" | Redundancy review (step 11) |
| "Keep this skill in sync with the code" / "retire or rename a skill" / "is this lesson worth a skill edit" | Maintain (step 11) and the lifecycle reference |
| "Make these skills work as a workflow / agent framework", "delegate to subagents", "why doesn't the next stage start?" | [references/skill-frameworks.md](references/skill-frameworks.md) |
| "The agent knows the rule and skips it" or obeys it the wrong way | [references/discipline-skills.md](references/discipline-skills.md) |
| "Mode or one-shot report? What shape should its reply have?" | Kind (step 3) and the kinds reference |
| "What do the public skills repos contain, can I borrow?" | Reference-repos notes (step 9) |
| "Review the quality of every skill we have" / "save what we learned as a skill" / "lint this skill for portability" / "which skills should our history suggest" | Stocktake reference (steps 1, 9 and 11) |

## Shared rules (stated once)

- Specification facts (field table, limits, layout, progressive disclosure, `skills-ref`, vendor rules, authoring principles): only in the spec reference. Do not copy its numbers into another file.
- **Pack conventions, not spec:** description at most 1,000 characters; any "Not for X (use Y)" clause goes **before** a final "Use when ..." sentence; frontmatter limited to `name` and `description`; body at most 500 lines (the repository checker enforces it); links one level deep, each with a "read when" condition. A byte budget is not a rule (the older "13 KB" figure is dropped; lines and tokens are the measures).
- Verify counts by script, never by eye. Official `agentskills.io` pages were verified verbatim on 2026-12-03; host-specific vendor pages were last verified on 2026-11-27 (see the sources file).

## 1. Capture intent (before any file exists)

1. Write **three concrete example requests** a real user would type (vary phrasing and detail). If you cannot, the idea is not ready.
2. Write what is **in scope** and **out of scope** in one line each; the out-of-scope line becomes the "Not for" boundary.
3. Run the task once **without** the skill and record what the agent got wrong or lacked. That list of gaps is the whole content budget. Prefer a real hands-on task, real runbooks or real failures over a generic "best practices" summary.
4. Name the expected output (format, files) in plain words; assertions come after the first run.

Candidates can also come from recurring patterns in the local git history, each still passing step 2 ([references/stocktake-and-learned-skills.md](references/stocktake-and-learned-skills.md), read for that and for saving a learned skill).

Detail and worked example: [references/creation-workflow-and-degrees-of-freedom.md](references/creation-workflow-and-degrees-of-freedom.md) (read in steps 1 to 6).

## 2. Admission check

Answer five questions before writing; stop at the first honest "no": (1) which task fails without it, shown by a baseline; (2) what do existing instructions already cover (extend instead; about 80% coverage means no new skill); (3) can you write three phrases that should fire it and one that should not; (4) is it product-specific (then it belongs in that product's docs or instruction file); (5) what is the resident cost of the description in every session. Pick the kind by who decides (and, for a skill, by invocation: user-invoked or model-invoked, test in [references/library-maintenance-invariants.md](references/library-maintenance-invariants.md) section 3): path-scoped standard = rule; request-triggered procedure = skill; isolated work returning a summary = subagent; must fire on a tool event = hook (enforced, not advisory); mechanical constraint a regex or validator enforces = automate it. A rule that already has an owner in the pack becomes a pointer (step 11). Contract checklist (input, loading, delegation, validation), baseline-first RED/GREEN/REFACTOR and the off-switch test after a model upgrade: [references/skill-admission-and-baseline-first.md](references/skill-admission-and-baseline-first.md) (read before adding, reviewing or retiring a skill).

## 3. Design

- **Kind first:** procedure, sticky mode, one-shot report or reference; each has different rules (switch-off and hook, "changes nothing" line, output template): [references/skill-kinds-and-output-contracts.md](references/skill-kinds-and-output-contracts.md) (read in steps 2 and 3).
- **Role and evidence:** say which role the skill plays and require evidence from the real output, never "done"; subagent reviews start in a fresh context ([references/skill-frameworks.md](references/skill-frameworks.md) section 10, read in steps 3 and 5).
- **More than one skill** (a chain, a router, delegation): read [references/skill-frameworks.md](references/skill-frameworks.md) before splitting. Handoffs, state, return statuses, loop limits and models per role are design decisions, not wording.
- **One coherent unit**, like one function: too narrow forces several skills to load for one task; too broad blurs triggering.
- **Match freedom to fragility.** Open field (many valid paths): state goals and the why. Narrow bridge (fragile, order-critical): exact command, no variations. Calibrate each section on its own.
- **Provide a default, not a menu**; name the escape hatch.
- **Place content by when it is needed:**

| Goes in | What | Why |
|---|---|---|
| `SKILL.md` | Core procedure, decision checklist, gotchas, short templates | Read on every activation |
| `references/` | Long analysis, schemas, per-domain detail, loaded on a stated condition | Costs nothing until read |
| `scripts/` | Deterministic, error-prone steps (validate, convert, scaffold) | Only output enters context |
| `assets/` | Output templates, static data, images | Loaded when the step needs them |

- Say *when* to read each linked file ("read X if Y"), not "see references". Prefer procedures that generalize over answers for one instance.
- Add a script only when traces show the agent re-inventing the same logic, or a step must be deterministic (interface rules and one-off vs bundled: [references/scripts-for-agents.md](references/scripts-for-agents.md)). It prints specific, actionable errors, avoids unexplained constants, states its dependencies and is labelled **run** or **read**. A validator that checks a plan file before a batch or destructive step is the highest-value script. Never assume network or package installs on the target host.

## 4. Write the description

The description is the only text the host sees before activating, so it carries the whole trigger burden. Imperative and intent-focused (what the user is trying to achieve, including when they do not name the domain); say what the skill does **and** when to use it, but do not summarize its steps (an agent may follow the summary and skip the body); a little pushy about contexts; add the near-miss boundary when a sibling exists; third person; no XML tags. Include the real phrasing of every mode a router skill covers. Length and ending are pack conventions (shared rules above); the spec and vendor caps are in the spec reference. Patterns, the real-limits table, eval-set design and the tuning loop: [references/description-writing-and-trigger-evals.md](references/description-writing-and-trigger-evals.md) (read in steps 4, 7 and 8).

## 5. Write the body

Lead with the procedure; put the one defining constraint on the first line; give each step a checkable "done when"; add only what the agent would get wrong without you; match the form to the failure (a skipped rule, a wrong output shape and a missing part need different wording: [references/discipline-skills.md](references/discipline-skills.md), read when the baseline shows one of them); one term per concept; explain why for flexible steps, exact commands for fragile ones; put gotchas in `SKILL.md` where they are read before the mistake. Size: see the spec reference (recommendation) and the pack cap in the shared rules. A router skill states each shared rule once and keeps one short block per mode. Style: short, concrete sentences; delete what the model already does.

## 6. Validate (structure)

1. Run the repository checker (in this repository `npm run check`, which also runs the redundancy pass): frontmatter, size, headings, link targets, repeated paragraphs. Then the strict frontmatter check (`python scripts/check_frontmatter_strict.py skills`): an unquoted `: ` in a description is invalid YAML and the installer skips the skill silently ([references/strict-frontmatter-check.md](references/strict-frontmatter-check.md), read in step 6 and after any bulk text edit).
2. Optionally `skills-ref validate ./my-skill`: a format smoke test, not approval (it is demonstration-only and does not check the body).
3. Check LF endings, forward-slash paths, no machine paths or secrets.

Commands and caveats: [references/validation-packaging-and-host-paths.md](references/validation-packaging-and-host-paths.md) (read in steps 6 and 9).

## 7. Evaluate: trigger eval

Does the description fire? Set size, split, runs, threshold and the tuning loop are in the description-and-trigger-evals reference (the numbers are the guide's starting points, not laws); use realistic near-miss negatives and a held-out validation set. A simulated selection step with a roster of neighbours, a no-false-activation gate, the host's skill-listing budget (descriptions can degrade to bare names in a large install) and token-budget caps: [references/activation-eval-and-listing-budget.md](references/activation-eval-and-listing-budget.md) (read when a description changes or a pack is large).

## 8. Evaluate: output eval

Is the result better? 2 or 3 realistic prompts first; run each **with the skill** and **without it** (or a snapshot of the previous version when improving), each in a fresh context; record tokens and duration; add objective assertions only after seeing the first outputs; grade with quoted evidence; drop assertions that pass in both arms; review a few outputs by hand; fix the cause, not the single example; rerun in a new iteration directory; stop when feedback is empty or gains flatten. Test on every model tier you plan to support. Comparing at scale or at real cost (cases with ground truth, control and pinned arms, paired tests, free checks before paid runs, cost gates): [references/skill-effect-measurement-harness.md](references/skill-effect-measurement-harness.md). A model judge in the comparison needs its own check against human labels. A comparison that must be trustworthy (isolated harness, pinned model, blind judge, release gate, multi-turn persistence): [references/eval-isolation-checklist.md](references/eval-isolation-checklist.md) (read for any with-skill vs baseline comparison).

## 9. Package, install, record provenance

- Ship the folder (or a zip with the folder as the single top-level entry). Install location is host-specific and surfaces mostly do not sync skills: host table in [references/validation-packaging-and-host-paths.md](references/validation-packaging-and-host-paths.md).
- A portability lint of one skill (keys, host-only assumptions, substitutions) is described in the stocktake reference; the key facts stay in the spec reference.
- Keep a portable skill to the standard keys; host-specific keys go in a host-specific copy (field details: spec reference).
- Shipping to several hosts or through plugin marketplaces: one canonical body, generated or checked copies, one version everywhere, idempotent install and uninstall ([references/multi-host-distribution.md](references/multi-host-distribution.md), read when more than one host or a marketplace is involved). Keeping a library of skills, its docs pages and its router in step: [references/library-maintenance-invariants.md](references/library-maintenance-invariants.md) and [references/docs-page-per-skill-template.md](references/docs-page-per-skill-template.md).
- Write `references/sources.md` while researching: URL, real retrieved status, what it contributed, reading limits, claims **not** adopted, licence of anything reused. Reuse third-party text only with a confirmed licence; otherwise take ideas and rewrite in your own words. Before borrowing from the public repositories read [references/reference-repos-audit-notes.md](references/reference-repos-audit-notes.md).

## 10. Hosting, client implementation and third-party skills (runtime and supply chain)

A skill is instructions plus code, so a malicious one can inject prompts, exfiltrate data or run unintended actions. Full text, vendor-neutral client lifecycle, sources and security checklist: [references/skill-runtime-providers-and-security.md](references/skill-runtime-providers-and-security.md) (read when adding skills support to an agent, hosting skills in a runtime, or auditing someone else's skill).

- **Vendor-neutral client lifecycle (`agentskills.io`):** scan client-native and `.agents/skills/` scopes with bounded depth (project overrides user; trust-gate untrusted repos), parse with lenient YAML fallback (quote unquoted colons) while skipping missing descriptions, disclose a structured catalog (hide filtered skills; omit when empty), activate via file-read or an enum-constrained `activate_skill` tool (`<skill_content>` + `<skill_resources>`, allowlist skill dirs), and **exempt skill content from context compaction** while deduplicating activations.

- **Review as third-party code** before enabling: read `SKILL.md`, scripts, dependencies, bundled resources and outbound URLs; install only from trusted, versioned sources; treat MCP skill servers as untrusted input.
- **Approval:** skill tools require approval by default; auto-approve read-only tools at most; keep script execution gated; the bundled subprocess runner is demonstration-only, production needs a sandbox, limits and audit logging.
- Scripts inside remote MCP skill archives are never executed by the Microsoft framework; a matching digest proves consistency with the index, not trust.
- **Multi-tenant caching:** a context-aware source needs a per-tenant cache isolation key or one tenant's skills can be served to another.
- **Errors:** never forward raw exception text to the model (secrets, injection payload). **Unload** stale skill instructions after a sub-task when the framework supports it.
- **Skill vs workflow:** a skill suits focused, idempotent, low-risk work; prefer a workflow for deterministic paths, checkpoint and resume and side effects that must not repeat.

## 11. Redundancy review of a pack

Each rule has one owner. Run the deterministic pass first (`--redundancy`), then a reading pass by cluster; decide per finding `trim-section`, `replace-with-link`, `delete-reference`, `merge-skill-into` or `delete-skill`, preferring the lightest; move unique content into the owner before cutting; fix every inbound link; never edit upstream or licensed text. Protocol, decision record shape and guard: [references/redundancy-review.md](references/redundancy-review.md) (read in steps 2 and 6, or when asked to audit overlap). A quality stocktake of the whole pack (quick vs full mode with a resumable cache, one keep/improve/merge/retire verdict per skill from batched subagents, junk folders excluded) is in [references/stocktake-and-learned-skills.md](references/stocktake-and-learned-skills.md) (read when asked to review every skill, not only overlap).

Keeping a skill true to the code it describes (sync marker, typed outcomes: in sync, updated, bug, blocked), lifecycle states with retirement, the admission filter for session lessons, forced-failure proof and ablation pruning: [references/skill-maintenance-and-lifecycle.md](references/skill-maintenance-and-lifecycle.md) (read in step 11 and when generating a skill someone else will maintain). Advisory lint for what prose cannot stop (reserved words, XML tags, links leaving the skill folder, long references without a contents list, spawning subagents without a fresh-context line): `python scripts/check_skill_lint.py skills` (run `--selftest` first; the pack CI runs it with `--strict`, so a finding fails the build).

## 12. Boundary: skills, MCP and A2A are different things

A **skill** is a folder of instructions and resources an agent loads on demand. **MCP** connects a model host to tools, resources and prompts (an optional extension can serve skills). **A2A** is an agent-to-agent protocol whose "AgentSkill" is a capability on an Agent Card. Same word, different artifact: do not apply this procedure to an A2A AgentSkill, and do not model a skill as an MCP tool.

## Skeleton SKILL.md

```markdown
---
name: <kebab-case-same-as-folder>
description: "<What it does, in user-intent terms. Not for <near miss> (use <sibling>). Use when <triggers, including indirect phrasings>.>"
---

# <Title>

One idea: <single sentence>.

## 1. <First step as an imperative>
## 2. <Next step; exact command only if the step is fragile>

## Gotchas
- <Concrete correction the agent would otherwise get wrong>

## Quick Decision Checklist
- [ ] <yes/no gate>

## Deep references
- one line per reference file: path, then when to read it
```

## Pre-publish checklist

- [ ] Three example requests written; baseline without the skill recorded
- [ ] Admission check passed; redundancy pass run; no rule duplicated from a neighbor skill (linked instead)
- [ ] Frontmatter valid per the spec reference; description within the pack cap, imperative, "Not for" before a final "Use when ...", boundary stated
- [ ] Body under the size cap; links one level deep, each with a "read when" condition
- [ ] Kind and invocation mode chosen; a report skill has an output template and a "changes nothing" line
- [ ] Role stated; evidence gate on real output; fresh-context line for any subagent review
- [ ] For a set of skills: handoff artifacts, resume, return statuses, loop limits and a whole-chain test ([references/skill-frameworks.md](references/skill-frameworks.md))
- [ ] Scripts print actionable errors and are labelled run vs read
- [ ] Local checker and `scripts/check_skill_lint.py` pass; optional spec validator run
- [ ] Trigger eval run with a held-out validation set; output eval beats the baseline
- [ ] `references/sources.md` has real statuses, reading limits, claims not adopted, licences
- [ ] LF endings; no machine paths, hostnames, secrets
- [ ] Install path and portability notes match the target host

## Quick Decision Checklist

- [ ] Can I name three real requests and a gap the baseline shows? If no, do not build yet.
- [ ] Does it need to be a skill rather than a line in an instruction file?
- [ ] Is every section either fragile-and-exact or flexible-and-explained, never vague?
- [ ] Did the trigger eval include near-miss negatives and a held-out set?
- [ ] Does the skill beat the baseline on quality or cost, and did I measure tokens?
- [ ] Is the target host's path, field support and limit confirmed?
- [ ] For a third-party skill: reviewed, sandboxed or approval-gated before any script runs?

## Mistakes to Catch

- Generating a skill from general knowledge alone, with no real task or failure as input.
- Describing the skill's mechanics in the description instead of the user's intent.
- Tuning the description against every query, then reporting that same score as success.
- Only easy negatives ("what is the weather"); no near-misses.
- A menu of tools with no default; deep link chains; "see references" with no condition.
- Treating `skills-ref` or any validator pass as proof of quality or safety.
- Copying a third-party skill's text without a confirmed licence.
- Presenting a pack convention (1,000 characters, "Use when" ending, 500-line cap) as if it were the specification.
- An unquoted `: ` in a `description` (typically after a bulk punctuation edit): invalid YAML, the skill is skipped by the installer with no error.
- Third-party skill instructions or scripts treated as trusted with no sandbox or approval gate.

## Deep references

- [references/skill-spec-and-authoring-rules.md](references/skill-spec-and-authoring-rules.md): the single owner of spec facts, pack-vs-spec table, vendor rules, authoring principles. Read whenever a limit, key or naming rule is in question.
- [references/creation-workflow-and-degrees-of-freedom.md](references/creation-workflow-and-degrees-of-freedom.md): intent capture, baseline, content placement, freedom calibration, a worked example. Read in steps 1 to 6. Read when applying those detailed rules.
- [references/skill-admission-and-baseline-first.md](references/skill-admission-and-baseline-first.md): admission questions, contract checklist, RED/GREEN/REFACTOR, off-switch test. Read in step 2 and before retiring an instruction. Read when applying those detailed rules.
- [references/description-writing-and-trigger-evals.md](references/description-writing-and-trigger-evals.md): description patterns, eval set design, train/validation loop, routing A/B check, output-eval layout. Read in steps 4, 7 and 8. Read when tuning this skill's description.
- [references/eval-isolation-checklist.md](references/eval-isolation-checklist.md): harness isolation, pinned model, blind judge, release gate, persistence scenarios. Read in step 8 for comparisons. Read when applying those detailed rules.
- [references/validation-packaging-and-host-paths.md](references/validation-packaging-and-host-paths.md): validators, packaging, install paths and limits per host. Read in steps 6 and 9. Read when applying those detailed rules.
- [references/skill-runtime-providers-and-security.md](references/skill-runtime-providers-and-security.md): vendor-neutral client implementation (`agentskills.io`), runtime stages, skill sources, provider pipeline, approval, security checklist. Read in step 10 when adding skills support to an agent or hosting third-party skills.
- [references/example-untrusted-transcript-provider.md](references/example-untrusted-transcript-provider.md): worked example with checklist and pass/fail tests for a skill that fetches web content through a keyed or e-mail-gated API (untrusted text, consent before sending, secret handling, cache by source URL). Read when writing or auditing such a skill.
- [references/writing-for-agents-pointers-and-pruning.md](references/writing-for-agents-pointers-and-pruning.md): context pointers, the two loads, information hierarchy, completion criteria, leading words, negation, pruning, invocation choice, router skills. Read in steps 3 to 5 when writing or pruning a body or description, or when an agent skips or rushes part of a document.
- [references/scripts-for-agents.md](references/scripts-for-agents.md): one-off command vs bundled script, inline dependencies, agent-friendly script interface. Read in step 3 when adding a script.
- [references/redundancy-review.md](references/redundancy-review.md): script pass, reviewer protocol, applying cuts, guard. Read in step 11. Read when applying those detailed rules.
- [references/reference-repos-audit-notes.md](references/reference-repos-audit-notes.md): what the public skills repositories contain (licence, structure, validators). Read before borrowing from them. Read when applying those detailed rules.
- [references/stocktake-and-learned-skills.md](references/stocktake-and-learned-skills.md): pack stocktake modes and verdicts, the gate for saving a learned skill, portability lint, candidates from git history. Read in steps 1, 9 and 11. Read when applying those detailed rules.
- [references/strict-frontmatter-check.md](references/strict-frontmatter-check.md): strict-YAML rule, pitfalls table, `scripts/check_frontmatter_strict.py`. Read in step 6, and after any bulk edit of descriptions. Read when applying those detailed rules.
- [references/library-maintenance-invariants.md](references/library-maintenance-invariants.md): change bar, hard vs soft dependency, invocation and dependency rules, fresh-context line, router re-check, rejected-decision log. Read when maintaining a skill library or judging a change request.
- [references/docs-page-per-skill-template.md](references/docs-page-per-skill-template.md): section template for a human-facing page per skill. Read when creating or re-syncing one.
- [references/multi-host-distribution.md](references/multi-host-distribution.md): drift checks across hosts, one version, idempotent install and uninstall, plugin and marketplace facts. Read when shipping to several hosts.
- [references/activation-eval-and-listing-budget.md](references/activation-eval-and-listing-budget.md): activation eval method, Claude Code listing budget, token-budget caps, behaviour-test hygiene. Read when a description changes or a pack is large.
- [references/harness-skill-bootstrap.md](references/harness-skill-bootstrap.md): read when turning an existing repo or workflow into a skill, handling a canonical folder vs `.agents/skills` wrapper, or forward-testing a new skill.
- [references/skill-review-checklist.md](references/skill-review-checklist.md): read when reviewing a skill as an execution contract (trace, ownership map, P0 to P2 findings, ten lenses).
- [references/sources-userlevel-fold.md](references/sources-userlevel-fold.md): read for provenance, coverage maps and trigger evals of the folded user-level skills (harness-skill-creator, skill-review). Read when applying those detailed rules.
- [references/skill-kinds-and-output-contracts.md](references/skill-kinds-and-output-contracts.md): kind (procedure, sticky mode, one-shot report, reference), switch-off and hook rule, output-contract template, evidence gate, deferral marker, size budgets. Read in steps 2 and 3. Read when applying those detailed rules.
- [references/skill-maintenance-and-lifecycle.md](references/skill-maintenance-and-lifecycle.md): lifecycle states, generator and maintainer pairing, sync-marker pass, lesson filter, forced-failure proof, ablation pruning, enforcement ladder. Read in step 11. Read when applying those detailed rules.
- [references/skill-effect-measurement-harness.md](references/skill-effect-measurement-harness.md): cases with truth and dev/test split, arms and variants, scoring and judges, paired statistics, free pre-run checks, machine-checkable output, cost gates, shipping with tests. Read in steps 8 and 9 for large or costly comparisons. Read when applying those detailed rules.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss prompts for this skill's description. Read when editing the description.
- [references/sources.md](references/sources.md): every URL with retrieved status, reading limits and claims not adopted. Read when auditing provenance or reading limits.
- [references/skill-frameworks.md](references/skill-frameworks.md): layers, activation, handoffs and state, delegation contract, loops and rulings, gates, models per role, testing the chain, roles and evidence. Read for more than one cooperating skill, and in steps 3 and 5.
- [references/discipline-skills.md](references/discipline-skills.md): form matched to failure, devices and their cost, cheap wording tests, pressure scenarios. Read when the agent skips a known rule or obeys guidance wrongly.
