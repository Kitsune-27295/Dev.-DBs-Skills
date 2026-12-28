# Sources, coverage maps and trigger evals for the user-level fold

> Historical record. Skill names here belong to earlier versions of the library: archived under `archive/skills/` or since renamed. None of them is served.

Read when you need the provenance, licence status or "where did it go" proof for the two skill-authoring skills folded from user-level folders (`harness-skill-creator`, `skill-review`), or when you edit trigger evals for them. This file stands beside `sources.md` and `trigger-evals.md` so the fold does not touch their rows; the orchestrator may merge its sections there. A third source from the same fold, the user-level `design-taste-frontend`, is mapped in the `frontend-design-craft` skill (`taste-coverage-map.md` in its references).

## 1. Provenance and licence

| Item | Value |
|---|---|
| Sources read (2026-12-02) | `<user-home>/.agents/skills/harness-skill-creator/` (`SKILL.md` 63 lines, `references/bootstrap-patterns.md` 80 lines) and `<user-home>/.claude/skills/skill-review/` (`SKILL.md` 70 lines, `references/audit-checklist.md` 50, `reference-patterns.md` 92, `inspection-commands.md` 10), read in full. The `<user-home>/.claude/skills/harness-skill-creator/` copy was diffed: it differs only by two tier keys (`model`, `effort`). The `<user-home>/.agents/skills/skill-review/` copy was diffed: it differs by the same two keys plus one line telling subagents which model tier to use |
| Origin | The user's skill lock (`<user-home>/.agents/.skill-lock.json`) records both as installed on 2026-10-31 from the GitHub repository `QoderAI/better-harness`, paths `.agents/skills/harness-skill-creator/SKILL.md` and `.agents/skills/skill-review/SKILL.md` |
| Author status | **Third-party**, not the user's own work |
| Licence | Neither local folder has a LICENSE file. GitHub API metadata read on 2026-12-02: repository licence MIT, first lines of the licence text "Copyright (c) 2026 Qoder". Repository content was not re-read online |
| Treatment | Local copies read as untrusted data. Ideas, rules and decision tables **restated in new words**; examples replaced by original ones; no verbatim passage reproduced, so the MIT notice is not required and is acknowledged here as provenance |
| Not verified | The `qodercli` command forms and the `quick_validate.py` helper were not run. The skill-review lens names come from that source; the original examples cited other public skill packs (the lens ideas overlap with `obra/superpowers`, MIT, already credited in `skill-admission-and-baseline-first.md`) and were not carried over |
| Where it went | `references/harness-skill-bootstrap.md` and `references/skill-review-checklist.md` |
| Not taken | Machine tier frontmatter (`model`, `effort`) and the line naming subagent model tiers (local tier policy; the pack's setup-pstack (`references/model-effort-routing.md`) owns model choice); the brand-specific host names in the descriptions |

## 2. Coverage map: `harness-skill-creator`

| Source part | Now lives in |
|---|---|
| Frontmatter description (bootstrap or tighten the smallest harness skill; meta skills, plugin skill sets, skill blueprints, harness-analysis-like skills) | `harness-skill-bootstrap.md` header "Read when"; trigger words added to section 4 below. Dropped: the vendor host names |
| Opening sentence (smallest skill, one job, evidence, validation, ownership) | `harness-skill-bootstrap.md` section 1 |
| Workflow step 1, resolve source, target, host | section 2 step 1 |
| Step 2, inspect the source chain | section 2 step 2 |
| Step 3, load the patterns file after the first inventory | section 2 step 3 and section 3 |
| Step 4, minimum skill map | section 2 step 4 |
| Step 5, initialise with the helper; scripts only for stable automation | section 2 step 5 |
| Step 6, router SKILL.md | section 2 step 6 |
| Step 7, validate then forward-test; model output is evidence only | section 2 step 7 and section 7 |
| Gate: prefer one skill over a stage tree | section 1 |
| Gate: copy ownership shape, not product names | section 3 |
| Gate: `.agents/skills` as wrapper or mirror, canonical under root `skills/` | section 5 |
| Gate: no install, network, server, migration or dependency commands | section 4 |
| Gate: portable validators, not Unix-only `grep` and `find` | sections 4 and 7 |
| Gate: attachment-only forward tests, no tool-call markup, `insufficient-evidence` | section 6 |
| Gate: `files` is a string array | section 6 |
| Gate: must pass `quick_validate.py` before it is called usable | section 7 step 1 |
| Gate: check git status or file inventory for every repo the model could touch | section 6 |
| Validation commands (`quick_validate`, `qodercli -p`, `qodercli plugin validate`) | sections 6 and 7 (vendor flags unverified) |
| Reject list (missing frontmatter, stale placeholders, broken links, unsupported commands, source-only assumptions, pseudo tool calls, broad reports) | sections 6 and 7 |
| `bootstrap-patterns.md`: extraction table, harness-analysis shape | section 3 |
| `bootstrap-patterns.md`: minimum shape, when to add scripts, references, wrapper, UI metadata, validation gates | section 4 |
| `bootstrap-patterns.md`: forward-test prompt contract, per-iteration record, reject list | section 6 |
| `bootstrap-patterns.md`: simplicity test | section 8 |
| Tier frontmatter (`.claude` copy) | dropped: local tier policy |

**Verdict: fully folded.** Nothing remains only in the user-level copies except the vendor naming and the tier keys. Both user-level copies (`<user-home>/.claude/skills/` and `<user-home>/.agents/skills/`) can be deleted once the pack pointer row exists; the soft entry in `<user-home>/.claude/tools/skill-model-tiers/policy.json` goes with it. Codex reads `<user-home>/.agents/skills`, so if Codex should keep the skill, install the pack version there instead of deleting without replacement.

## 3. Coverage map: `skill-review`

| Source part | Now lives in |
|---|---|
| Opening: review as an execution contract, report the smallest changes | `skill-review-checklist.md` intro |
| Workflow 1 to 6 (resolve, read repo rules, trace chain and ownership map, audit, patch smallest owning files, lightest real gate) | section 1 |
| Subagent paragraph: evaluation surface or research only, lead owns, raw artifacts not the answer | section 1 "Delegation". Dropped: the concrete model names (local tier policy), replaced by a pointer to setup-pstack (`references/model-effort-routing.md`) |
| Review lens links (checklist, patterns, commands) | sections 3, 4, 6 |
| Finding severity P0, P1, P2 | section 5 |
| Report shape (title, File line, Why, Evidence, Fix, Validation), open questions, changed files, user language | section 5 |
| `audit-checklist.md`: trigger contract | section 3 "Trigger contract" |
| `audit-checklist.md`: progressive disclosure | section 3 |
| `audit-checklist.md`: workflow and delegation | section 3 |
| `audit-checklist.md`: template ownership (base, runtime, style) | section 2 ownership map and its closing sentence |
| `audit-checklist.md`: prompt and report readability | section 3 |
| `audit-checklist.md`: evidence and validation | section 3 |
| `reference-patterns.md`: Trigger and protocol split | section 4 row 1 |
| Iron law and rationalisation firewall | section 4 row 2 |
| Step 0 state detection | section 4 row 3 |
| Gate function | section 4 row 4 |
| Finite-state workflow | section 4 row 5 |
| Controller, implementer, reviewer protocol | section 4 row 6 |
| Review calibration contract | section 4 row 7 |
| Pressure scenario testing | section 4 row 8 (and the existing RED, GREEN, REFACTOR text) |
| Output contract slots | section 4 row 9 |
| Exact option menu | section 4 row 10 |
| `inspection-commands.md` (`rg --files`, leftover grep, `wc -l`, `git diff --check`) | section 6, made shell-neutral with a PowerShell and a checker alternative |
| Examples inside the patterns | dropped: they quoted other public skill packs; replaced by original illustrations |
| Tier frontmatter and the model-tier sentence | dropped: local tier policy |

**Verdict: fully folded in content.** Deleting the user-level copies is **not yet safe**: `<user-home>/.claude/docs/operating-contract.md` (section 9, machine line) names `skill-review` as the machine's skill-review tool, and the tier policy lists it. Update that line to point at the pack's `skill-creation-workflow` (the new checklist reference) first, then delete both copies and the policy entry. Codex reads `<user-home>/.agents/skills`: keep or replace that copy per the Codex need.

## 4. Trigger-eval lines (mirror into `trigger-evals.md`; not run against a host)

Should trigger (`skill-creation-workflow`):
- "Review this skill and its reference files: is the description doing the trigger job, who owns the output template, and should we edit it at all? Give findings with file and line." [skill-creation-workflow]
- "Turn our existing eval harness and its validator into the smallest reusable skill, then smoke-test it with a fresh agent run." [skill-creation-workflow]
- "Our skill lives under `skills/` and also under `.agents/skills`; which copy is canonical and how do we stop them drifting?" [skill-creation-workflow]

Near miss:
- "Review this pull request's diff for bugs." Expected: `code-review` (a code review, not a skill review).
- "Which of our always-loaded instruction files should move into a skill?" Expected: `context-and-harness-engineering` (or poteto-help).
- "Does our skill beat having no skill? Run a blind comparison." Expected: this skill's evaluation steps and [eval-isolation-checklist.md](eval-isolation-checklist.md), not the review checklist.
