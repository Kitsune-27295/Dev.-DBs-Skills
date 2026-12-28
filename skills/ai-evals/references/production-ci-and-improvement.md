# Production, CI and improvement

Read in steps 7 and 8 of `SKILL.md`: when you put evals on live traffic or into a pipeline, or when you decide what to change after a measurement.

## Contents
- 1. Logging
- 2. Production monitoring
- 3. Guardrails
- 4. CI gates
- 5. The improvement loop
- 6. Which layer to change
- 7. Evidence after release
- 8. Span taxonomy and OTel/OpenInference conventions

## 1. Logging

You cannot evaluate what you did not record. Log the code version, model snapshot, prompts and parameters, tool calls and outputs, retrieved data, errors, guardrail interventions, tokens, cost and latency, in a standard trace format where possible. Real conversations hold personal data: decide with the privacy and legal owners what is logged, who sees it and how long it is kept.

## 2. Production monitoring

Evaluate real traces the way you evaluated test ones: label them with the failure modes, turn counts into rates, track the rates over time, and add the trace to the eval set whenever you fix its cause. Alongside failure rates track the error rate, how often the bot says it does not know, cost, tokens and latency. You will not judge every trace: sample 1 to 10 percent for high-volume apps, possibly all for low-volume or critical ones, and start higher until the judge is validated. Keep people in the loop with a mixed review sample: judge-flagged traces, thumbs-down, outliers (very long or expensive runs) and always some random ones, because every other filter has blind spots. Track escalation to a human as a classifier: escalated when it should have, escalated when it did not need to, destructive action without approval.

## 3. Guardrails

An eval measures after the fact, usually on a sample; a guardrail runs on every live request and can block or change a message. Measure it as a classifier (bad inputs let through, good inputs blocked by mistake) and include adversarial inputs (an instruction to override the rules) next to honest ones in the eval suite. An outbound guardrail that stops a promise the bot cannot keep (a refund it has no tool for) is a cheap safety net.

## 4. CI gates

Run a small purpose-built set in CI (about 100 cases: core features, past bugs, known edge cases), lean on code checks because judges cost money and time on every run, and run the larger judge suite on a schedule or before a release. A single threshold on the whole suite can hide a check that keeps failing, so every important check gets its own gate. Input to `eval_stats.py gate` is a CSV of `case,check,passed`; output lists the suite rate, each check's rate and gate, and a deploy verdict; the exit code is 1 when blocked:

```bash
python <skill-dir>/scripts/eval_stats.py gate --csv checks.csv --suite 0.9 --check no_invented_tool=1.0 --check lookup_before_return=1.0
```

Regression checks usually need (nearly) 100 percent; capability checks may start lower.

- **Checks that only forbid things pass a useless app.** "No invented policy" and "no false claim" both pass on "Happy to help!". Pair each with a check that the task was done.
- A gate over recorded outputs cannot turn red when the code or prompt changes: run the live suite on a schedule, several times per case.

## 5. The improvement loop

1. **What to improve:** read the reviewers' and judges' explanations for the pattern under the failed scores. Targets can also be things the app cannot do yet; write that eval first so it fails now (a **capability eval**), and keep **regression evals** for what must keep working.
2. **Pick one change** and state it as a hypothesis: a missing instruction does not prove it caused the failure and adding it does not prove the failure stops.
3. **Compare fairly:** run old and new on the same cases, with the same evaluators and models, so the change is the only difference. If you also edited cases, rewrote an evaluator or switched models you cannot attribute the gain.
4. **Choose both groups of cases:** the failures you target and known-good cases that must not get worse (a change can fix one thing and break another).
5. **Fix the bar first:** decide what counts as good enough before you look at results (for example close to zero invented policies and no known-good case worse), or you will tweak forever.
6. **Read the answers that changed** in both groups; a score can say "fixed" while the answer is still wrong for a different reason (a refusal that was right for the wrong reason, with retrieval still missing the policy section).
7. Report as in the `SKILL.md` shared rules; with 25 cases, 4 fixed and 0 broken gives p = 0.125, which is why you aim for about 100.
8. Keep the cases. Capability cases become regression cases once they pass. Then go around again: every improvement gives new traces to read.

## 6. Which layer to change

Start with the simplest layer that could explain the failure and move up only when the evidence says so: **data and retrieval** (information missing or inconsistent), then **prompt** (information present, requirement unclear), then **tools and workflow** (it knows what to do and cannot do it reliably: give each tool a contract, make a required step a code step), then **model**, and last **sampling settings**, only when variability itself is the problem. Check the targeted failures, what already worked and the cost after each change.

## 7. Evidence after release

Four kinds, usually combined: **monitoring** (evaluators across live traces say where to look), **review** (open the sampled traces to find the actual pattern), **user feedback** (explicit thumbs, or behavior such as rephrasing three times then asking for a person) and **A/B tests** on real traffic and business outcomes. Monitor efficiency as well as correctness: one extra tool call per conversation is tiny in testing and real latency and money at thousands a day. Agents can now read many traces and propose fixes, but defining what good means for your users stays with people, and evals still need people to check them.

## 8. Span taxonomy and OTel/OpenInference conventions

Tag every trace span with an explicit kind (`router`, `handoff`, `llm`, `tool`, `error`) and standard attributes (`input.value`, `output.value`, `tool.parameters`, `llm.token_count.total`) so trace viewers and automated CI checks parse multi-agent and tool runs uniformly. Mark synthetic or replayed trace timestamps clearly so nominal demo timings are never confused with measured production latency.
