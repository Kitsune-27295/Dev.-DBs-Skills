# Description Writing and Trigger Evals

Sources: https://agentskills.io/specification · https://agentskills.io/skill-creation/optimizing-descriptions · https://agentskills.io/skill-creation/evaluating-skills (verified verbatim 2026-12-03) · https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices · https://code.claude.com/docs/en/skills (last verified 2026-11-27)

## Contents
- Why the description matters
- Real length limits
- Writing patterns
- Trigger eval sets
- Running and scoring
- Train/validation loop
- Output evals
- How an agent should apply this

## Why the description matters

At startup a host loads only each skill's name and description; the agent activates a skill when a task seems to match. The description therefore carries the entire trigger burden. The optimization guide adds a nuance: agents tend to consult skills only for tasks beyond what they handle alone, so a trivial one-step request may not trigger even a perfect description. Tune for tasks with real specialized content.

## Real length limits

| Where | Limit found |
|---|---|
| Spec and `skills-ref` validator | 1-1024 characters (all spec facts: [skill-spec-and-authoring-rules.md](skill-spec-and-authoring-rules.md)) |
| Claude Code listing | `description` plus `when_to_use` truncated at 1,536 characters |
| This library's rule (convention, not spec) | at most 1,000 characters; opens with "Use when/before ...", closes with "Not for ..." |

The library's 1,000 is a deliberate margin inside the 1,024 spec cap, not a vendor number. Descriptions grow during tuning, so recount after every edit with a script.

## Writing patterns

- Imperative framing, first: tell the agent when to act. Measured here on Claude Code (2026-12-28, 24 unseen prompts, 2 runs): descriptions that opened with what the skill does loaded 34 of 48 times; opening with when to use it, "before answering", 45 of 48, with no false positives.
- No step summary: saying what the skill does is not saying how. One project saw agents follow a workflow summary in the description instead of the body (observed, not measured).
- User intent over implementation: describe what the person wants, including phrasings that do not name the domain.
- Slightly pushy: list contexts explicitly.
- Concise: a few sentences; it is paid for on every turn across all skills.
- Third person, exclusion clause naming the neighbor skill, and collision handling: treat the description as a routing condition.

Before: `description: Process CSV files.`
After (own example): `description: Use when the user has a data file and wants to explore or visualize it, even if they never say "CSV". Covers tabular data files (CSV, TSV, spreadsheets): summary statistics, derived columns, charts, cleaning. Not for database loading or formula editing in a workbook.`

## Trigger eval sets

Aim for about 20 labeled prompts: 8 to 10 should-trigger, 8 to 10 should-not-trigger. Should-trigger prompts vary in formality, explicitness, detail and number of steps; the most informative ones are those where the need is real but not named. Should-not-trigger prompts must be near-misses that share keywords with the skill but need something else; "write a fibonacci function" tests nothing. Make prompts realistic: file paths, personal context, typos.

## Running and scoring

Run each prompt in a clean session with the skill installed and read the host's logs for whether the skill file was loaded. Because behavior is nondeterministic, run about 3 times and compute a trigger rate. A should-trigger prompt passes above 0.5; a should-not-trigger prompt passes below it. Script this (20 prompts times 3 runs is 60 runs). When the client supports it, stop a run early once the outcome is clear (skill consulted or agent started working without it) to cut time and cost. The detection logic is host-specific; the guide's example checks Claude Code JSON output for a Skill tool call.

## Routing A/B check across a whole catalog (measured 2026-11-27, one run)
Compare two versions of a catalog by giving a router the name and description of every skill and a batch of requests with the expected skill hidden, then score the picks in a script. Keep the model, effort, batching and **catalog order** identical across arms: in one run the same new descriptions scored 82.7% when listed grouped by category and 94.4% when listed alphabetically (old descriptions: 90.4%; 249 requests the skill should serve, 94.7% / 79.8% / 90.4% on 228 near-miss requests, a small model at low effort, single run, requests written by the same author as the new descriptions, so that gap is an upper bound). An independent re-run (315 requests written from SKILL.md bodies by a different author who never saw the descriptions, routed by a stronger model, both catalogs alphabetical) found no difference: 96.5% for old and new, 4 wins each. Treat description rewrites as neutral for routing unless an independent run shows otherwise, and judge them on clarity and boundaries. Discard requests a router left unanswered in either arm, and read a gap smaller than about five points as noise.

If the client lets you stop a run once the outcome is clear (the skill was read, or work started without it), do so: it cuts the cost of the 60 invocations (agentskills.io, optimizing descriptions).

## Train/validation loop

Split about 60 percent train and 40 percent validation, shuffled once, kept fixed, with both polarities in both sets. Evaluate on both; use only train failures to edit; broaden if positives fail, add boundary if negatives fire; do not paste failed queries' keywords in (that is overfitting), generalize the concept; try a structurally different phrasing if stuck. Choose the iteration with the best validation pass rate, which may not be the last. About five iterations is usually enough; if performance does not improve, audit the queries (too easy, too hard, or poorly labeled) rather than tweaking wording further. Finish with 5 to 10 fresh prompts never used in tuning. The `skill-creator` skill in Anthropic's repository automates this loop; the guide says so, and its text was read, not run.

## Output evals

Store test prompts (id, prompt, expected output, optional files) in `evals/evals.json`; start with 2 or 3. Run each case with the skill and without (or against a snapshot of the old version), each from a clean context, into `iteration-N/<case>/with_skill|without_skill/`, saving tokens and duration. Add assertions after seeing outputs: objective, countable, neither vague ("output is good") nor brittle (exact verbatim phrasing). Grade PASS only with quoted evidence; script the mechanical checks; review the assertions themselves while grading and fix any that are too easy, too hard, or unverifiable. Aggregate pass rate, time and tokens, and look at the delta. Drop assertions that pass in both arms; investigate ones failing in both; study ones that flip with the skill. High `stddev` across runs points to flaky evals or ambiguous instructions (tighten with examples or clearer guidance); inspect execution transcripts for time or token outliers (e.g., a case taking 3x longer) to find bottlenecks, and bundle helper scripts in `scripts/` if every run reinvents the same logic. Add a blind human or judge comparison for qualities assertions cannot capture.

Files the guide names: `timing.json` (`total_tokens`, `duration_ms`; in Claude Code save them from the task notification at once), `grading.json` (`assertion_results` with `text`, `passed`, `evidence`, and a `summary` with `pass_rate`), `benchmark.json` (`run_summary` with `with_skill`, `without_skill` and `delta`, each metric as mean and stddev; with 2-3 cases and single runs use raw pass counts and the delta) and `feedback.json` (one entry per case, empty string means it passed review; feedback must be specific). A snapshot baseline goes in `skill-snapshot/` and its outputs in `old_skill/outputs/`. Iterate: give failed assertions, feedback, transcripts and the current SKILL.md to a model, apply reviewed changes, rerun everything in `iteration-N+1/`; stop when results are satisfactory, feedback is consistently empty or gains stop being meaningful. Generalize rather than patch single examples; try removing instructions when pass rates plateau.

## How an agent should apply this

1. Draft the description, count characters by script, keep it at or under 1,000.
2. Build the 20-prompt set with real near-miss negatives; freeze the split.
3. Measure trigger rates on both splits; edit from train failures only.
4. Select by validation rate; confirm with fresh prompts.
5. Run the output eval against the baseline; report quality delta and token delta together.
