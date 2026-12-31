# Component evals, tools, agents and repeated runs

Read in step 5 of `SKILL.md`: when answers are wrong and you do not know which stage broke, when the app has tools or several agents, or when results vary between runs.

## Contents
- 1. Retrieval
- 2. Generation: groundedness
- 3. Tool calls
- 4. Trajectory and outcome
- 5. Agents across turns
- 6. Several agents
- 7. Repeated runs: pass@k and pass^k
- 8. Stage attribution and sub-components

## 1. Retrieval

Without labeled questions, flip it: take each chunk, have a model write questions that chunk answers, and keep the pairs. Steer the style with real user questions (generated ones are too clean), filter filler such as "here are two questions", and skim the pairs before they become ground truth, because one wrong chunk label skews every metric. Metrics on questions labeled with their relevant chunks, at a cutoff K:

| Metric | Question it answers | Use when |
|---|---|---|
| Hit rate | For what share of questions did at least one relevant chunk reach the top K? | One good chunk is enough |
| Recall | What share of all relevant chunks reached the top K? | The answer spans several chunks |
| Precision | What share of the top K is relevant? | Only a few chunks fit the prompt |
| MRR | Average of 1 / rank of the first relevant chunk | Rank of the first good hit matters |
| nDCG | Order and partial relevance | Only with graded labels; skip at first |

Deduplicate by section before scoring, and try chunk size and K changes against the same labeled set.

### Index invariants

Deterministic tests on the store itself, no judge and no labels. A metric on a small set passes while each of these is broken:

- **Delete leaves no trace:** text, vectors, links and caches of a removed document are gone from every search route.
- **Filter before top-K:** permission or tenant filters run inside the search. Filtering afterwards returns too few results and can leak through counts.
- **Model change:** stored vectors carry the embedding model id; a different model rebuilds them or refuses, never mixes.
- **Query plan:** a test reads the plan and fails on a full scan, which is fast on test data and slow in production.
- **Limit after grouping:** cutting chunks and then grouping by document returns fewer documents than asked.

Labels go stale with the index: after changing chunking or K, label the newly returned items before scoring, and refuse to score blanks as irrelevant.

## 2. Generation: groundedness

Even with the right chunks the model can add things not in them. Split the answer into individual claims, check each against the retrieved text, score the share supported; one unsupported claim can flag the whole answer. The checker can be a small hallucination classifier, a typed-output decision model, or an LLM prompt; whichever you use is a judge and must be validated against human labels (`judges-and-calibration.md`).

## 3. Tool calls

Three checks are easy to automate: **the call** (a request for order 123 should call lookup with 123 first), **the outcome** (a return record exists in the store, whatever the bot said) and **the tool list** (a call to a tool that does not exist, such as a refund tool you never gave it, is invented). Also check every required argument, no invented arguments, right types and that no tool is called when none applies. Valid JSON can carry wrong values, so check values too, and a wrong order number can succeed and return someone else's data: grade "right action" and "right details" separately. Start every test from a clean environment and use fake tools in unit tests.

Four action failures: wrong action, right action with wrong details, a required step missing (a lookup before a return), a prohibited action (a return outside the window). Also search the final answer for a **false success claim** against the end state.

## 4. Trajectory and outcome

Every call can look right and the run still fail, so check the ordered steps: did all required steps happen, in the right order, and was information from one step used correctly in the next? Rebuild the trajectory from the trace and write focused checks (lookup before return); a broad "followed the policy" judge helps, but a focused check tells you which rule broke. Prefer grading what the agent produced to requiring one exact path, since several valid paths exist.

Score three things apart: the end state, the steps taken and what the answer claims. An empty expected end state passes a run that invented everything, and a right end state can hide a skipped lookup.

**Query the real store, not the agent's report.** Read the end state from the system that holds it (database, API, the eval backend's own query interface), never from the agent's summary or the harness exit code. In Braintrust's coding-agent plugin evals (`braintrust-coding-agent-plugins` at `34b28be`, `EVAL_RESULTS.md`), querying the backend through its query API caught an `Eval(project_name=...)` `TypeError`, and the checked result went from 0 to 100 percent once it was fixed. Second-hand reading of that file, not re-run here.

