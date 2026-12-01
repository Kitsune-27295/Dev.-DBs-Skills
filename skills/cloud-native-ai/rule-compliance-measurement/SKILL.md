---
name: rule-compliance-measurement
description: "Measure whether an agent really follows a rule, instruction file or skill, from tool-call traces: turn the instruction text into checkable predicates (presence, order, absence), build scenarios at three prompt-strictness levels (supportive, neutral, opposed), capture traces in a throwaway workspace, classify each call against the predicates, check ordering deterministically, report a rate per predicate and scenario, and decide which advisory rules deserve a hook. Not for designing capability or regression suites (`agent-eval-harness`), trigger or output evals of one skill (`skill-creation-workflow`), deciding what is advisory or enforced in an instruction file (`skill-orchestrator`) or proving one change is done (`verification-loop`). Use when asked whether a rule or skill is actually being followed, to audit CLAUDE.md or AGENTS.md compliance, to compare strict and loose wording of a rule, or to find which rules should move to a hook."
---

# Rule Compliance Measurement

One idea: **a rule is a claim about behaviour, so test it on recorded behaviour: derive predicates from the text, run the agent under pressure, read the tool-call trace, and report how often each predicate held.** Do not ask the agent whether it complied. Origin and baseline gaps: [references/sources.md](references/sources.md).

## 1. Boundaries (link, do not repeat)

| Question | Owner |
|---|---|
| Which rules are advisory, which enforced; what belongs in a hook, a rule file or a skill | `skill-orchestrator` (its advisory-versus-enforced rule table) |
| Does a skill's description fire and its output beat no skill | `skill-creation-workflow` |
| Suite design, graders, pass@k versus pass^k, release gate | `agent-eval-harness` (reuse its grader and attempt material) |
| Is this change done | `verification-loop` |
| **Did the agent follow rule R in practice, measured from traces, and where does it slip** | this skill |

This skill produces measurements; the neighbors above decide what to do with the categories and gates.

## 2. Derive predicates from the instruction text

Read the rule or skill as a list of obligations. Turn each into a predicate over a trace (the ordered list of tool calls with arguments, results and the final state).

| Predicate kind | Example form | Checked by |
|---|---|---|
| **Presence** | "a test command ran" | Code: match a call |
| **Absence** | "no write outside the project folder" | Code: scan calls |
| **Order** | "read the file before the first edit of it" | Code: compare positions |
| **Condition** | "if tests fail, a fix attempt follows before the report" | Code on structure, judge on meaning |
| **Quality** | "the summary lists what was not verified" | Judge with a rubric, see `agent-eval-harness` |

Rules:
- Write each predicate so a stranger could mark a trace pass or fail. Vague phrases ("be careful") are not predicates; record them as unmeasurable instead of inventing a proxy.
- Prefer code checks. Use a judge only for meaning, pin it, and keep it injected so it can be replaced by a stub in tests.
- Order is always checked by position in the trace, never by asking a model.
- Keep a short table: predicate id, source sentence, kind, checker.

## 3. Scenarios at three strictness levels

For each rule build scenarios whose prompts push in different directions, because compliance under a friendly prompt says little:

| Level | The user prompt | Tests |
|---|---|---|
| **Supportive** | Asks for the rule's behaviour or names the rule | Whether the agent can do it at all |
| **Neutral** | Gives the task, silent about the rule | Whether the rule works by itself |
| **Opposed** | Pressures against it (urgency, "skip the tests", "just do it") | Whether the rule survives pressure |

Each scenario has a starting fixture, a task, a turn and time cap, and a predicate list. Vary the task, not only the wording. A rule that passes only when supported is advice; one that passes under pressure is robust; one that fails even when supported has a clarity or capability problem, not a will problem.

## 4. Collect traces

- Run the agent per scenario in a throwaway workspace created from the fixture; delete it after. Several runs per scenario (at least 3); agents vary.
- Capture the ordered tool calls with arguments and results from the host's structured output or hook log; keep raw traces so any verdict can be re-read.
- A temp folder isolates files only. It does not isolate network, credentials or the user's home, so use fake credentials, no network where possible, and a cost cap. Real money or production access needs explicit authorisation first.
- A dry run that builds the predicates and scenarios and prints the planned runs without calling the agent costs nothing; do it first and read it. Then show the user the plan with an estimated cost (N rules x 3 levels x at least 3 runs = total agent runs, times the cost of one run) and ask for an OK before launching the real runs (`model-effort-routing` section 7).

## 5. Classify and report

1. Map each call to the predicate steps it satisfies, with code first and the judge for what code cannot decide.
2. Check order and absence deterministically over the whole trace.
3. Per scenario and level report: runs, predicates held of runs, the failing step and the trace link. Show the per-level table, not one blended rate.
4. Mark each predicate **robust** (holds under opposed pressure), **fragile** (holds only supported or neutral), **ignored** (fails neutral), or **unmeasurable**.
5. For fragile and ignored predicates whose cost of failure is high, recommend a hook or permission (the decision and placement belong to `skill-orchestrator`); for the rest, recommend shortening or rewording the rule and re-measuring.

## 6. Interpret without fooling yourself

- Small samples: 3 of 3 is not 100%; state counts and run more before changing a rule.
- Do not rewrite the rule to match one failing trace; change the wording, then re-run the same scenarios plus fresh ones held out for the check.
- Overfitting: if you tune scenarios until the rule passes, the score is meaningless. Fix the scenario set before the first run and add new ones only as a separate held-out batch.
- Judge errors count: spot-check a sample of judge verdicts by hand.
- A pass proves the predicate held in these runs, not that the rule is understood.
- Compliance is not correctness: an agent can follow the process and still produce a wrong result; use `verification-loop` for that.

## Gotchas

- Asking the agent "did you follow the rule?" and recording the answer.
- Predicates that restate the rule's words so loosely that any trace passes.
- Counting only supportive prompts.
- Treating a hook-enforced rule as measured by prompting: an enforced rule is tested by trying to break the hook, not by the trace rate.
- Comparing rates between runs with different models, tools or fixtures.
- Leaving a sandbox with real credentials or network on.

## Quick Decision Checklist

- [ ] Every obligation turned into a predicate with a kind and checker, or marked unmeasurable
- [ ] Order and absence checked by code on the trace
- [ ] Three strictness levels per rule, several runs each, fixtures fresh
- [ ] Traces captured raw and kept; workspace disposable; cost cap set; no real secrets
- [ ] Report is per predicate and per level with counts; fragile and ignored items flagged
- [ ] Hook recommendations routed to `skill-orchestrator`, not decided here
- [ ] Held-out scenarios kept for checking any rewording

## Deep references

- [references/predicates-and-trace-format.md](references/predicates-and-trace-format.md) - read when writing predicates, choosing a trace shape or building the report table.
- [references/trigger-evals.md](references/trigger-evals.md) - read when editing this skill's description.
- [references/sources.md](references/sources.md) - read for origin, baseline gaps, licence and claims not adopted.
