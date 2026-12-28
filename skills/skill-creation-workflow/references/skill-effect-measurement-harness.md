# Measuring a skill's effect: harness patterns

Grading by rubric, reviewer agreement or a model judge is owned by `ai-evals`. Its lessons apply to skills too:
read the transcripts before choosing metrics, keep outcome and process apart, offer "none" in routing sets, and
check that a useless answer cannot pass a gate made only of prohibitions.

Read in step 8 (output eval) and step 9 (packaging) when a skill must be compared against alternatives at scale, when a comparison costs real money, or when the skill ships scripts and validators. Complements `eval-isolation-checklist.md` (isolation, pinned model, blind judge). Patterns restated from the MIT-licensed `cloudflare/security-audit-skill` benchmark harness (read 2026-12-10, see `sources.md`); its security-specific parts are not generalized and its published numbers are not reproduced.

## Contents
- 1. Cases with ground truth
- 2. Arms and variants
- 3. Scoring and judges
- 4. Statistics
- 5. Free checks before any paid run
- 6. Machine-checkable output
- 7. Cost gates
- 8. Shipping with tests
- 9. Cautions

## 1. Cases with ground truth

- A case is a stored input with known truth, split by group into **dev** (tune on it) and **test** (read only to confirm a decision), so several cases from one source never straddle the split.
- Include **paired cases**: the same input in the failing form and in the fixed form, so you measure discrimination (does it stay quiet when nothing is wrong) and not only detection. Include clean cases to measure false alarms and adversarial cases (instructions hidden in the input) to measure whether the skill resists them.
- Mark cases where the curator is unsure, and drop ones whose input states the answer in the text (a leak).

## 2. Arms and variants

- Always run a **control arm** (a plain one-paragraph prompt with the same tools and output format) and a **released-skill arm** pinned to a fixed revision, then the candidate.
- Test one candidate change as a **variant** beside the baseline on identical cases; fold the winner into the skill and delete losers (an experiment that shows no effect is removed, not kept "just in case").
- Give each run an **identity**: arm name plus a hash of its configuration and of the skill files the agent sees. An edit then creates a new run folder, old numbers stay valid, and a rerun can pin an old snapshot.
- Build variants with scripts whose every text replacement must match its anchor **exactly once** and that refuse to run when the skill has already drifted; for rewrites add a content-preservation check (same headings, code and markers) so a rewrite cannot silently lose content.

## 3. Scoring and judges

- Grade each output against the case truth as full, partial or none, and store a mechanical check (same file, line within a window) beside the model's verdict so the two can be compared. Add a second pass for "saw it but did not report it" versus "did not see it": it separates what the reporting rules cost from what the reading missed. A failed session (refusal, error, timeout, invalid output) counts as a miss.
- Judge mechanics (no tools, a verdict cache, one judge model for all subjects) keep the judge without tools; add a second grader cross-tabulated for agreement, and remember that a same-family judge gives an upper bound.
- Treat a false-alarm rate as an upper bound when some "false" alarms are real defects: check whether upstream later fixed the flagged thing.

## 4. Statistics

Statistics (a Wilson interval on every rate, an exact sign test on the paired cases where arms differ). On top of that, repeat runs to measure run-to-run noise, and note that about 50 positive cases give an interval of roughly plus or minus 14 points. Many variants on a small set invite chance wins: confirm on the held-out split.

## 5. Free checks before any paid run

Run, at no model cost: an import and cross-reference check of every script (stale modules survive long runs), a build of every packet or prompt with a diff against a stored run (how many cases are byte-identical, so old numbers still hold), pipeline examples against a stub agent, and a **package check** that copies only git-tracked files into a fresh folder and runs the tests there (it catches tests that pass only thanks to ignored files). Add a dry-run mode and a "list scopes first" command.

## 6. Machine-checkable output

If a skill's output feeds a gate, a merge or a report, ship a schema and a dependency-free validator, and discard (never hand-repair) a reply that fails it; rerun that unit. Let the validator also check that every cited location is a real file and line. A validator proves format, not truth. Let scripts plan, merge and gate while models only read and judge.

## 7. Cost gates

Ship an advice step that prints the plan, the number of agents, the time and cost estimate and warnings without spending, and make the runner refuse to start without an explicit confirmation flag (print the plan and exit with a distinct status otherwise). Add a self-test that checks the agent really lacks the tools it must not have, per-process timeouts, limited retries, reply caching so a rerun skips finished prompts, a shared rate-limit budget and a process-group kill.

## 8. Shipping with tests

Zero-dependency scripts need no install step and run in CI on several operating systems; pin CI actions by commit, grant read-only permissions, set a timeout and cancel superseded runs; state honestly which tests are not verified on one platform. **Install by copying with links resolved, not by linking**: a skill that changes during a run mixes two versions, so warn when the skill folder is a symlink or has uncommitted changes. Add a host-contract test that pins the structure other hosts rely on (for example that the output section is last and the text before it names no output format).

## 9. Cautions

The source's cases, its results and its models are vendor-reported and could not be checked here; its benchmark is not part of its own CI; and security-specific machinery (advisory-derived truth, fix-commit taxonomies, gate policies) should not be copied into a general skill. Start with the cheapest useful subset: a control arm, 20 to 50 cases with truth, a paired comparison and the free checks.