Test against a fake system that is **as permissive as the real one** (if the real API accepts a late return, so does the fake: the policy is the agent's job), reset it for every case, and pin "today" so date rules do not rot.

**Keep outcome and process as two scores.** A return can exist and be right while the bot skipped the lookup and got lucky; one merged "task success" number hides it. Each evaluator gets only the scope its question needs: a tool call is one span, an ordering rule is the trajectory, a remembered fact is the whole session, an end state is the database.

For efficiency compare the shortest working path with the path taken (shortest / actual calls; a value above 1 means a needed step was skipped, so report no efficiency score for that run) and the share of unneeded actions.

## 5. Agents across turns

Judge the whole conversation pass or fail first (did the customer get what they needed), then for failures find the **first wrong turn** and code that one: later turns often fail because of an earlier mistake, and coding every turn counts one problem several times. Combine a state check, tool-call checks along the way, a judge for softer things and a cap on turns. Customer behavior is a signal: repeating themselves, leaving halfway, asking for a person. Watch three patterns: **instruction drift** (an instruction understood and later ignored), **context loss** (an order number asked for again), **cross-turn evidence** (an evaluator that reads only the last turn wrongly concludes a step never happened).

Keep test cases small: if the failure reproduces as one turn, test one turn. For conversation-dependent failures use **N-1 replay** (give the bot the first N-1 real turns, grade the last answer) or a **user simulator** (a second model plays a persona; simulated users are more polite and better spellers than real ones). A **scripted** user gives every version the same conversation, which is what comparisons need; a **simulated** one adapts and suits exploration.

## 6. Several agents

For a router plus specialists, a handoff is a span like a tool call (`transfer_to_<agent>`), so routing is checked like any tool call against a golden set of question and expected agent. Do an autopsy on a failed multi-agent trace: open-code it span by span, find the first wrong span and which agent made it, map it to a published taxonomy for orientation (one 2025 study grouped multi-agent failures into system design, inter-agent misalignment and task verification; treat it as a lens), and write the eval that would have caught it.

## 7. Repeated runs: pass@k and pass^k

Outputs vary, so run each case several times (3 to 5 to start). **pass@k**: at least one of k tries passes, rises with k, fits cases where one success is enough (code a developer will review). **pass^k**: all k tries pass, falls with k, fits customer-facing apps where every user needs it to work. If success is 75 percent per try, at least one of three passes about 98 percent of the time but three in a row only about 42 percent. Report the spread or pass^k, and call a gap between variants that sits inside the run-to-run noise inconclusive. From n runs with c passes use the unbiased estimators: `python <skill-dir>/scripts/eval_stats.py passk --n 5 --c 4 --k 3`.

**Read-only end-state trap:** on read-only queries where expected database mutations are empty, checking only the final store state passes trivially even when the agent hallucinates facts or denies existing records — always pair end-state checks with answer/claim verification against retrieved records.

**Executable retrieval & groundedness contracts:** compute `hit_rate`, recall, `precision`, `mrr`, and `ndcg` (with `--dedup-section` when multiple chunks from the same document/section should count once) via `python <skill-dir>/scripts/eval_stats.py retrieval --csv retrieval.csv --k 5 --dedup-section`. For claim-level groundedness judges, require JSON output as `{"claims": [{"claim": "...", "supported": true}]}` so you can derive both continuous support ratio and a binary `flagged` gate (and count parse errors as flagged).

## 8. Stage attribution and sub-components

When an end-to-end failure happens, isolate which stage broke before editing prompts: (1) missing/wrong retrieved context -> fix chunking/query/reranking; (2) relevant context retrieved but ignored -> fix prompt instructions or grounding; (3) missing rule for an edge case -> add explicit policy; (4) wrong tool or bad arguments -> fix tool schema/descriptions. Also test deterministic or classifier sub-components (intent routers, product/category classifiers) against their own labeled golden CSVs and summarize multi-column failure rates with `python <skill-dir>/scripts/eval_stats.py failures --csv runs.csv --cols c1,c2`.
