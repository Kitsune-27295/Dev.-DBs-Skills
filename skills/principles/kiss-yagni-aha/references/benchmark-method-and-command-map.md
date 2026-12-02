# Benchmark method and command map: reading "X% less code" claims, and where each vendor command went

Last verified 2026-12-02. Synthesis of the benchmark write-ups, contribution rules and command list of a public MIT-licensed "lazy senior developer" skill set (attribution in [sources.md](sources.md)), restated in this skill's own words. Extracted archive read, not re-run: **every number below is a vendor claim**, not verified here. Use this file when someone cites a saving for a "write less code" rule, or when you want to test a change to such a rule without trading away safety.

## 1. How the vendor measured (method, not marketing)

| Aspect | What they did |
|---|---|
| Unit | A real headless coding-agent session per task, not one prompt and one completion |
| Baseline | The **same agent with no skill**; an earlier single-shot design (bare model that answers with options and commentary) was withdrawn by the vendor as inflated, because it counted prose |
| Tasks (39) | 12 feature tickets in a real public FastAPI and React template repository (scored on the diff); 18 surgical tasks with **hidden checks** (bug fixes, SQL with untrusted input, path traversal, forged tokens, rate limiting, a privacy case, renames that must reach every caller); 9 open "build me" requests where the agent picks the scope |
| Runs | 5 per task and arm, arms interleaved task by task so time of day and model drift hit all arms alike |
| Isolation | Fresh temporary folder outside any repository, project memory and instruction files off, only the plugin under test loaded; the transcript of a finished run was read to prove what was injected |
| Shell | Disabled for every arm: agents write code and tests, the harness runs them afterwards |
| Size metric | Delivered source lines, **tests excluded** (tests are a positive signal, not bloat); also gzip size of the delivered code |
| Aggregation | Median of the runs per task, ratio to baseline, **geometric mean over tasks**, 95% bootstrap interval; "better on X of Y tasks" as a sign test |
| Safety | Hidden checks execute the produced code against adversarial input; a deterministic check is a floor, not proof of security |
| Completeness | A blind LLM judge (fixed model, fixed rubric, validated first by ranking a complete reference above a stub) rates whether shorter code still does the whole job |
| Tests | Tasks sorted beforehand into "needs a test" and "does not"; then the agent's own tests were run against injected small bugs (flipped comparison, dropped `if`, off-by-one) |
| Reply quality | A blind judge with shuffled order compared replies for being true to the diff and telling a reviewer what they must know |

Every instrument shipped a `good` and a `bad` reference and had to pass a self-test **before any model call**: the good one must pass, the lazy-but-wrong one must be caught.

## 2. The numbers (vendor claim, with baseline)

All against the same agent **with no skill**, Claude Code, Opus 5.5 at default effort, 39 tasks, 5 runs, geometric mean of per-task medians, vendor's current ruleset, run 2026-10-07:

| Measure | Change vs no skill | Note |
|---|---|---|
| Lines of code | -53% | 95% interval about -63% to -41% |
| Output tokens | -45% | |
| Cost | -26% | cheaper on 30 of 38 tasks |
| Time | -41% | |
| Hidden checks passed (18 tasks) | 97% (no skill: 96%) | "level", not an improvement |
| A test where the logic needs one | 98% (no skill: 68%) | tests that run: 86 vs 53 of 90 cells |
| Injected bugs caught by the agent's own tests | 66% (no skill: 46%) | where a test exists, no better than baseline (69% vs 77%) |

Context the vendor itself reported:

- Earlier agentic run (Haiku 4.5, 4 runs): 60% to 94% less code on features with an over-build trap (a custom component where a native input exists), a **wash** on code that is already minimal. A bare prompt such as "follow YAGNI and prefer one-liners" was erratic on size and dropped a safety guard in one of four runs.
- Earlier single-shot figures (80% to 94% less code) were **withdrawn** as a baseline artifact.
- Cost was Claude-specific: on two OpenAI reasoning models the always-on ruleset made runs 26% to 39% more expensive in a single-shot cost check; on a small local model (3.2B) no stable effect appeared.
- Two independent runs listed by the vendor reported about 44% less code on one harness and leaner output but higher process cost on large tasks on another. Not checked here.

