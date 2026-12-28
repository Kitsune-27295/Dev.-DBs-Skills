---
name: skill-creation-workflow
description: "Use before answering any question or request about Agent Skills (SKILL.md), even a short one: whether something should be a skill, why one is not picked up or not installed, whether a downloaded one is safe to enable, and its creation, description, trigger and output evals against no skill, packaging, porting, pruning and retirement. Also for chaining skills into a workflow with subagents and handoffs, hardening a skill rule that agents skip, spec limits (name, frontmatter, 500 lines) and adding skills support to an agent. Not for instruction files (`agent-rules-authoring`), evaluating an LLM app or agent (`ai-evals`), context-window curation, skill routing, or model and budget setup."
---

# Skill Creation Workflow

One idea: **a skill is shipped like code: define the behavior it must change, measure it against a no-skill baseline, keep it small, and test its trigger separately from its output.**

> **Kind:** procedure, model-invoked. **Role:** coordinator; it dispatches clean-context reviewers for evals.
> **Not here:** instruction files (`agent-rules-authoring`), evaluating an application that uses a model (`ai-evals`).

## Where to start

| Task or symptom | Go to |
|---|---|
| Create or scaffold a skill | Steps 1 to 6, then the checklist |
| "Is this worth a skill, or a rule or a hook?" | Step 2 |
| "It does not trigger" / tune the description | Steps 4 and 7 |
| "Does it beat no skill?" / compare two versions | Step 8 |
| Package, install, port to another host | Step 9 |
| Host skills in an agent / "is this third-party skill safe?" | Step 10 |
| Overlapping rules, keep in sync, retire, audit agent-facing prose | Step 11 |
| Build a skill or catalog from other repositories, or claim coverage of them | [references/building-from-source-corpora.md](references/building-from-source-corpora.md) |
| "Automate me", capture my working style as a mode skill | [references/personal-mode-skill.md](references/personal-mode-skill.md) |
| "Reflect": turn this session's lessons into skill edits | [references/stocktake-and-learned-skills.md](references/stocktake-and-learned-skills.md) |
| Several skills as one workflow, subagents, "the next stage never starts" | [references/skill-frameworks.md](references/skill-frameworks.md) |
| "The agent knows the rule and skips it" or obeys it wrongly | [references/discipline-skills.md](references/discipline-skills.md) |

## Shared rules

- Specification numbers live only in [references/skill-spec-and-authoring-rules.md](references/skill-spec-and-authoring-rules.md); read it whenever a limit, key or naming rule is in question.
- **This library's conventions, not the spec:** description at most 1,000 characters, opening with when to use it and closing with any "Not for"; front matter holds `name` and `description`; `SKILL.md` at most 500 lines and 20,000 bytes; links one level deep, each saying when to read it; every numbered step has a "Done when:".
- Count and verify by script, never by eye.
- `<skill-dir>` below is the folder that holds this file.

## 1. Capture intent, before any file exists

1. Write **three example requests** a real user would type, varied in wording and detail. If you cannot, the idea is not ready.
2. One line in scope, one line out of scope; the second becomes the "Not for" boundary.
3. Run those requests **without** the skill and record what went wrong or was missing. That list is the whole content budget. Prefer a real task, runbook or failure over general best practice.
4. Name the expected output (format, files).

Building from other repositories or skill packs: read [references/building-from-source-corpora.md](references/building-from-source-corpora.md) before the first source file; no coverage statement without its ledger and test.

Candidates can also come from the repository history or a saved session lesson: [references/stocktake-and-learned-skills.md](references/stocktake-and-learned-skills.md). For intent capture and content placement in depth, with a worked example: [references/creation-workflow-and-degrees-of-freedom.md](references/creation-workflow-and-degrees-of-freedom.md) (read if steps 1 to 5 stall).

Done when: the three requests, the two scope lines, the baseline gaps and the output are written down.

## 2. Admission check

