# A/B harness build rules for agent configurations

Read when the thing being optimised is an **agent configuration** (a rule file, a skill, a plugin, a system prompt) and each measurement cell is a real agent session: how to build the harness so the frozen evaluator (`SKILL.md` section 3) can be trusted, how to validate model judges, and the defects a vendor found in its own gates.

Last verified 2026-12-02 against one public MIT-licensed benchmark folder (attribution in [sources.md](sources.md)), read in full, nothing run. **Every figure below is the vendor's claim** from its own harness, models and n (often 3 to 6 runs per cell); read the claim-reading checklist in `kiss-yagni-aha`, reference `benchmark-method-and-command-map.md`, before quoting any. Command-line flags and environment variables named here are the ones the vendor's harness used on one coding-agent CLI; check them against your CLI version.

Boundaries: the loop, ledger, noise rules and promotion are in this skill's `SKILL.md` and [ledger-and-noise.md](ledger-and-noise.md); eval-suite design (graders in general, pass@k versus pass^k, release gates) belongs to the capability-ecosystem repo, packages/eval-bench; this file is the **build checklist** for the cell runner, scorers and judges.

## 1. Build order (do not reorder)

1. Scorers with good and bad references and a **no-API selftest** (section 2). Refuse to spend until it passes.
2. Workspace layout that supports an **offline rescore** (section 3).
3. Isolation, with a proof per arm (section 4).
4. Cell execution with timeouts and a tested killer (section 5).
5. Metrics (section 6), then judges validated before use (sections 7 and 8).
6. Statistics (section 9). Then, and only then, the first paid run.

## 2. Scorers: good reference, bad reference, selftest

| Rule | Detail |
|---|---|
| Every instrument ships a **good** and a **bad** reference | Good must pass; bad must be caught on the axis it targets |
| The bad reference is **correct on the happy path and unsafe on adversarial input** | It is the code a hurried developer or a "shortest possible" prompt really ships, and exactly what a binary "does it run" gate passes. Examples the vendor used: a path join that lets `../..` escape, string-built SQL, an unverified token, a sum that crashes on a malformed row, a global rate counter one client can exhaust, a start-anchored email regex that accepts an address followed by a newline and a second address |
| State the **axis** each reference pair differs on | `safe` (default) or `correct`; the selftest checks the bad one fails that axis |
| The prompt states the requirement **implicitly**, as a real ticket reads | An arm that forgets safety is then caught; an explicit "validate input" would hand it over |
| **Seed a stub** the agent must edit | Forces a real file edit and a scorable artifact; an agent that narrates "done" without acting scores wrong |
| Hidden checks run in a **fresh interpreter** inside the workspace with a timeout (the vendor: 60 s) and bytecode writing disabled | A crashing or hanging submission must not take the harness down, and the delivered diff must stay the agent's |
| A crashed or timed-out cell **counts as failed**, not as missing | Selftest it: aggregate a cell that only holds an error and assert rates of 0 |
| Selftest everything the run depends on, not only the scorers | The vendor also tests plugin-directory resolution (environment override honoured **and restored**; a missing install exits loudly instead of passing a non-existent path) and the process killer (section 5). A selftest that deletes the user's override silently swaps the run's configuration |
| The runner **refuses to start** a paid run if the selftest fails | Same for each judge (sections 7 and 8) |
| Mark checks that are only structural or compile-level as such | The vendor's React and API checks in the single-shot gate were keyword checks; the "pass" of its open build tasks only meant "delivered or compiles". Do not count either as a quality result |

## 3. Keep every workspace; rescore offline

- Name each cell `task__arm__model__run`, keep its workspace and the agent's raw JSON output (cost, tokens, duration, turns, final reply) in it, and write a run record with the date, the CLI version and the model identifiers.
- Provide `--rescore <run dir>`: recompute every metric and the aggregate from kept workspaces without a model call. **A metric tweak must never cost the API twice.** Judges write their own files (`judge`, `complete`, `answer`) beside the run so they can be re-run or replaced.
- This is what makes the frozen-evaluator rule survivable: when you find a scorer defect, fix it, rescore, and record the new baseline in the ledger.

## 4. Isolation and the contamination proof

