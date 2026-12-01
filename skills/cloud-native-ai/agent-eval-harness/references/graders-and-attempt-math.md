# Graders and attempt math

Read when building a model grader, computing pass@k or pass^k from samples, or choosing the number of attempts.

## Model grader checklist

1. **Fixed judge.** Pin the judge model id and prompt text; inject the judge as a parameter of the harness so tests can replace it with a stub. A silent judge upgrade changes every number.
2. **Written rubric.** One criterion per judgement, a small scale (pass/fail or 1 to 4), an anchor example per level. Ask for the evidence quote before the verdict.
3. **Blind.** The judge does not see which variant produced the output, the variant's name or the previous score. Shuffle order when comparing two outputs.
4. **Calibrate.** Label a sample (20 to 50 cases) by hand, run the judge, record agreement. Low agreement means rewrite the rubric, not trust the judge more.
5. **Cross-check.** Where a code check exists for part of the outcome, run it beside the judge; disagreement is a finding.
6. **Cost note.** A judge call per attempt multiplies suite cost; count it in the budget.

## Code grader hygiene

- Assert on state (file contents, rows, exit status), not on the agent's wording.
- Allow valid alternatives (several correct files, equivalent formatting) or you grade style.
- Run it on a known-good and a known-bad output before trusting it.

## Attempt math

Let a case have n recorded attempts, c of them passing, and let k be at most n.

- pass@k (any of k passes), unbiased estimate: `1 - C(n-c, k) / C(n, k)`; equals 1 when `n - c < k`.
- pass^k (all k pass), unbiased estimate: `C(c, k) / C(n, k)`; equals 0 when `c < k`.
- Independence shortcut with success rate p: pass@k = `1 - (1-p)^k`, pass^k = `p^k`. Real attempts are rarely independent (same prompt, same fixture), so prefer the sample estimates above.
- Suite value: average the per-case estimates; keep the per-case table.

Worked example: n = 5, c = 4, k = 3. pass@3 = 1 (only one failure, so any 3 contain a pass). pass^3 = C(4,3)/C(5,3) = 4/10 = 0.4. The same agent looks perfect or shaky depending on the question asked.

## Choosing n

- n = 1 is a smoke test only.
- n = 3 to 5 per case is a usual gate.
- To tell two close variants apart, increase n or the case count until the difference exceeds the run-to-run spread you measured by re-running the baseline several times.
- Report counts with the percentage; with few cases a single case moves the rate by a large step.

## Flaky cases

A case that passes some attempts and fails others is information: mark it flaky, keep the attempt table, find the nondeterminism (fixture, clock, ordering, grader) before adjusting the threshold.
