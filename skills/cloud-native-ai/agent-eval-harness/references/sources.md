# Sources - Agent Eval Harness

## Origin

- Idea: an internal clean-room spec sheet (ECC `eval-harness`, summarized in own words by the maintainer) plus ticket 18. Only the ideas were used: capability versus regression suites, code/model/human graders, pass@k versus pass^k, run around the change. No third-party text, list or example was copied; wording, tables and the worked example are original.
- Mathematics of pass@k and pass^k are standard combinatorics (unbiased estimator from n samples with c successes); no source text reused.
- Neighbor skills read for boundaries: `verification-loop`, `skill-creation-workflow` (and its `eval-isolation-checklist`), `skill-orchestrator`.
- No web page was fetched for this skill.

## Licence

Own text, covered by this repository's licence. No third-party licence applies.

## Baseline gaps (agent without the skill)

Three real requests: (1) "define pass/fail criteria for the support agent before I change its prompt"; (2) "did swapping to the smaller model regress our triage agent?"; (3) "should I report pass@3 or pass^3 for the release gate?". Typical baseline answers: a single run per task and a mean; mixing new-capability and must-not-break cases in one percentage; an LLM judge with no pinned model, rubric or human calibration; pass@k quoted as reliability; threshold chosen after seeing results; no isolation or trace capture; no cost next to the pass rate. The skill exists to close those gaps. The baseline was reasoned from these request types and the pack's neighbors, not measured with a scored run (see claims not adopted).

## Claims not adopted

- Specific target rates (such as a fixed percentage at k=3) were not copied as rules; thresholds are set per suite before the run.
- No claim that any grader type or model is "accurate enough"; calibration against human labels is required instead.
- The scored trigger and output evals have not been run against a host (see `trigger-evals.md`).

## Reading limits

Own synthesis; nothing here is verified against an external benchmark.
