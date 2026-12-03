# Sources — Application Performance

Every URL below was re-checked on 2026-11-27 (WebFetch; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [web.dev — Web Vitals](https://web.dev/articles/vitals) | 200 OK, read (page updated 2024-10-31) | LCP 2.5 s, INP 200 ms, CLS 0.1 "good" targets (the page text gives no "poor" bounds), 75th percentile split by mobile and desktop, INP replacing FID, field vs lab, TBT as the INP lab proxy, Lighthouse cannot measure INP |
| [web.dev — Optimize LCP](https://web.dev/articles/optimize-lcp) | 200 OK, read (updated 2025-03-31) | Four LCP subparts, ideal shares (about 40, under 10, about 40, under 10), procedure, fix order by likely impact |
| [web.dev — Optimize INP](https://web.dev/articles/optimize-inp) | 200 OK, read (updated 2025-09-02) | Three interaction phases, field-first diagnosis, yielding, layout thrashing, DOM size, `content-visibility` |
| [web.dev — Performance budgets 101](https://web.dev/articles/performance-budgets-101) | 200 OK, read (no date shown) | Budget types, per-page-type budgets, defaults (TTI under 5 s, 170 KB), CI enforcement, continued real-user monitoring |
| [web.dev — Learn Performance](https://web.dev/learn/performance) | 200 OK, but the page is now the resource-hints module; no web-worker content (changed since last pass) | Nothing; the earlier worker claim was re-sourced to MDN |
| [MDN — Using web workers](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers) | 200 OK, read (added 2026-11-27) | Workers as background threads, no DOM access, `postMessage` copying, intended for heavy computation |
| [Chrome DevTools — Performance](https://developer.chrome.com/docs/devtools/performance) | 200 OK, read (summary) | Incognito recording, CPU throttling (4x in tutorial, 20x suggested for low-end), long-task red triangle, flame chart axes, forced reflow warnings |
| [Chrome DevTools — Performance reference](https://developer.chrome.com/docs/devtools/performance/reference) | 200 OK, read (summary) | Live metrics, Insights sidebar, field comparison, call tree, bottom-up, ignore list, 50 ms shading |
| [Brendan Gregg — The USE Method](https://www.brendangregg.com/usemethod.html) | 200 OK, read | Definitions, interpretation (100%, bursts, about 70%, any saturation), limits (caches excluded, software resources secondary) |
| [Brendan Gregg — Flame Graphs](https://www.brendangregg.com/flamegraphs.html) | 200 OK, read | x axis not time, width as share, plateaus, on-CPU only, flame chart vs flame graph |
| [Google SRE book — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | 200 OK, read | Four golden signals, percentiles and exponential buckets, failed vs successful latency |
| [Amdahl's law (Wikipedia)](https://en.wikipedia.org/wiki/Amdahl%27s_law) | 200 OK, read | Formula and the 10% / 10,000x example (about 1.11x); the limit is derived from the formula, not stated there |
| [Little's law (Wikipedia)](https://en.wikipedia.org/wiki/Little%27s_law) | 200 OK, read | `L = lambda x W`, stationarity, effective arrival rate, short-window caveat |
| [Node.js — Profiling guide](https://nodejs.org/en/learn/getting-started/profiling) | 200 OK, read | `--prof` / `--prof-process` workflow; example 5.33 to 19.46 requests per second (about 3.7x), about 52% of ticks in one native function |
| [Python docs — profile](https://docs.python.org/3/library/profile.html) | 200 OK, read (newest docs) | `profiling.tracing` with `cProfile` alias, `profiling.sampling`, `profile` deprecated since 3.15 (removal 3.17), deterministic vs statistical, clock tick about 1 ms |
| [MDN — Server-Timing](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server-Timing) | 200 OK, read | Header syntax, `PerformanceServerTiming`, `Timing-Allow-Origin`, security cautions |

## Ideas-only sources (no text reused)

- Third-party skill read for ideas, no text reused (a performance-investigation skill from a third-party harness; license not confirmed): the measurement card, separating backend and browser measurements, excluding network and model latency with an explicit statement, a negative control for budgets, checking retained memory with time.
- Internal project skill read for the method only, no text reused: the end-to-end triage order and the "one slow thing or many fast things" question.

## Reading limits

- Pages were read through a fetch tool that returns a model-written summary, not raw HTML; wording is paraphrased from those summaries.
- The Python docs page does not document `python -m cProfile -s ...` flags or `pstats` column names, and the Node pages read do not cover `--inspect`; those details are not re-verified and the skill says so.
- No scripts exist in this skill.

## Claims not adopted as fact

- Any "N times slower" figure for a particular database feature from an internal skill.
- The USE method's "about 80% of server issues with 5% of the effort": the author's own estimate, not a measured result.
- The Node guide's requests-per-second table: one run on one machine, not a general speedup.
- The web.dev default budget numbers (TTI under 5 s, 170 KB): they assume baseline devices and networks and may not suit your audience.
- The triage order: a heuristic from experience, not a published standard.
- "Worker overhead dominates small tasks": my judgment, not stated by MDN.

## ECC merge deltas (2026-12-01, ticket 73)

Origin: the ECC observation fichas (ECC repo v2.2.3, MIT; ideas only, no source text copied, nothing of the source read by this builder).

| Origin id | Ficha pointer | Delta taken | Where it lives |
|---|---|---|---|
| `benchmark` (skill) | ECC-skills-S00.md, "MERGE / REJECT (deltas e razoes)" | Versioned JSON baseline; percentiles and build times as metrics | `SKILL.md` section 2 |
| `data-throughput-accelerator` (skill) | ECC-skills-S01.md, "MERGE / REJECT (resumo)" | Stage separation, live tail first, manifest-driven idempotent writes, accounting block | `references/pipeline-and-latency-critical-paths.md` section 1 |
| `latency-critical-systems` (skill) | ECC-skills-S03.md, "Deltas dos MERGE" | p50/p95/p99, freshness and queue depth as separate metrics; segment map; optimisation order; stale-data canaries | same file, section 2 |

Already covered, not added: percentiles beyond averages and raw-sample recording (section 2), one-change-per-measurement and negative control (sections 6 and 7), cache design (`caching-strategies`). The performance-optimizer agent adds nothing; the iterate-on-a-metric loop is `benchmark-optimization-loop` (linked, not restated).

Claims not adopted: the optimisation order in the latency section is a heuristic ordering from the ficha, not a published standard.

---

## Merged from `benchmark-optimization-loop` (2026-12-03)

# Sources - Benchmark Optimisation Loop

## Origin

- Idea: ticket 32 and the maintainer's clean-room spec sheet entry for `benchmark-optimization-loop` (summarized in own words; the ECC source itself was not read). Ideas used: preconditions before any change, frozen metric/samples/evaluator, one hypothesis per variant, hard-constraint rejection, failures stay in the denominator, per-run record, promote the best admissible variant and re-run baseline and winner, agent self-score is not acceptance, authorise cost and production load. Wording, tables, the noise guidance and the held-out-sample rule are original.
- Neighbors read for boundaries: `application-performance`, `diagnosing-bugs`, `verification-loop`; grader and attempt material lives in the capability-ecosystem repo (packages/eval-bench), not restated.
- No web page was fetched.

## Licence

The source is MIT with no restriction (per the ticket); no text was copied regardless. This skill is covered by this repository's licence.

## Baseline gaps (agent without the skill)

Real requests: (1) "make this 3x faster without losing correctness"; (2) "improve the hit rate of this prompt or pipeline"; (3) "reduce the cost per task". Typical baseline: starts editing before fixing a metric or a baseline, reuses the sample set it tuned on, drops failed samples from the rate, changes the evaluator or samples mid-way, bundles several changes, keeps no run record, declares success from its own estimate, ignores noise, and runs paid or production-touching benchmarks without asking. The skill closes these gaps with preconditions, freezing, a ledger, held-out samples, noise rules and an authorisation rule. Baseline reasoned from request types, not a scored run.

## Claims not adopted

- No numeric speed-up, hit-rate or cost figure is promised.
- Repeat counts (5 to 10 baseline runs) are starting values, not laws.
- Scored trigger and output evals have not been run against a host.

## Reading limits

Own synthesis; nothing verified against an external benchmark.

## Merge 2026-12-02 (A/B harness build rules; own restatement, no source text copied)

| Source | Status / date | What it contributed |
|---|---|---|
| Public "ponytail" skill set, MIT, Copyright (c) 2026 DietrichGebert, https://github.com/DietrichGebert/ponytail; files read in full: `benchmarks/README.md`, `benchmarks/agentic/README.md`, `run.py`, `judge.py`, `complete.py`, `answer.py`, `compare.py`, `tasks.py` (docstring, scorers, check scripts and task table; the long seed texts skimmed), `benchmarks/correctness.js`, `behavior.js`, `behavior.yaml`, `loc.js`, `benchmarks/arms/*`, `benchmarks/results/*` (10 write-ups), `tests/behavior.test.js`, `tests/correctness.test.js` (header) | Extracted archive read 2026-12-02; not re-fetched live, not run; treated as untrusted data | [A/B harness build rules](ab-harness-build-rules.md): scorer selftests with good and bad references, implicit requirements and seeded stubs, offline rescore, isolation and contamination proof, cell execution and the process-tree killer, size and test metrics, judge validation gates, the two-call reply judge and its pairwise mode, statistics, the vendor's own gate defects, the three-arm gate pointer |

Not taken: the single-shot promptfoo configuration files, the per-model price tables and cost-verification numbers, the caveman control arm text, the seed code of the 39 tasks, and the vendor's marketing figures (kept only as labeled claims in the reference).

Not adopted as fact: every number is the vendor's claim from its own harness, models and small n; the 2026-06-17 agentic run was withdrawn by the vendor (contaminated baseline) and its size figures are not used. The mutation step described in the vendor's 2026-10-07 write-up is **not present** in the archive (a search found only the text mention), so it is recorded as a described, unshipped step, and the build advice for it is this pack's own. The write-up's judge model names differ from the code defaults (the code default is a Sonnet-class model; the write-up names an Opus-class model for the completeness run); the reference does not name a judge model as a requirement. One correction to the first-pass ledger: the token-telemetry defect was the provider's **automatic prompt caching** on identical repeated prompts, not the evaluation tool's own cache. Flags and environment variables are those of one agent CLI version and may have changed.
