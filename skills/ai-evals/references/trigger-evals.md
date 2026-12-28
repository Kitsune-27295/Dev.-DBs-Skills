# Trigger Evals: ai-evals

> Historical record. Skill names here belong to earlier versions of the library: archived under `archive/skills/` or since renamed. None of them is served.

Prompts for the description. Expected skill in brackets. Not run against a host; see the run note at the end.

## Should trigger
1. "Our support bot keeps making up return policies. How do I find out how often it does that and prove a prompt fix works?" [ai-evals]
2. "Two of us labeled 20 chatbot answers and agree 90% of the time. Is that good enough to build a judge on?" [ai-evals]
3. "I wrote an LLM-as-judge prompt for hallucinations. How do I know I can trust its scores?" [ai-evals]
4. "How should I test the tool calls of our returns agent, not only the final message?" [ai-evals]
5. "We want evals to block a deploy in CI but the average pass rate hides one failing check." [ai-evals]
6. "Is it retrieval or the prompt that makes our RAG answer wrong? Which metrics tell me?" [ai-evals]

## Near misses (belong to neighbors)
1. "Our API p99 latency doubled after the release. Is the benchmark I ran trustworthy?" [benchmark-checklist]
2. "Does my new skill trigger on the right prompts and beat running without it?" [skill-creation-workflow]
3. "Which model and effort level should each subagent use?" [setup-pstack]
4. "Write a failing test first for this off-by-one bug." [tdd]
5. "Explain why this regression number needs an interval before I report it." [principle-explain-the-number]

## Run note, 2026-12-10

Simulated router, not a host: a haiku-class model saw only the 65 name+description lines, 3 independent runs, the 20 prompts of both new skills shuffled differently in each run, pass threshold 0.5. Result: 12 of 12 prompts that belong to a new skill routed to it (3/3 each; this counts the near miss in the deliverable-formats list that belongs to ai-evals) and 8 of 8 near misses that belong to a neighbor went to that neighbor and not to a new skill (3/3 each). Caveat: the prompts were written by the same author as the descriptions, so the score is likely optimistic; add prompts from real users before relying on it, and rerun when a description changes.

## Admission and output eval, 2026-12-10 (skill-creation-workflow steps 2 and 8)

**Admission:** a search of the pack found nothing on LLM judges, kappa or error analysis, so the topic is not covered elsewhere (about 0 percent overlap); not product-specific; three should-trigger phrases and several near misses exist above; the description costs about 1,000 characters of resident context. Passed.

**Output eval** (one prompt, fresh context per arm, sonnet, same model; a judge with 6 of 10 failures caught on 40 labeled traces, "deploy this week?"). The base model already answered well: correct recall and specificity, Wilson intervals, "do not deploy as authoritative", more labels, a held-out test, shadow mode. Assertions that passed in both arms were dropped. Only the skill arm: kappa on the human labels, the corrected production pass rate, pinning judge model and prompt versions, a per-check gate, counting judge errors as wrong. Only the baseline arm: the prevalence effect (about 9 of 10 flags false at a 2 percent failure rate); the skill lacked it, so it was added (judges reference, section 7). Token cost (subagent totals): 70.9k with the skill against 56.0k without, about 15k more. Single prompt, single run per arm, no blind judge (the grader wrote the checklist): treat as a smoke test, and rerun with more prompts before claiming a gain.

## Agent stack layer audit (2026-12-22)

Description unchanged, so no trigger eval was rerun. Should-trigger prompt for the new reference: "Our support agent answers fine in the playground but gets things wrong in the app, and sometimes says it checked the order without calling the tool." [ai-evals]. Near misses: "My agent loop keeps retrying the same command." [poteto-mode] ; "Review this agent code for prompt-injection holes." [interrogate]. Output eval not run: unverified.

## Run of 2026-12-22 (iteration 1)

- Output (support bot regressed after a four-change release): the new version meets 4 assertions in full and 1 in part that the previous one does not: names the layer of each suspect, maps each finding to symptom, mechanism, layer, evidence and confidence, reports findings by severity, replays the failing input on the bare model before blaming the model, names the wrapper-regression pattern. The previous version had a useful sample-size warning (25 cases, 4 fixed and 0 broken gives p = 0.125) and logs the pre-filter text. The description is unchanged, so no trigger eval was run for this skill.


- Limits: one prompt per skill and one run per arm; arms were `sonnet` at medium effort, graded by one reader who did not know which arm was which (labels were randomized) using assertions taken from the new reference, so this measures how closely the answer follows the new content, not general quality. Assertions that both arms met were dropped.

## 2026-12-28: three skills, with a held-out split and an output eval against no skill

**Trigger.** Simulated router that saw only the three active descriptions, alias `haiku`, 3 independent runs of 30
plain-language prompts: 8 per skill and 6 for none; 18 train, 12 held out; nothing was tuned after the runs. All 90
answers matched, 36 of them held out. Prompts that must load this skill:

| # | Split | Prompt |
|---|---|---|
| 3 | train | Our bot gives wrong refund answers; how often is that really happening? |
| 7 | train | How do I know the LLM grader I wrote can be trusted? |
| 11 | train | Two of us rated the same chat answers and disagree a lot. What now? |
| 15 | train | Block the release if the assistant starts inventing policies again. |
| 21 | held | Our retrieval chatbot sounds confident and is wrong. Where is the fault? |
| 25 | held | We changed the system prompt. Did answers get better or worse? |
| 29 | held | Monitor the quality of our AI support agent in production. |

**Output, against no skill.** Task: plan how to measure and gate invented policies in a support chatbot. 7 criteria, 2 runs per arm.
With the skill 7 and 6; without 4 and 6. The runs without it missed reading traces first, a versioned rubric with an
agreement measure in one run.
Criteria frozen before any output was read, workers on alias `sonnet`, one judge on alias `opus` that saw anonymised
files. Limits: 2 runs per arm, one task, criteria written by the skill's editor, a judge that can be influenced by
style, no real host and no repeat after a model change.

## 2026-12-28: on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, only these three skills plus the host's built-ins, no MCP, user instruction
files excluded. Trigger runner: `scripts/trigger_eval.mjs` over `evals/triggers.tsv`.

**Trigger.** See the runner above; its prompts are the `C` rows of `evals/triggers.tsv`.

**Output.** Plan to measure a meeting summarizer and gate releases, 3 runs per arm, 8 criteria written by a model that
had not seen the skills, blind judge: with 8, 7, 8; without 7, 8, 7. Marginal: without it the host loads its built-in
`claude-api` skill, which covers most of this. The skill loaded by itself in 3 of 3.
