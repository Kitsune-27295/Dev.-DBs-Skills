# Agent stack layer audit: when the wrapper, not the model, is wrong

Read in step 2 when error analysis shows the model answers correctly on its own (in a playground or a direct API call) but badly inside the app, when an agent "got worse" after a new prompt layer, memory or tool, or when tools are declared but skipped. This is a code-and-trace audit of the layers around the model; the eval loop in `SKILL.md` measures the result before and after the fix. Agent runs that stall mid-task belong to the poteto-mode skill (archived) (its agent-loops reference); security review of the same code belongs to the interrogate skill (archived).

## Contents
- 1. The layers
- 2. Recurring failure patterns
- 3. Audit procedure
- 4. Fix order: code first, prompt last
- 5. Severity and report
- 6. Quick questions

## 1. The layers

Each layer can corrupt an answer that the model produced correctly:

| # | Layer | Typical corruption |
|---|---|---|
| 1 | System prompt | conflicting or bloated instructions |
| 2 | Session history | stale turns injected into the new question |
| 3 | Long-term memory | old topics or wrong facts leaking across sessions |
| 4 | Summaries and distillation | compressed artifacts coming back as if they were facts |
| 5 | Recall | repeated re-summaries wasting context |
| 6 | Tool selection | wrong routing; a required tool skipped |
| 7 | Tool execution | a call claimed but never made |
| 8 | Tool interpretation | output misread or ignored |
| 9 | Answer shaping | format damaged on the way out |
| 10 | Transport and rendering | the UI, API or stream mutates a valid answer |
| 11 | Hidden repair passes | a silent second model call rewrites or replaces the answer |
| 12 | Persistence | expired state or cached artifacts reused as live evidence |

## 2. Recurring failure patterns

- **Wrapper regression:** the base model is right; the layers around it make it worse. Shows as "it worked before the last update" or "fine in the playground".
- **Memory contamination:** unrelated past topics surface; user corrections do not stick because older memory wins; memory grows without bound.
- **Tool discipline failure:** "must use tool X" lives only in prompt text, so the model sometimes answers without the tool or reports a call it never made.
- **Transport corruption:** logs show the right answer, the user sees a broken one (markdown, JSON or stream fragments).
- **Hidden agent layers:** repair, retry, summarize or recall passes run with no explicit contract and change the output between generation and delivery.

## 3. Audit procedure

1. **Scope:** the app, its entry points, the model stack, the reported symptom, when it started, which layers apply.
2. **Evidence from the trace first** (`SKILL.md` step 2 keeps the full trace): compare what the model saw and produced with what the user received.
3. **Evidence from code:** search for model calls outside the main loop (a second completion call is a hidden layer), tool requirements stated only in prompts, memory writes that do not rank user corrections above the agent's own statements, fallback or re-prompt paths, and code that rewrites responses before delivery.
4. **Map each finding:** symptom, mechanism, layer, root cause, evidence (`file:line` or trace row), confidence.
5. **Falsify before blaming the model:** reproduce with the same input against the bare model; only a failure that persists there is a model problem.

## 4. Fix order: code first, prompt last

1. Enforce required tools in code (the loop refuses to finish without the call), not in prompt text.
2. Remove hidden repair passes or give them an explicit, logged contract.
3. Remove duplicated context (the same fact in prompt, history, memory and summaries).
4. Tighten memory admission: user corrections outrank agent assertions; the agent's own monologue never becomes memory.
5. Tighten when summarization runs and what it may compress.
6. Pass answers through transport unchanged.
7. Use typed, structured envelopes between internal steps instead of free prose.

After each fix, rerun the eval suite on the same cases (`SKILL.md` step 8) so the improvement is measured, not assumed.

## 5. Severity and report

| Severity | Meaning |
|---|---|
| critical | the agent can confidently take wrong operational action |
| high | correctness or stability degrades often |
| medium | correctness usually survives; output fragile or wasteful |
| low | cosmetic or maintainability |

Report in this order: findings by severity, the layer diagnosis (which layer corrupted what, and how), then the ordered fix plan. No preamble.

## 6. Quick questions

| Question | A yes means |
|---|---|
| Can the model skip a required tool and still answer? | tool not enforced in code |
| Does old conversation content show up in new turns? | memory contamination |
| Is one fact in the system prompt and memory and history? | context duplication |
| Does a second model pass run before delivery? | hidden repair layer |
| Does the delivered output differ from the generated one? | transport corruption |
| Can the agent's own reasoning become stored memory? | memory poisoning |