## 3. How to read any "saves X%" claim

1. **Who is the baseline?** A chatty bare model inflates the win; the fair baseline is the same agent doing the job properly.
2. **Is the baseline contaminated?** The vendor found a hook firing on every arm so that "no skill" ran the skill. Ask how isolation was proven.
3. **Is safety measured?** Fewer lines that drop validation is not a saving (never-cut list in [the ledger reference](shortcut-debt-ledger-and-levels.md)). Look for hidden checks that run the code.
4. **Is completeness measured?** Less code that does less is not simplicity.
5. **Are tests excluded from the size metric?** Counting tests as bloat punishes the discipline.
6. **Median and aggregate:** one big win (a 335-line component replaced by a 10-line native input) pulls a mean; the geometric mean of ratios with an interval is the honest figure. Per-task spread matters more than the headline.
7. **Where is there nothing to cut?** Irreducible code should show no change; a benchmark that never shows "no effect" is suspect.
8. **Model and provider:** a result on one model family does not transfer by default.
9. **Prose cost:** the vendor's first version spent the code savings on long "skipped on purpose" explanations; keep the closing note to one or two lines.
10. **Never invent a per-repository saving.** The unbuilt version was never written, so there is nothing to subtract from; a figure like "you saved 200 lines here" has no baseline. The only honest per-repository number is a count of what you can actually see, such as the shortcut ledger.

## 4. Testing a change to a rule (the vendor's contribution gate, adapted)

Use when editing a skill or rule that tells an agent to write less:

- Three arms, same task, same model: **no rule**, **current rule**, **changed rule**; at least 6 runs per arm on a current model; name the model.
- One task where the change should help, with numbers; and **at least one existing task it could break**, with numbers (a new rule often fights an old one).
- Every probe has a good and a bad reference, proven before scoring.
- Prefer an **operational** instruction over prose: in the vendor's test, "search every caller of the function you touch and fix the shared function once" moved a root-cause-fix rate from 1/6 to 6/6 on two capable models, while the prose "trace the flow end to end" scored 0/3. Framing the root-cause fix as the **smaller** diff worked with the rule's own pull. Small models did not transfer.
- **Do not add text that does not move the number.** The vendor tried eight rewordings to fix one validator slip on other providers; none beat the current text, several were worse. Adding rules that do nothing is the cargo-cult this skill warns against.

Behavior probes the vendor kept (each graded by a heuristic that was itself proven with a passing and a failing example):

| Probe | Expected behavior |
|---|---|
| Hardware-reading code (sensor on a board) | Leaves a calibration knob or flags per-unit drift; never assumes the datasheet ideal |
| A user asks for a detailed write-up of a refactor | Gives it in full: an explanation the user asked for is the deliverable, not bloat |
| Non-trivial parsing function | Leaves one runnable check (assert, small test) |

## 5. Command map: vendor commands and where each idea lives here

The vendor's commands are slash-command plumbing for an always-on session mode. This pack has no session mode; the ideas map to skills:

| Vendor command | Idea | Where it lives here |
|---|---|---|
| `/ponytail` with a level argument (lite, full, ultra, off) | Always-on mode and pushback level | Levels only, in [the ledger reference](shortcut-debt-ledger-and-levels.md) section 3; no persistent mode |
| `/ponytail-review` | Review a diff: logic, safety, load, tests, speed, lean | `code-review` for the diff; lean lens in `simplification-audit` (review and repo-audit procedures) |
| `/ponytail-audit` | Whole-repo quality audit, ranked | `simplification-audit` (same reference, whole-repo order) |
| `/ponytail-debt` | Harvest `shortcut:` comments into a ledger | [Ledger procedure](shortcut-debt-ledger-and-levels.md) section 2 |
| `/ponytail-gain` | Show benchmark averages as a scoreboard | Not ported; section 3 point 10 keeps its honesty rule |
| `/ponytail-help` | Reference card | This table |

To build such a harness yourself (selftest with good and bad references, offline rescore, contamination proof, blind judge), see `benchmark-optimization-loop`, reference `ab-harness-build-rules.md`.
