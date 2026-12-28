# Reviewing a skill as an execution contract

## Contents
- 1. Workflow
- 2. Ownership map (template)
- 3. Audit checklist
- 4. Ten design lenses (recommend one only when it fits the failure)
- 5. Finding severity and report shape
- 6. Inspection commands (starting points; adapt)
- 7. Using the result

Read when asked to review, audit or tighten an existing skill or prompt chain (trigger quality, workflow clarity, duplicated instructions, who owns which template, unreadable output, missing validation) or to decide whether a skill should be edited at all. It gives the trace-and-ownership method, an audit checklist, ten design lenses and a finding format. Admission questions and the short contract table are in [skill-admission-and-baseline-first.md](skill-admission-and-baseline-first.md); overlap between skills is [redundancy-review.md](redundancy-review.md); a whole-pack verdict run is [stocktake-and-learned-skills.md](stocktake-and-learned-skills.md). Spec numbers live only in [skill-spec-and-authoring-rules.md](skill-spec-and-authoring-rules.md). Ideas are restated from a third-party skill (provenance: [sources-userlevel-fold.md](sources-userlevel-fold.md)); the examples are original.

Review the skill as something an agent will **execute**, not as prose: how it enters, what it loads, what it delegates, what artifacts it produces and how it proves them. Report the smallest changes that improve that chain.

## 1. Workflow

1. **Resolve the target.** If the user names a path, stay on it and its directly linked resources.
2. **Read the repo's own rules first:** the nearest instruction file, plugin or package manifests, then the target's frontmatter and body.
3. **Trace the chain** from the entry point through references, templates, scripts, detectors, tests, generated artifacts and validation commands, and write the **ownership map** (section 2).
4. **Audit the contract before editing** with the checklist (section 3) and the lenses (section 4). Do not recommend a lens the skill's failure mode does not need.
5. **If edits were requested,** patch only the smallest owning files. Keep ad-hoc helpers, smoke scripts and local experiments out of `SKILL.md` unless the skill must use them durably.
6. **Validate with the lightest real gate:** the structure checker, repo tests, plugin validation or a bounded agent smoke run; name every gate you could not run.

**Delegation.** Subagents are an evaluation surface (an independent read of the skill) or broad research (gathering), never decoration. The lead agent owns the review, the final calibration and every file edit. Give a subagent raw artifacts and a task-local scope, not the answer you expect. Choose model and effort per call.

## 2. Ownership map (template)

Fill one row per concern; every concern has exactly one owner file, and any second place that states it is a duplicate or a pointer.

| Concern | Owner file (path) | Also stated in (should be a pointer) |
|---|---|---|
| Trigger conditions | frontmatter `description` | body "when to use" section |
| Workflow order and stop conditions | `SKILL.md` | |
| Output structure and parser-sensitive fields | a base template | runtime or style templates |
| Runtime rules (format, imports, preview, validation) | the runtime-specific template | |
| Style or visual grammar | the style template | runnable skeletons copied from the runtime template |
| Scoring scales and exact labels | one reference | prose reminders elsewhere |
| Tests and validators | scripts or test files | the body claiming "validated" |

Base templates own structure, runtime templates own runtime rules, style templates own visual grammar only; a style file that repeats a runnable skeleton or mode-selection logic is a finding.

## 3. Audit checklist

**Trigger contract**
- [ ] The description states what the skill is for and when to use it, not its steps; words a user would type appear in it.
- [ ] The name is short, hyphenated, action-oriented and discoverable.
- [ ] The body does not rely on a "when to use" section to repair weak metadata.

**Progressive disclosure**
- [ ] `SKILL.md` holds the main workflow, routing rules and required invariants only.
- [ ] Variants, schemas, examples, style rules and long checklists sit in references one hop away, each named by the decision that loads it, none empty.

**Workflow and delegation**
- [ ] An agent can tell what to do first, what gates the next phase and when to stop.
- [ ] Each subagent role exists because it reduces real scope risk; the lead owns final consistency, evidence quality and claims.

**Readability of prompts and reports**
- [ ] Explanations the model can infer from headings, examples or local code are cut.
- [ ] One concrete contract replaces warnings repeated across files.
- [ ] Placeholder walls, runs of empty headings and giant table cells are replaced by compact field requirements or one realistic example.
- [ ] Exact labels, scoring scales and parser-sensitive fields live in one place.

