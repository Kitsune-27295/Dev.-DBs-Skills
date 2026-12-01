# Sources - Rule Compliance Measurement

## Origin

- Idea: ticket 19 and a maintainer clean-room spec sheet (ECC `skill-comply`, summarized in own words). Ideas used: derive an expected step sequence from the instruction text, three prompt-strictness levels, run in a throwaway workspace, classify calls against steps, deterministic order check, per-scenario rates, promote weak steps to hooks, a no-cost dry run. Wording, tables and structure are original; nothing copied from the source.
- Neighbors read for boundaries: `skill-orchestrator` (advisory versus enforced), `skill-creation-workflow`, `agent-eval-harness`, `verification-loop`.
- No web page was fetched.

## Licence

Own text, covered by this repository's licence. The original tool is not reproduced; no licence obligation is carried.

## Baseline gaps (agent without the skill)

Real requests: (1) "is our 'read before edit' rule actually followed?"; (2) "check whether the new skill is being used the way its text says"; (3) "which rules in AGENTS.md should become hooks?". Typical baseline: asks the agent to self-report, reads one transcript, scores only friendly prompts, treats a single pass as compliance, rewrites the rule to fit one failing run, has no order check, and recommends hooks by gut feeling. The skill closes these by predicates, three levels, trace capture, deterministic order checks and a robust/fragile/ignored verdict. Baseline reasoned from request types, not a scored run.

## Claims not adopted

- The source's sandbox is file isolation only; this skill states that limit and does not promise network or credential isolation.
- No judge accuracy is assumed; judge verdicts are spot-checked.
- Scored trigger and output evals not yet run against a host.

## Reading limits

Own synthesis; no external benchmark.