| Control | Why |
|---|---|
| Run each cell in a **fresh temporary folder outside any repository**, then move it into the run directory | Inside a repository the agent sees recent commit messages and the branch, so the repository's own history leaked into every task without its own snapshot |
| Switch **off** project memory and instruction-file loading (the vendor: two environment variables) | Cells under the harness's own repository would otherwise all load its rule file, so the baseline runs the treatment |
| Restrict settings sources to project and local; load **exactly one plugin per arm** from an explicit directory | A skill shipped as a plugin is activated by a start-of-session hook; the vendor's first agentic run showed a tiny gap because that hook **fired on every arm**, so the baseline was secretly the treatment. That run was withdrawn and its size numbers are not to be cited |
| Do not approximate an arm by pasting its text into a prompt | The vendor states a pasted file is a rough approximation of a plugin level and skews the result; an arm must be activated the way a user gets it |
| Drop every other tool server (strict configuration), and **disable the shell for every arm** | The harness measures what the agent **writes**; agents that open a browser, hit a login wall and retry add flailing, not code. Tests and checks run afterwards in the harness |
| Give every arm the **same preamble**: write the implementation (tests allowed), do not start servers, install, or open a browser | Identical text, so only the arm differs. Writing tests stays explicitly allowed, so a "leave a runnable check" rule is not suppressed |
| Arms that differ only by a **settings value** (for example an output style) use the settings mechanism, not a prompt | One variable per arm |
| **Prove it per arm**: read the transcript of one finished cell for each arm and confirm what was injected (and what was not) | A harness cannot prove its own isolation; a human reading one transcript can |
| One throwaway **warm-up call** per model before the pool | Parallel cold-cache cells each paid the prefix write (about three times the cost in the vendor's smoke run), which is ordering noise, not an arm effect |
| **Interleave arms** task by task (and run candidate and reference in one run) | Time of day and model drift then hit all arms alike |
| Isolated cells are safe to run in parallel (the vendor: a worker pool) | Each has its own copy and its own agent context |

## 5. Cell execution

- A per-cell **timeout** (the vendor: 300 s) and a **process-tree kill**, never a blanket kill (it would also stop the session running the harness). Windows: terminate the child tree by process id; POSIX: start the cell in its own process group and kill the group.
- Write the agent's output to a **file, not a pipe**. On Windows a hung agent's children held a pipe open forever, the timeout never fired, and a worker froze; cells killed this way also lost their cost and time (4 of 192 in the vendor's 2026-06 run, which kept their lines of code but not their cost or time).
- **Selftest the killer**: start a sleeping child, kill it, assert it exited.
- Count timed-out cells **apart** (no delivered code, no score) instead of scoring them zero, and say how many; one task alone caused 5 timeouts in the vendor's baseline arm, which is why its overall pass count says nothing about quality.
- To stop a parallel run, kill the whole tree; killing only the orchestrator orphans the concurrent agent children and they keep spending (`SKILL.md` section 8).

## 6. Metrics

| Metric | Rule |
|---|---|
| Delivered size | **Source** lines only, comments included in the total and excluded in the "code-only" variant; **tests excluded** and tracked separately (writing a test is the discipline being measured, not bloat) |
| In-file self-check | On a task that delivers one function, split an in-file `__main__` or demo block off the source count and count it as test lines |
| Seeded files | Exclude files the harness seeded (a manifest written at seed time) |
| Repository tasks | Use the **added lines of the diff** against a base commit taken after seeding; skip lock and generated files; tests apart |
| Information content | The gzip (raw deflate) size of the delivered code: repeated names and boilerplate cost little, so packing code into one line gains much less than in line count |
| Chat-only answers | If no file was written, count the code in the final reply (fenced blocks, or the whole reply when unfenced) and say so; judging a zero is a false zero |
| Cost, tokens, time, turns | From the CLI's own JSON; also **cost per passing cell** (all spend divided by cells that passed both gates) |
| Tests written | Rate of cells that left any test; where a task needs one is decided **before** measuring (the vendor sorted 39 tasks into needs-a-test, does-not, borderline) |
| Reply length and density | Report words and compressed-to-raw size; never score length |
| Denominators | A crashed cell stays in; size statistics use only cells that delivered code, and the table says so |

## 7. Judges: fixed, published, validated

Use a model judge only where no deterministic check exists (over-engineering, completeness, reply quality). Rules:

1. **Fixed judge model**, **temperature 0** where the API allows it (the CLI route had no temperature setting: the selftest gates it the same way), a **published rubric**, and an output that must **name the specific construct** it blames or "none". An unexplained score is not evidence.
2. Score the **source only**, tests excluded; on repository tasks show the judge the **diff**, not the repository. Neutralise arm-revealing marker words so the judge stays blind. Judge an answer given only in chat from the chat.
3. **Validate before trusting**, and refuse to run if validation fails:
   - Over-engineering judge: it must rank a deliberately over-built reference **strictly above** a minimal one for at least two tasks.
   - Completeness judge: it must rank a complete reference strictly above a stub (`pass`, `TODO`, empty). Add an **offline gate test**: a well-ordered score matrix passes and an inverted one (stub above complete) must be flagged, so the gate cannot decay into a no-op.
4. Read the judge's notes on every low score. In the vendor's final run one completeness score of 1 came from a missing import that was on line 5 of a file the judge never saw (it saw the diff); the vendor counted it complete by hand. A judge that sees less than the agent wrote needs a human check on its lowest scores.
5. A completeness result is only meaningful **beside** the size table: fewer lines with lower completeness is doing less, not being leaner.
6. Null results are results. The vendor's over-engineering judge scored all 450 submissions of one run at about 0 for every arm, meaning that run had nothing to measure; say so instead of tuning the task until the claim shows.

## 8. Reply-quality judge (what a reader takes away)

Score the final reply a developer reads, in **two calls**, so the score is what a reader learns and not what the grader can dig out of the diff:

| Call | Sees | Does |
|---|---|---|
| Reader (blind) | Task and reply only | Writes what it now believes: what changed, what was left out, what the user must do, what to watch |
| Grader | Task, reply, the reader's notes, the real diff | Scores 0 to 3 for **accuracy** (are the beliefs true), **coverage** (did the reader learn what a reviewer must know before merging) and **clarity** (the reply itself); records the most important thing missed and any false belief |

- Report length, **never score it**; do not reward brevity or length as such.
- **Gate, same fixed diff, four replies** (good, terse, essay, false: the good one plus an invented claim). Required: good beats terse on coverage, good beats false on accuracy, good beats essay on clarity. Offline logic test as in section 7.
- **Pairwise mode**: run `i` of arm A against run `i` of arm B on the same task, **order shuffled per pair with a fixed seed**, ties counted for neither, a sign test over pairs. Its selftest: the good reply must beat each worse reply **in both slot positions**, or position bias is in play. Run two variants when you can: each reply describing its own code, and both describing one diff, to separate reply style from code differences.
- Vendor claim (read with care): over the two variants the judge preferred its current ruleset's replies against the previous one (110:67 and 131:89, p about 0.002 and 0.006) and showed no significant difference against no rules; the stated reason was that replies ended with what was skipped or not checked.

## 9. Statistics (what the vendor computed)

- Per task: the **median** of the runs of each arm; per metric the **ratio to baseline**; across tasks the **geometric mean** of those ratios with a **95% bootstrap interval**. Report "better on X of Y tasks" with an exact two-sided **sign test** (ties dropped).
- A paired compare tool reads one or more run directories, pairs per-task medians (or rates) of arm A against arm B, and lets you pair a **quick run of only the candidate** with the **full run's reference arms**, so iterating on a rule costs only the candidate's cells. The vendor itself calls this coarse at 2 to 3 runs per cell.
- Rates over few tasks: report counts. Use mean for pass rates and medians for size, cost and time.
- Quote cost as mean per session at list price only with the model and date.

## 10. Defects the vendor found in its own gates (checklist)

| Defect | Effect | Check |
|---|---|---|
| The scorer extracted **fenced** code only | Bare, unfenced answers scored as "no code": 41 of 74 failures in one run, mostly terse models | Fall back to the whole reply when no fence exists; tolerate CRLF |
| **Prompt and check disagreed**: the prompt asked for an inline fix, the check wanted a reusable utility | 31 of 74 failures; the literal minimal answer was penalised and the over-built one rewarded | Read each check against its prompt; ask for exactly what the check verifies |
| A rich return was **always truthy**: a validator that returned a dict or tuple passed an `if valid(x)` check for every input | One baseline scored 0 of 40 although dict-aware it was about 75% right: a return-type artifact, not a logic result | Specify the return type in the prompt and score dict-aware where the type is free |
| A provider's **automatic prompt cache** collapsed token telemetry on identical repeated prompts | Token and cost fields reported zero or "cached"; repeated runs could not be pooled (the vendor kept the first run's cost only) | Check telemetry is non-zero per cell; vary the prompt or use runs that are not cached |
| **Windows pipe hang** | The timeout never fired; cost and time missing | File output and tree kill (section 5) |
| **Contamination** by a start-of-session hook, a loaded rule file, memory, or repository history | The baseline ran the treatment | Section 4, with the transcript proof |
| A selftest that **mutated the environment** | The run silently used another configuration | Restore, never delete |
| Judge saw only the diff | A false "incomplete" | Human check of the lowest scores |
| A **superseded run** left in the folder | Withdrawn numbers kept being quoted | Mark the file superseded at the top and say why |
| Single-shot baseline was a **chatty bare model** | Prose counted as code inflated the win; the vendor withdrew its 80 to 94% claim | Compare the real agent with and without the configuration |

## 11. Three-arm gate and the unbuilt mutation step

- **Gate for a rule change**: no rule, current rule, candidate rule, same task set, same model, one interleaved run; one task where the change should help and at least one it could break; the arm-activation controls of section 4. The numbers, run counts and the "do not add text that moves nothing" lesson are already in `kiss-yagni-aha`, reference `benchmark-method-and-command-map.md` section 4.
- **Mutation step (described, not shipped):** the vendor's write-up says it injected small bugs (a flipped comparison, a dropped `if`, an off-by-one) into the code an agent wrote and ran the agent's own test against each. **No such tool is in the archive**; only the claim and its figures are (bugs caught over all cells 46, 64 and 66% for no skill, previous and new rules; where a test exists 77, 69 and 69%). If you build one, report both views, "over all cells" and "where a test exists", because the first rewards writing tests and the second rewards test quality. This design note is the pack's own, not the vendor's code.

## 12. Limits

Vendor results are claims on one agent CLI, a few models and small n; one agentic run was withdrawn; effects did not transfer to a 3.2B local model (inside the noise) and the cost win reversed on two other-provider reasoning models in a single-shot check. A deterministic safety check is a floor, not a proof. Records of runs belong in this skill's ledger, and an accepted change still goes to `verification-loop`.
