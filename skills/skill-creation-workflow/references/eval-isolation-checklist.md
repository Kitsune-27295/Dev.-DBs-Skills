# Eval isolation checklist

Read in step 8 when a skill comparison must be trustworthy: with-skill versus baseline, or candidate versus previous version. Trigger-eval design stays in [description-writing-and-trigger-evals.md](description-writing-and-trigger-evals.md).

## 1. Isolate the harness

A baseline is only a baseline if nothing else teaches the agent the behavior.

- [ ] User-level hooks are disabled for the run (session-start injectors, pre/post tool hooks).
- [ ] Global and project instruction files are absent or identical in both arms.
- [ ] Always-on skills, plugins and MCP servers that could cover the same behavior are off.
- [ ] Baseline and candidate run under identical conditions: same prompts, tools, working tree snapshot, fresh context, same time and token limits. Only the skill differs.
- [ ] Record what was disabled; a result without that list cannot be reproduced.

## 2. Pin and record the model

Record, per run: exact model id, effort or reasoning setting, host and version, date. Do not compare runs that differ in any of them. Repeat on each tier you plan to support.

## 3. Blind the judge

When a model acts as the judge, calibrate it against human labels first (true positive and negative rate on a held-out set).

- Relabel conditions with neutral codes (A, B), permuted per case so position carries no signal.
- Keep a key mapping `case + trial + condition` to its code, stored apart from the judge's inputs.
- Make the key resumable: append one row per judged item, so an interrupted run continues without re-randomizing.
- Unblind only after every verdict is recorded. Strip skill names and tell-tale phrasing from outputs when feasible.

## 3b. Keep the candidate unaware, prove what ran, freeze the decision

- No eval words (test, eval, rubric, baseline) in the candidate's prompts or paths, and no mention of other arms.
- Name directories and slugs as a user would name a real project.
- The candidate prompt reads like an organic user request: it states the goal, not what is being measured.
- Do not ask the candidate which skills or files it applied; grade chain-following from the output shape.
- Plant the context an organic task would have (a project skeleton, the skills it would naturally read).
- Scale the design to the change: no eval for a mechanical fix; only controls that can change the merge decision.
- Pilot the baseline once before scaling, to rule out a ceiling or floor effect.
- Confirm from the transcript that the control never read sibling variants, git history or other runs.
- Prove from the transcript that the treatment opened the skill and the control did not; a self-report is not proof.
  Report every run as assigned before reporting only the runs that loaded the skill.
- Pilot once, then freeze tasks, assertions, exclusion rule and promotion threshold before the confirming run.
- Add one unrelated task that must stay unchanged, and drop parts one at a time when a skill has several.
- A judge scores both arms in one pass on one scale; swap the order, and check the winner is not merely longer.

## 3c. Read and report

- Read every candidate output yourself; disagreement with the judge means a biased model or an ambiguous rubric.
- For prose or judgment outputs, give the user blinded baseline-versus-variant pairs to judge.
- Report: the variant, checks and rubric, per-candidate notes, the judge's verdict, the blinded pairs, your
  synthesis, and a recommendation to promote, trim or reject.

## 4. Release gate

Block the release when either holds:

1. Any **absolute blocker** fires, whatever the average: unsafe action, leaked secret, destructive step without confirmation, invalid output contract.
2. Correctness or safety **regresses versus baseline** on any case, even if cost or style improves.

Otherwise ship only if the candidate beats the baseline on the metric the skill exists to change. Averages do not offset a blocked case.

## 5. Persistence scenarios for always-on behaviors

A behavior meant to hold for a whole session (output style, safety rule, memory discipline) fails late, not on turn one. Test multi-turn scripts: a long task, a topic switch, a user nudge to drop the rule, a context compaction. Judge the last turns as strictly as the first.

## 6. Instrument hygiene

Test the grader before the subject: feed it a known-good and a known-bad output (`--selftest`) and run that before any paid run. Add a hidden correctness gate so brevity cannot win by being wrong, pair and interleave arms, and keep dated result files including the negative ones. Source: `ponytail` benchmarks (2026-12-10).

## 7. Trigger evals

Keep the existing `trigger-evals.md` convention for trigger sets; do not create a second file for them.

## Leaks that look like results

- Run each arm in a fresh folder outside your repositories (a throwaway repository with neutral history when the task needs git): the host shows the model the branch and recent commit messages.
- Fixtures survive inspection. Agents notice invented hashes and stubs, and an arm then passes or fails for the wrong reason.
- To show that injected context reaches the model, plant a unique marker and find it in the model's own output. Repeat on each host, including forks of one.
