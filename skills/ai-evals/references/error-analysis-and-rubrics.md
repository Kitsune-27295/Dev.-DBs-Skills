# Error analysis and rubrics

Read in steps 2 and 3 of `SKILL.md`: when you collect traces, label failures, write a rubric or test whether reviewers agree. Statistics are computed by `scripts/eval_stats.py`; do not do them by eye.

## Contents
- 1. Test questions
- 2. What a trace holds
- 3. Open coding
- 4. Axial coding
- 5. How many traces
- 6. Rubric entry template
- 7. Agreement and versioning

## 1. Test questions

Best source first: real user logs; then other channels (email, call notes: people write differently there); then synthetic. For synthetic, choose a few dimensions (topic, persona), hand-write about 20 combinations, let a model expand the combinations, and only in a separate step turn each combination into a question; this keeps the set varied instead of one polite voice. Make some questions hard on purpose and keep the way people really type (lowercase, typos, no product name). A minimal row: id, topic, persona, question.

## 2. What a trace holds

Save everything the model saw and did, because a bad answer is only diagnosable with it:

| Field | Why |
|---|---|
| Trace id, source (live or curated), session id | Group turns; keep curated and real apart |
| User query and full conversation history | The input |
| Everything the model saw: system prompt, retrieved chunks (ids) | Separates retrieval, prompt and model faults |
| Tool calls with arguments and outputs, in order | Needed for tool and trajectory checks |
| Final answer, end state in the system of record | Outcome check |
| Prompt version, model snapshot, commit | Reproducibility |
| Latency, tokens, cost per span | Production metrics |

A trace is a tree of spans (model call, tool call, handoff), each with input, output, duration and tokens. A missing span may only mean the step was not logged. A spreadsheet is enough to start; an observability tool takes over when the volume grows.

## 3. Open coding

Read one trace at a time. If something is wrong write a short plain-language note; otherwise write PASS. Notes need not be consistent yet. Mark a trace **unresolved** when you cannot tell, and write what you would need to know. Do not edit the prompt mid-pass, and expect your idea of "good" to move as you read, which is why the detailed rubric comes after. Before writing a cause, open the trace: the same failure ("assumed the device") can come from retrieval in one trace and from a guess in another. Product decisions count as failures too (the bot should have asked first, even if nothing it said was false).

## 4. Axial coding

Group the notes into categories, name each failure mode, count each. There is no single right grouping; a trace can carry several labels. Check your list against generic categories so you do not miss a type: **judgment** (right information, wrong call), **groundedness** (wrong source or unsupported claim), **execution** (a required step skipped or botched), **completion** (said done, was not), **propagation** (an early mistake carried forward). Use them as a lens, not a bucket: a failure that fits none stays its own mode. When you find a failure, generalize it into a requirement ("only give troubleshooting steps that are in our manuals" beats "never say 30 seconds").

## 5. How many traces

About 25 is enough to see the main modes in a first pass; about 100 is a good working set. Work in rounds (code 50, group, code the next 50) and stop when new traces stop adding new kinds of failure. Prioritize by how often a mode occurs over **all** traces checked, including passes, and by harm: could someone get hurt, would anyone catch it downstream, can the action be undone.

## 6. Rubric entry template

One entry per failure mode so each can be checked alone.

```markdown
## <failure mode name>            Version: 1.0    Owner: <person who breaks ties>
Definition: <one sentence, observable in the trace>
PASS if: <conditions>
FAIL if: <conditions>
Edge cases: <typos, partly right answers, known gray areas, each with a ruling>
Ignore: <what not to penalize here, for example tone>
Examples (at least 2 per label, include borderline):
| User query | What the bot did | Label | Why |
Changelog: 1.0 initial; 1.1 <what changed and why>
```

The list of failure modes is a fixed vocabulary: a reviewer who finds something new puts it on a discussion list instead of inventing a category mid-labeling.

Rules that keep the labels usable:

- **A ruling made while labeling goes into the rubric**, not only into the row's note: the judge is built from the rubric, so a ruling kept in notes is one the judge will get wrong on every such case.
- **Say which mode wins** when two could claim one failure, or reviewers and judge split it differently.
- **Spread each kind of hard case across train, dev and test**, and split by scenario or source, not by row: near-copies on both sides make the held-out score look far better than it is.
- **Offer "none" or "unsure" where it is a valid answer**, and report results per class; a high overall rate can hide that the ambiguous inputs are always forced into a class.
- A tool that rewrites label sheets must never overwrite labels a person entered.

## 7. Agreement and versioning

1. Two people label the same 10 to 20 traces, independently, without talking.
2. Compute raw agreement and **Cohen's kappa** (`python <skill-dir>/scripts/eval_stats.py kappa --csv labels.csv --a r1 --b r2`; it also lists the disagreeing rows). Raw agreement misleads: when 90 percent of traces pass, two reviewers agree about 82 percent of the time by chance. Kappa zero is chance, one is perfect; above 0.6 is usually acceptable, above 0.8 strong (conventions, not laws). Use Fleiss' kappa for three or more reviewers and weighted kappa for ordinal scales; this script covers two raters.
3. Low agreement points at the rubric first. For each disagreement ask which sentence caused it (a vague word, a missing edge case, no example), add the rule or example, bump the version, write one changelog line, relabel the affected traces and repeat on a fresh batch.
4. Use one rubric version and the same reviewers per round, and record prompt version and commit in each sheet; otherwise old and new rules mix in one column.