Stop at the first honest "no": (1) which task fails without it, shown by the baseline; (2) what existing instructions already cover (about 80% covered means extend the owner), and whether a published skill already does it (search installed, marketplace and public repositories; vet it as in step 10, with its licence, then use, adapt or write); (3) three phrases that should fire it and one that should not; (4) it is not specific to one product (that belongs in the product's docs); (5) the description is worth its cost in every session. Pick the artifact by who decides: path-scoped standard, rule; request-triggered procedure, skill; isolated work returning a summary, subagent; must happen on a tool event, hook; mechanical constraint, a validator. Read [references/skill-admission-and-baseline-first.md](references/skill-admission-and-baseline-first.md) before adding, reviewing or retiring a skill.

Done when: the five answers are recorded and the owner, new or existing, is named.

## 3. Design

- **Declare the kind** (procedure, mode, one-shot report, reference) and how it is invoked. Each kind has its own obligations: [references/skill-kinds-and-output-contracts.md](references/skill-kinds-and-output-contracts.md) (read to choose, and for a report's output template).
- **Say the role** and require evidence from the real output, never "done"; a subagent review starts in a fresh context.
- **One coherent unit:** too narrow forces several skills for one task; too broad blurs triggering.
- **More than one skill:** read [references/skill-frameworks.md](references/skill-frameworks.md) before splitting. Handoffs, state, return statuses, loop limits and models per role are design decisions.
- **Match freedom to fragility:** open field, goals and reasons; narrow bridge, exact commands. Give a default and an escape hatch, not a menu.
- **Place content by when it is needed:** `SKILL.md` for the procedure and gotchas; `references/` for detail read on a stated condition; `scripts/` for deterministic or error-prone steps; `assets/` for templates and data.
- Add a script only when runs show the same logic re-invented or a step must be deterministic; it prints actionable errors and is labelled **run** or **read**. Interface rules: [references/scripts-for-agents.md](references/scripts-for-agents.md).

Done when: kind, role, folder layout and, for a set, the handoffs are written.

## 4. Write the description

It is the only text a host sees before activating. Write three parts, in this order:

1. **"Use before ..." or "Use when ..."**: the situations and requests in the user's words, including ones that do not name the domain. Add "even a short one" when a model could answer alone without loading the skill.
2. **The subjects it knows about, as nouns.** A verb naming something the skill does ("bumps", "drafts", "publishes") is a step: it belongs in the body, because an agent may follow the summary and never open the skill.
3. **"Not for ..."**: each near-miss neighbor.

Third person, no XML tags. Patterns, limits, eval-set design and the tuning loop: [references/description-writing-and-trigger-evals.md](references/description-writing-and-trigger-evals.md) (read in steps 4, 7 and 8).

Done when: the description passes the checker and names what it is not for.

## 5. Write the body

Procedure first, the defining constraint on the first line; each step a checkable "Done when:"; only what the agent would get wrong without you; one term per concept; state the action, with a reason for flexible steps and confusing rules; exact commands for fragile ones; gotchas where they are read before the mistake. Match the form to the failure: a skipped rule, a wrong output shape and a missing part need different wording ([references/discipline-skills.md](references/discipline-skills.md)). To cut a long body or description, or when an agent rushes part of it: [references/writing-for-agents-pointers-and-pruning.md](references/writing-for-agents-pointers-and-pruning.md). Read [references/body-content-and-examples.md](references/body-content-and-examples.md) when writing examples, names, trigger words, cross-references or a skill that writes config, and [references/flowcharts.md](references/flowcharts.md) before adding or changing a flowchart.

Done when: deleting any section would change behavior, and every reference has a condition for reading it.

## 6. Validate the structure

Run, in this order, against the folder that holds your skills (`<skills>`):

```bash
python <skill-dir>/scripts/check_frontmatter_strict.py <skills>   # run: strict YAML; an unquoted ": " makes installers skip the skill
python <skill-dir>/scripts/check_skill_lint.py --strict <skills>  # run: links, contents lists, fresh-context line, checklist
```

Run each with `--selftest` first. Then run the repository's own checker if it has one (in this library: `npm run check`, which also checks size, done conditions, kind, references to removed skills and repeated paragraphs). `skills-ref validate` is an optional format smoke test, not approval. Keep LF endings and forward slashes; no machine paths or secrets. YAML pitfalls: [references/strict-frontmatter-check.md](references/strict-frontmatter-check.md) (read after any bulk text edit).

Done when: every command exits 0 and you have read its output.

## 7. Trigger eval: does it fire?

About 20 realistic prompts, half should-trigger and half near misses that a neighbor owns, split 60/40 into train and held-out, at least 2 runs each. **Run them on the real host**: a simulated router must pick something and hides under-triggering. Tune on train only, and once you have read a held-out miss, write a fresh set for the final number. Store the prompts verbatim with the results. On a crowded host descriptions can shrink to bare names: [references/activation-eval-and-listing-budget.md](references/activation-eval-and-listing-budget.md) (read when a description changes or the library is large).

Done when: held-out results, the model used and the limits are recorded in the skill's `references/trigger-evals.md`.

## 8. Output eval: is the result better?

Two or three realistic prompts; each **with** and **without** the skill (or the previous version too), fresh context, the same model; record tokens and duration. Write assertions, then freeze them before the confirming run; grade with quoted evidence, blind to the arm; drop assertions both arms pass; keep the candidate unaware it is being tested. Read [references/eval-isolation-checklist.md](references/eval-isolation-checklist.md) for any comparison, and [references/skill-effect-measurement-harness.md](references/skill-effect-measurement-harness.md) when it is large, costly or scripted. Read [references/testing-by-skill-type.md](references/testing-by-skill-type.md) before writing the prompts: technique, pattern, reference and discipline skills are tested differently. Grading that needs a rubric, reviewer agreement or a model judge follows `ai-evals`.

Done when: the comparison, its cost and what it does not show are recorded, or the skill is not shipped.

## 9. Package, install, record provenance

Ship the folder. Install paths and limits differ per host and surfaces mostly do not sync: [references/validation-packaging-and-host-paths.md](references/validation-packaging-and-host-paths.md). For several hosts or a plugin marketplace keep one canonical body and one version: [references/multi-host-distribution.md](references/multi-host-distribution.md). For a library with docs pages and a router: [references/library-maintenance-invariants.md](references/library-maintenance-invariants.md) and [references/docs-page-per-skill-template.md](references/docs-page-per-skill-template.md). Turning an existing repository or workflow into a skill: [references/harness-skill-bootstrap.md](references/harness-skill-bootstrap.md). Record in `references/sources.md` each URL, its real retrieval status, what it contributed, what was not read or adopted, and the licence. Reuse third-party text only under a confirmed licence; otherwise restate ideas. Before borrowing from public skill repositories: [references/reference-repos-audit-notes.md](references/reference-repos-audit-notes.md).

After authoring, reply with a summary of the skill, the key design decisions and the validation notes. For a skill others will use, have teammates try it: does it fire when expected, is it clear, what is missing; an unexpected file reading order means the structure is not intuitive.

Done when: the install was exercised on the target host, or the report says it was not.

## 10. Hosting and third-party skills

A skill is instructions plus code, so a malicious one can inject prompts, exfiltrate data or act. Review it as third-party code (`SKILL.md`, scripts, dependencies, outbound URLs), install only pinned trusted sources, keep script execution gated. When adding skills support to an agent or hosting skills in a runtime, follow [references/skill-runtime-providers-and-security.md](references/skill-runtime-providers-and-security.md); for a skill that fetches web content through a keyed API, [references/example-untrusted-transcript-provider.md](references/example-untrusted-transcript-provider.md).

Done when: each script and URL was read, and what runs without approval is named.

## 11. Maintain: redundancy, drift, retirement

Each rule has one owner. Run the deterministic pass (`npm run check`, which includes it here), then a reading pass; move unique content into the owner before cutting and fix every inbound link; never edit vendored or licensed text: [references/redundancy-review.md](references/redundancy-review.md). Keeping a skill true to the code it describes, lifecycle states and retirement: [references/skill-maintenance-and-lifecycle.md](references/skill-maintenance-and-lifecycle.md). Reviewing one skill as an execution contract: [references/skill-review-checklist.md](references/skill-review-checklist.md). Repeat the trigger eval after a model upgrade, and try the task without the skill: if the model now does it, retire the skill.

Done when: findings are fixed or recorded with a reason, and step 6 passes again.

## Skills, MCP and A2A

A **skill** is instructions and resources an agent loads on demand. **MCP** connects a host to tools, resources and prompts (an extension can serve skills). **A2A** is an agent-to-agent protocol whose "AgentSkill" is a capability on an Agent Card: same word, other artifact, and this procedure does not apply to it.

## Skeleton

```markdown
---
name: <kebab-case-same-as-folder>
description: "Use when <requests in user words, indirect ones included>. Covers <subjects, as nouns>. Not for <near miss> (`<sibling>`)."
---

# <Title>

One idea: <single sentence>.

> **Kind:** <procedure | mode | report | reference>, <model-invoked | user-invoked>. **Role:** <role>.

## 1. <First step, imperative>
Done when: <something another person could check>.

## Gotchas
- <Correction the agent would otherwise need>

## Quick Decision Checklist
- [ ] <yes/no gate>
```

## Gotchas

- An unquoted `: ` in a description is invalid YAML; the installer skips the skill with no error.
- A host can rewrite dollar placeholders in a skill body when the skill is invoked, which corrupts examples such as SQL parameters: [references/skill-spec-and-authoring-rules.md](references/skill-spec-and-authoring-rules.md) (read when an example contains a dollar sign).
- A validator pass, including `skills-ref`, proves shape, not quality or safety.
- A repository convention presented as the specification (1,000 characters, 20,000 bytes).
- Easy negatives only in a trigger eval; tuning and reporting on the same prompts.
- Comparing only with the previous version: it never shows the skill is better than nothing.
- "See references" with no condition; a menu with no default; chains of links.

## Quick Decision Checklist

- [ ] Three real requests and a gap the baseline shows
- [ ] A skill, not a rule, hook or script; no existing owner
- [ ] Kind, role and "Done when:" per step; for a set, handoffs, resume, statuses, loop limits and a whole-chain test
- [ ] Checkers pass and their output was read
- [ ] Trigger eval with a held-out set and near misses
- [ ] Output eval against no skill, with tokens, and limits stated
- [ ] Sources, licences and reading limits recorded; third-party scripts reviewed

## Evidence about this skill

Read when auditing where its rules came from or before changing its description: [references/sources.md](references/sources.md), [references/sources-userlevel-fold.md](references/sources-userlevel-fold.md) (origin of the folded user-level skills), [references/trigger-evals.md](references/trigger-evals.md).
