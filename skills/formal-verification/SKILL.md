---
name: formal-verification
description: "Use when asked to model-check, prove or formally verify a design, race or invariant, or to chart its bug paths. Covers TLA+/TLC, Lean 4 proofs, state charts, project verify skills and their upkeep. Not for tests or runtime proof (`verifying-work`)."
---

# Formal verification

One idea: **a formal check is evidence only for what it describes, under the bounds it states, after it has been seen to fail.**

> **Kind:** procedure, model-invoked. **Role:** verifier; it changes no product code unless asked.
> **Not here:** tests and runtime proof (`verifying-work`), test-first work (`test-driven-development`).

Nothing is downloaded or installed without the user's authorization: name what is missing, what would be fetched and from where, and wait. A tool or jar the user already has needs no question.

## 1. Choose the target and the tool

Use formal verification (every order, every input up to a bound, or every input) where tests cannot reach: concurrency, retries, state machines, parsers, unsafe code. Answer from the codebase; ask only what cannot be observed. A named area or bug is the starting point.

- Read [references/project-verify-skill.md](references/project-verify-skill.md) when choosing a target or a tool, or when leaving a repeatable check in the project.
- Read [references/maintain-verification.md](references/maintain-verification.md) when a check already exists and the code it describes may have changed (merges, refactors, "is the model still true?").

Done when: the property and the harm are each one plain sentence, and the tool and the reason for it are stated.

## 2. Write the model or locate the proof

Work in a scratch folder outside the repository. Every part of the model points to code a reviewer can open. Never weaken a rule to make it hold.

- Read [references/tla-models.md](references/tla-models.md) when writing a TLA+ spec, its config or a chart view.
- Read [references/lean-proofs.md](references/lean-proofs.md) when auditing or charting a Lean 4 proof.

Done when: the spec and config exist outside the checkout, or the theorem is named unambiguously.

## 3. Run the check

`scripts/statechart` (run) checks a TLA+ model with TLC or a Lean 4 proof and draws Mermaid charts. It never downloads: TLA+ needs `TLA2TOOLS` and Java, Lean needs the supported toolchain. Read [references/running-the-checker.md](references/running-the-checker.md) before the first run, for runtimes, arguments, output and exit codes.

Done when: the run ended with exit 0 or 1 and its report was read; exit 2 is a tool error, never a result.

## 4. Read the result honestly

- A counterexample on current code is a finding: report it in the code's words and leave the property and product code alone.
- A pass covers the model or the bound, not the system. Say the bounds, assumptions, omissions and what was not checked.
- Break the guarded property on purpose and confirm the check fails; a check never seen failing proves nothing.
- When a model describes real code, replay each bug path against the code, one step per action; if the bug does not occur, treat the model as wrong until proven otherwise.

Done when: each rule has holds, broken or not checked, and each bug path was replayed or said not to be.

## 5. Show and hand off

- Deliver the chart as mermaid code: the state chart for TLA+; for Lean the lemma chart first and the proof tree as optional drill-down.
- Give each chart, its source text and the command that regenerates it into a new output folder.
- For each bug give the rule, the user's sentence for it and the numbered path, then what the model leaves out and the steps the view hid.
- For a proof, lead with the lemma chart, list each unproven path and the verdict, and note hidden lemmas.
- Read [references/rendering-charts.md](references/rendering-charts.md) when an image is asked for or a chart is too large to read as text.

Done when: the user can read the result without knowing the verification language and can rerun it.

## Changing the bundled tool

Read these only when modifying `scripts/` or writing a wrapper around another checker or prover: [references/wrapper-process-and-files.md](references/wrapper-process-and-files.md), [references/wrapper-checker-output.md](references/wrapper-checker-output.md), [references/wrapper-chart-compiler.md](references/wrapper-chart-compiler.md), [references/wrapper-proof-compiler.md](references/wrapper-proof-compiler.md), [references/testing-a-checker-wrapper.md](references/testing-a-checker-wrapper.md).

Provenance: [references/sources.md](references/sources.md), [references/trigger-evals.md](references/trigger-evals.md), [scripts/UPSTREAM.md](scripts/UPSTREAM.md).

## Quick Decision Checklist

- [ ] Property and harm in one sentence each, tool choice explained
- [ ] Model steps map to code; spec outside the repository
- [ ] Check seen failing on a broken variant
- [ ] Bounds, omissions and unchecked rules stated
- [ ] Bug paths replayed on real code
- [ ] Nothing downloaded or installed without authorization
