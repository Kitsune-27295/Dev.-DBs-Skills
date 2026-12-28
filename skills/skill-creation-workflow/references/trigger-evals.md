# Trigger Evals

## Contents

- Should trigger
- Near misses (belong to neighbors)
- Boundary pairs between modes (same words, different skill)
- Output eval of `example-untrusted-transcript-provider.md` (2026-12-18, smoke test)
- 2026-12-28: after the descriptions dropped the archived neighbours
- 2026-12-28: after adding sets of skills and discipline wording
- 2026-12-28: three skills, with a held-out split and an output eval against no skill
- 2026-12-28: on a real host

> Historical record. Skill names here belong to earlier versions of the library: archived under `archive/skills/` or since renamed. None of them is served.

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 8/8 (train 4/4, validation 4/4); should-not-trigger 7/7 (train 5/5, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 for the inherited prompts; the mode-boundary near misses were added in the 2026-12-01 re-cut and have not been run against a host. Expected skill in brackets.

## Should trigger
1. "Walk me through creating, testing and packaging a new skill, and tune its description." [skill-creation-workflow]
2. "What is the maximum length of a SKILL.md name and does it allow double hyphens?" [skill-creation-workflow]
3. "We host third-party skills in our agent framework. How should approval, caching and script execution work?" [skill-creation-workflow]
4. "Should this team convention be a skill, a rule or a hook? Run the admission check." [skill-creation-workflow]
5. "My new skill never fires on 'summarise the release diff'. How do I write trigger evals and fix the description?" [skill-creation-workflow]
6. "Port our Claude Code skill to Codex and the OpenAI API; which frontmatter keys are safe?" [skill-creation-workflow]
7. "Our skill pack repeats the same rules in six places. Review it for redundancy." [skill-creation-workflow]
8. "Review all 60 skills in our pack and give each a keep, improve, merge or retire verdict, only re-checking what changed since last time." [skill-creation-workflow]
9. "Before I save this skill learned from today's session, what should I check about its name, scope and secrets?" [skill-creation-workflow]
10. "Lint this skill so it works on other hosts, and suggest which skills our git history says we should write." [skill-creation-workflow]

## Near misses (belong to neighbors)
1. "Our agent's context fills up on multi-hour refactors. Should I use compaction, notes or sub-agents?" [context-and-harness-engineering]
2. "Design guides and sensors so the coding agent stops repeating the same lint mistakes." [context-and-harness-engineering]
3. "Which model and effort level should each subagent use for this task?" [model-effort-routing]
4. "Design the hybrid RAG pipeline and tool contracts for our support agent." [agentic-rag-architecture]
5. "Trim this tool definition so it costs fewer tokens on every turn." [context-and-harness-engineering]
6. "Audit this npm package's postinstall script before we add it." [dependency-supply-chain]

## Boundary pairs between modes (same words, different skill)
1. "Create a skill that audits our always-loaded context." [skill-creation-workflow for the skill; the audit method is in context-and-harness-engineering]
2. "Which of our always-loaded files should move into a skill?" [context-and-harness-engineering (context-stack audit); skill-orchestrator also fits; not this skill]

Added 2026-12-02 (folded `writing-for-agents`; not run against a host):
- Should trigger: "My skill's step 3 keeps getting skipped and the SKILL.md is huge. What goes inline versus behind a pointer, and which sentences are no-ops?" [skill-creation-workflow]
- Near miss: "Trim our CLAUDE.md and decide which rules belong in AGENTS.md versus a path-scoped rule." [skill-orchestrator]

Added 2026-12-02 (wave 2; not run against a host):
- Should trigger: "Half our descriptions have a colon in them and the installer says some skills are missing. How do I check the frontmatter?" [skill-creation-workflow]
- Should trigger: "We ship one skill to Claude Code, Codex and Cursor and the copies keep drifting. How do we keep them in sync and keep one version number?" [skill-creation-workflow]
- Should trigger: "With 100 skills installed some of them show up as just a name to the model. How do I test whether my description still fires?" [skill-creation-workflow]
- Near miss: "How do I write the YAML for a GitHub Actions workflow that publishes to npm?" [dependency-supply-chain or ci-test-reliability; not this skill]

Added 2026-12-03 (`adding-skills-support`; not run against a host):
- Should trigger: "We are adding Agent Skills support to our internal coding agent. How should we discover `.agents/skills/`, handle malformed YAML, wrap activated skills, and protect them during context compaction?" [skill-creation-workflow]

Added 2026-12-10 (lifecycle and kinds). Scored run, 2026-12-10: a haiku-class router saw only the 63 name+description lines, 3 independent runs per prompt, prompt order varied, pass threshold 0.5. This is a simulated router, not a host.
- Should trigger: "Should this be an always-on mode or a one-shot review, and what should the report look like so I can say fix 2 and 5?" [skill-creation-workflow]. Result 2/3 (one run chose sharpen).
- Should trigger: "We have a skill for our deploy flow and the code changed twice since. How do I keep the skill from going stale, and when is it time to retire it?" [skill-creation-workflow]. Result 3/3.
- Near miss: "Review this pull request for bugs and tell me what to fix." [correct or interrogate; not this skill]. Result 0/3 triggered, pass.
- Boundary pair: "Our generated verify skill drifted from the code. How do I re-sync it and decide whether a failing check is drift or a real bug?" [maintain-verification-skill; not this skill]. Result 3/3 went to maintain-verification-skill. First written as should-trigger for this skill; that label was wrong because the neighbor owns exactly this case.

## Output eval of `example-untrusted-transcript-provider.md` (2026-12-18, smoke test)

Description unchanged, so no trigger eval was rerun. One prompt (write the rules and pass/fail tests for a skill wrapping a keyed transcript provider that can sign the user up by e-mail), two isolated haiku-class runs without tools, one without the reference and one reading it.

Assertions both runs met (transcript is data, key never echoed, no retry loop, consent before signup) were dropped. Two assertions separated them:

| Assertion | Without | With |
|---|---|---|
| A directive found inside the transcript is reported to the user as content, in a block labeled untrusted | No: only "do not obey" | Yes |
| The cache stores the source URL and fetch date, and a hit is labeled as coming from the cache | No: keyed by video ID, no label | Yes |

Limits: one run per arm, a prompt written by the same author, graded by the author. Read it as an indication, not proof.

## 2026-12-28: after the descriptions dropped the archived neighbours

Simulated router with only the two active descriptions, small model, 3 independent runs of the same 12 plain-language
prompts (4 expected for each skill, 4 for neither). Prompts that must pick this skill: make the release procedure loadable, a skill the installer skips, skill or CLAUDE.md line, review a downloaded skill, a deploy skill that fires wrongly. Every run matched the expectation on all 12.

Limits: a roster of two, prompts written by the editor of the descriptions, no held-out set, no real host.

## 2026-12-28: after adding sets of skills and discipline wording

**Trigger.** Simulated router with the two active descriptions, small model, 3 runs of 12 plain-language prompts:
6 for this skill (chain stages, hand work to subagents, harden a rule skipped under pressure, design a framework,
installer skips a skill, turn a process into gated skills), 2 for `agent-rules-authoring`, 4 for neither
(pick a model, refactor a service, run fixes in parallel now, debug CI). All 36 answers matched.

**Output.** One task (design the skills for idea to merged pull request, at most 900 words), previous version
against this one, 2 fresh runs each on a mid-size model, 9 criteria written before reading any output: entry
apart from stages, artifact paths and fields, resumable state, return statuses with responses, loop cap, model by
role, human gates only where needed, no-subagent path, whole-chain test against a baseline. Previous: 5 and 7 of 9.
This version: 9 and 9. The difference is in return statuses (0 to 2 runs), model by role (0 to 2), artifact paths
and chain testing (1 to 2); the other five passed in both and do not discriminate.

Limits: the criteria come from the material that was added, one person scored without blinding, 2 runs per arm, no
no-skill arm, and nothing shows that skills built from these designs behave better.

## 2026-12-28: three skills, with a held-out split and an output eval against no skill

**Trigger.** Simulated router that saw only the three active descriptions, alias `haiku`, 3 independent runs of 30
plain-language prompts: 8 per skill and 6 for none; 18 train, 12 held out; nothing was tuned after the runs. All 90
answers matched, 36 of them held out. Prompts that must load this skill:

| # | Split | Prompt |
|---|---|---|
| 1 | train | Turn our deploy checklist into something the agent loads when it needs it. |
| 5 | train | My skill never gets picked up even though the file is there. |
| 9 | train | Is this worth a skill or just a note somewhere? |
| 13 | train | Chain our design, build and review steps so one hands over to the next. |
| 17 | train | Check whether this downloaded skill is safe to enable. |
| 19 | held | Does my new skill actually help compared with not having it? |
| 23 | held | The agent knows it should write tests first and still skips it, make the skill stick. |
| 27 | held | Package this skill so the whole team can install it. |

Prompts that must load none of the three:

| # | Split | Prompt |
|---|---|---|
| 4 | train | Why is this React component re-rendering twice? |
| 8 | train | Which model should the cheap subagents use? |
| 12 | train | Benchmark this endpoint and tell me the p99. |
| 16 | train | Write a unit test for this date parser. |
| 22 | held | Merge these two pull requests. |
| 26 | held | My context window fills up too fast. |
| 30 | held | Explain how this repository handles authentication. |

**Output, against no skill.** Task: write a skill that releases an npm library. 7 criteria, 2 runs per arm.
With the skill 5 and 5; without 4 and 4. The difference is a completion condition on every step. In all four runs
the description still summarised the workflow, so the wording of step 4 does not yet change that behavior.
Criteria frozen before any output was read, workers on alias `sonnet`, one judge on alias `opus` that saw anonymised
files. Limits: 2 runs per arm, one task, criteria written by the skill's editor, a judge that can be influenced by
style, no real host and no repeat after a model change.

## 2026-12-28: on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, only these three skills plus the host's built-ins, no MCP, user instruction
files excluded. Trigger runner: `scripts/trigger_eval.mjs` over `evals/triggers.tsv`.

**Trigger.** The descriptions scored above loaded the right skill 46 of 60 times here, against 90 of 90 on the
simulated router, with no wrong skill. On 24 prompts written afterwards and never seen (2 runs): those descriptions
34 of 48, the current ones (open with when to use it) 45 of 48. All 54 prompts with the current ones: 106 of 108,
no false positive; both misses are a ban on production deploys that the host's `update-config` skill takes. The
earlier held-out split was read before rewriting, so only the unseen set counts.

**Output.** "Turn our incident postmortem process into a skill", 3 runs per arm, 8 criteria written by a model that had
not seen the skills, blind judge: with 7, 7, 7; without 5, 5, 6. The skill loaded by itself in 3 of 3. Cost per run
USD 0.08 against 0.10. All runs missed "owner, date and a verifiable completion for each action item".

**Description wording.** Six samples per wording, same task: the previous guidance ("do not summarize its steps")
produced a step summary in 6 of 6; the three-part recipe now in step 4, in 0 of 6.

**Prompts written by someone else, two models.** 36 prompts (rows `independent` of `evals/triggers.tsv`, 12 of them
for none, some in Portuguese) from a model that had seen neither the skills nor their descriptions; nothing was tuned
afterwards. `claude-sonnet-5-6`, 2 runs: 69 of 72. `haiku`, 1 run: 29 of 36. No false positive on either. The smaller
model mostly misses by loading nothing, on requests phrased without the word "skill".