**Evidence and validation**
- [ ] Every important review claim carries a file path and line, a command, a diff or an artifact.
- [ ] Missing evidence is reported as missing or unverified, never filled by inference.
- [ ] The validation checks the same surface the skill claims (build and preview checks for visual chains are separate from reading Markdown).

## 4. Ten design lenses (recommend one only when it fits the failure)

| Lens | Use when the skill... | What to recommend | Illustration |
|---|---|---|---|
| **Trigger and protocol split** | describes its method in the description, so the agent acts on the summary | description = purpose and observable triggers, no steps; the body owns the protocol | "Use when a build fails after a dependency bump" in the description; the diagnosis phases in the body |
| **Iron law with a rationalisation firewall** | is a discipline an agent may knowingly skip under pressure | one non-negotiable rule, no-exception wording, a table of common excuses with the answer to each, red flags | "No release note without the diff read" with excuse rows such as "it is a small change" |
| **Step 0 state detection** | creates, deletes or delegates before looking at the environment | detect the current state first (branch, existing files, running processes) and branch on it | check whether the folder already exists before scaffolding |
| **Gate function** | makes completion claims | name what proves the claim, run it now, read the output, state only what it shows | run the full relevant test command and quote the result before saying "passes" |
| **Finite-state workflow** | has order-dependent phases | phases with entry and exit criteria and an explicit loop-back on failure | investigate, hypothesise, test, fix; a failed fix returns to hypothesis, not to a second guess on top |
| **Controller, implementer, reviewer** | runs several agents | define the controller, each role, hand-off artifacts, status values and who owns final consistency | implementer returns done, done-with-concerns, blocked or needs-context plus a report file |
| **Review calibration contract** | sends reviewers out | a read-only, diff-scoped reviewer that does not trust the implementer's report, ranks findings by severity and opens with a spec-compliance verdict | |
| **Pressure scenario testing** | changes behaviour under temptation | observe the baseline failure first, retest with the skill under realistic pressure (time, sunk cost, authority, a convenient shortcut) | see the RED, GREEN, REFACTOR loop in [skill-admission-and-baseline-first.md](skill-admission-and-baseline-first.md) |
| **Output contract slots** | produces plans, reports or templates | required slots instead of prose reminders; ban `TODO`, `TBD` and "same as above" | a plan requires files, interfaces, exact steps, commands, expected output |
| **Exact option menu** | ends by asking the user for a decision | a fixed menu tied to concrete follow-ups, not an open "what next?" | after branch work: merge locally, push and open a PR, keep, discard; drop an option that does not apply |

## 5. Finding severity and report shape

- **P0:** the skill points to missing, empty, contradictory or invalid resources; an agent can follow it and fail.
- **P1:** it works but wastes context, duplicates ownership, hides a key constraint or produces unreadable output.
- **P2:** style, naming, wording or organisation that hurts scanning without breaking the flow.

Lead with findings, highest severity first, one block per finding:

```text
P1 - <short title>
File: <path>:<line>
Why it matters: <execution or output risk>
Evidence: <quoted phrase, command result or linked resource>
Fix: <smallest change in the owning file>
Validation: <command or smoke run that would prove it>
```

Report at most ten findings. Close with a "Not checked" line. A review changes nothing unless asked.

After the findings: open questions only if they block a safe change; if edits were made, the changed files and the validation results. Default to the user's language. If nothing is wrong, say what was checked rather than inventing a finding.

## 6. Inspection commands (starting points; adapt)

```bash
rg --files -g "SKILL.md" -g "*.md" -g "*.mjs" -g "*.ts"        # inventory
rg -n "TODO|placeholder|subagent|<fixed-label>"                    # leftovers and labels
git diff --check -- <reviewed-paths>                               # whitespace errors
```

Line counts: `wc -l <files>` in Git Bash, `Get-Content <file> | Measure-Object -Line` in PowerShell, or `npm run check` in this repository. These are probes, not gates: a clean `rg` run does not prove the skill works.

## 7. Using the result

A review is a proposal. Where it touches several skills, hand the overlap part to [redundancy-review.md](redundancy-review.md); where it asks whether the skill should exist, return to the admission questions; where behaviour must be proven, run the with-skill versus baseline comparison from `SKILL.md` step 8.
