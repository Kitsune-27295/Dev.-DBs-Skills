# Sources — CI Test Reliability

Every URL below was re-fetched during the rebuild on 2026-11-27 (WebFetch; curl for pages whose body the summarizer cut off). Claims were re-checked against the page text.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://vitest.dev/guide/parallelism | 200 OK, re-read | Default `forks` pool, `threads`, `maxWorkers`, `fileParallelism`, `test.concurrent` shares a worker |
| https://vitest.dev/guide/improving-performance | 200 OK, re-read | Isolation on by default; `isolate: false` shares module state |
| https://vitest.dev/guide/cli | 200 OK, re-read | `--shard=<index>/<count>`; not usable with watch mode |
| https://vitest.dev/guide/common-errors | 200 OK, re-read | `TZ` and `process.chdir()` limits in the threads pool |
| https://vitest.dev/guide/mocking/timers | 200 OK, re-read | `waitFor`/`waitUntil` and `expect.poll` advance fake timers |
| https://vitest.dev/api/vi | 200 OK, re-read | `stubEnv`, `stubGlobal` and unstub helpers; `waitFor` defaults 1000 and 50 (stated in code comments only) |
| https://vitest.dev/config/retry | 200 OK, re-read | Default 0; object form marked 4.1.0+ (page shows v5.1.2) |
| https://vitest.dev/config/testtimeout | 200 OK, re-read | 5,000 ms Node, 15,000 ms in browser mode |
| https://vitest.dev/config/hooktimeout | 200 OK, re-read | 10,000 ms Node, 30,000 ms in browser mode |
| https://jestjs.io/docs/timer-mocks | 200 OK, re-read | `runAllTimers` aborts after 100000 timers; `runOnlyPendingTimers`; `useRealTimers` |
| https://jestjs.io/docs/cli | 200 OK, re-read | `--runInBand`, `--maxWorkers`, `--shard`, `--detectOpenHandles`, `--forceExit`, `--testTimeout` (5000) |
| https://docs.pytest.org/en/stable/how-to/tmp_path.html | 200 OK, re-read | `tmp_path`, `--basetemp` is cleared, last 3 base directories kept |
| https://docs.pytest.org/en/stable/how-to/fixtures.html | 200 OK, re-read | Reverse teardown order; one state-changing action per fixture |
| https://pytest-xdist.readthedocs.io/en/stable/distribution.html | 200 OK, re-read | `-n`, `--dist` modes, `xdist_group` |
| https://nodejs.org/api/test.html | 200 OK, first 100,000 characters read; rest checked by grep on the markdown source | Process isolation default, `mock.timers`, `context.waitFor` exists, tag filter (Stability 1.0, v26.2.0), `--test-randomize` (Stability 1.0, v26.1.0) |
| https://nodejs.org/api/cli.html | Markdown source fetched with curl | `--test-concurrency` flag entry |
| https://nodejs.org/api/net.html | 200 OK, re-read | Port 0 and `server.address().port` after `listening` |
| https://nodejs.org/api/fs.html | Page text cut off before the sections; confirmed from the markdown source with curl | `mkdtemp` trailing separator; `rm` `maxRetries` and `retryDelay` for `EBUSY`, `EMFILE`, `ENFILE`, `ENOTEMPTY`, `EPERM` |
| https://nodejs.org/api/process.html | 200 OK, first 100,000 characters read | Env names case-insensitive on Windows; `SIGTERM` unsupported on Windows; kill emulation for `SIGINT`, `SIGTERM`, `SIGKILL` |
| https://nodejs.org/api/child_process.html | 200 OK, first 100,000 characters read | Env case rule; `.bat`/`.cmd` need a shell; `spawn` with `shell` not recommended (DEP0190) |
| https://docs.github.com/en/actions/using-jobs/using-a-matrix-for-your-jobs | 200 OK (redirects to the how-tos run-job-variations page) | `include`, `exclude`, `fail-fast`, `continue-on-error`, `max-parallel` |
| https://docs.github.com/en/actions/using-jobs/using-concurrency | 200 OK (redirects to the how-tos control-workflow-concurrency page) | Groups, `cancel-in-progress`, pending replacement, case-insensitive names |
| https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax | 200 OK, checked by curl | Job `timeout-minutes` default 360; step `timeout-minutes` max 360, positive integer |
| https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html | 200 OK, body read via curl | Flaky definition; 1.5% runs, almost 16% tests, 84% transitions; 3-in-a-row marker; auto-quarantine can mask a race |
| https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html | 200 OK, body read via curl | 0.5%, 1.6% and 14% flaky by size over a week; r2 0.82 (binary size) and 0.76 (RAM) |
| https://testing.googleblog.com/2020/12/test-flakiness-one-of-main-challenges.html | 200 OK, body read via curl | Four-component taxonomy, hermetic environments |
| https://martinfowler.com/articles/nonDeterminism.html | 200 OK, re-read | Quarantine (examples: eight tests, one week), isolation, no bare sleeps, clock wrapping, doubles, pool-of-one leak trick |
| Third-party skill on CI test reliability (local project skill) | Read for ideas, no text reused; license not verified | Idea checklist only |

Dropped: the 2008 Google "avoiding flaky tests" post (404, never read); the Vitest guide and mocking index pages (nothing adopted).

## Reading limits

- Long Node pages were read in part; the cited sections were confirmed from the markdown source. Interactive examples were not run.
- Windows file-system behavior (busy files, case sensitivity, timestamp granularity, paths, line endings) is labeled known or inferred in the Windows reference; no OS documentation was fetched, only Node's own statements.
- Python `socket.bind` to port 0 is general knowledge; Python docs were not fetched.
- Google figures come from one company's corpus (2016 and 2017 posts) and are priors, not universal rates.
- Jest and pytest pages were read only for the flags and fixtures named. This skill has no scripts or data files, so none were skipped.

## Claims not adopted as fact

- Google percentages are reported only as "reported by the authors".
- A reader comment on the 2020 post (triage by real-failure risk) is a reader's view, not Google policy.
- Fowler's numeric quarantine limits are his examples, not standards.
- That a retry makes a test reliable, or that serial runs are a neutral cost, is not adopted from any source.
- Node's tag filter and randomize flags are early-development features; not recommended as stable mechanisms.
- A 256-job matrix limit was not found on the fetched page and is not claimed.

---

## Merged from `testing-pyramid-and-shapes` (2026-12-03)

# Sources — Testing Pyramid and Shapes

Every URL below was re-checked on 2026-11-27 (first authored 2026-11-22).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Ham Vocke and Martin Fowler, "The Practical Test Pyramid" (dated 2018-02-26), https://martinfowler.com/articles/practical-test-pyramid.html | 200 OK, 2026-11-27 (summarizing fetch, two passes) | Layers, solitary/sociable, stubs vs mocks, in-memory database risk, consumer-driven contracts with Pact, WireMock stub, E2E flakiness, subcutaneous tests, central QA team anti-pattern, the two anti-duplication rules, DAMP and Rule of Three, stage placement by speed and scope, Mike Cohn credited, ice-cream cone |
| Martin Fowler, "On the Diverse And Fantastical Shapes of Testing" (dated 2021-06-02), https://martinfowler.com/articles/2021-test-shapes.html | 200 OK, 2026-11-27 | Jay Fields coined solitary/sociable, Beck's meaning of unit test, honeycomb "unit" equals solitary so the debate is moot, Searls on boundaries over percentages |
| Kent C. Dodds, "Write tests. Not too many. Mostly integration." (page byline 2019-07-13), https://kentcdodds.com/blog/write-tests | 200 OK, 2026-11-27 | Trophy levels (static, unit, integration, end to end), Rauch quote (post of 2016-12-10), mock less, no implementation details, coverage mandate a bad idea, invented ~70% figure |
| André Schaffer and Rickard Dybeck, "Testing of Microservices", Spotify Engineering (2018-01-11), https://engineering.atspotify.com/2018/01/testing-of-microservices | 200 OK, 2026-11-27 (added 2026-11-27) | Primary source of the honeycomb: integration tests the bulk, implementation-detail tests fewer, integrated tests fewest and ideally none |
| Naina Garg, "The Test Pyramid Is Outdated", https://medium.com/@tonainagarg/the-test-pyramid-is-outdated-heres-what-replaced-it-f9795e5f2615 | HTTP 403 on 2026-11-22 and 2026-11-27 | Not read; not used |

## Reading limits

- All pages were read through summarizing fetches; quotes are paraphrased or short.
- The Spotify post was read only as a summary; whether it also covers contract tests was not confirmed.
- The Medium article was never read.
- No scripts, SQL or data files are in this skill.

## Claims not adopted as fact

- "Hourglass" as an anti-pattern: absent from the Fowler articles read; removed.
- "Test allocation ratios": no source gives percentages; the old description's claim is removed. Dodds's 70% is self-described as invented.
- Spring Cloud Contract: not mentioned in the article; removed.
- Fowler's 2021 text does not attribute the two shape pictures to Dodds or Spotify; the Spotify attribution rests on the Spotify post.
- The mapping of shape to architecture (domain engine, web app, service fleet) is this skill's synthesis; Dodds ties his trophy to front-end tooling.
- Adoption figures and "risk-based testing" claims from the unread Medium article.

## ECC merge deltas (2026-12-01, ticket 77)

Origin: the ECC observation fichas (ECC repo v2.2.3, MIT; ideas only, no source text copied, source not read by this builder).

| Origin id | Ficha pointer | Delta taken | Where it lives |
|---|---|---|---|
| `ai-regression-testing` (skill) | ECC-skills-S00.md, "MERGE / REJECT (deltas e razoes)" | Shared blind spot (tests before AI review); sandbox mode and parity test; three typical failure patterns | `SKILL.md` section 4; `references/ai-written-code-and-regression-tests.md` sections 1 to 3 |

Already covered, not added: "every fixed bug produces a regression test" (Quick Decision Checklist item on escaped bugs; section 4 of the new reference only links it to the placement rule). Test registries are `test-collaboration` and per-module regression ledgers are `module-regression` (linked, not restated). The test-coverage command and the pr-test-analyzer agent add nothing.

Claims not adopted: the three failure patterns are examples from the ficha, not a complete taxonomy or a measured frequency.

---

## Merged from `test-collaboration` (2026-12-03)

# Sources - test-collaboration

## Origin
Idea from an internal ficha of a third-party skill collection (MIT-licensed source; ficha ECC-skills-S05, entry "test-collaboration"), rewritten in the maintainer's own words. No third-party text, lists or examples were copied.

## Licence
Source collection MIT, no restriction on ideas. This skill's text is original.

## Baseline gaps (what an agent without the skill does)
Analytical baseline from the three admission requests; no scored with/without run has been executed yet.
1. "Which tests protect this rule?": the agent greps for the rule's name and lists whatever matches; no stable ids, no state, no statement of what is missing.
2. "Close this bug with a regression guard": the agent writes a simplified test that passes on the old code too, and marks the bug done.
3. "Client and server must test against the same contract": the agent copies the fields into both test suites, creating two specs that drift.
Gaps: no stable id and state model, no real-failure-shape rule, no single contract input, no "not applicable needs a reason", no drift warning.

## Claims not adopted
- A required file name or location for the register (the source named one; this skill is tool and layout neutral).
- Calendar-based re-scan cadence (replaced by event triggers, as the ficha says).

## Reading limits
Neighbor skills read in this pack for boundaries only. No external URL fetched.

---

## Merged from `module-regression` (2026-12-03)

# Sources - module-regression

## Origin
Idea from an internal ficha of a third-party skill collection (MIT-licensed source; ficha ECC-skills-S03, entry "module-regression"), rewritten in the maintainer's own words. No third-party text, lists or examples were copied.

## Licence
Source collection MIT, no restriction on ideas. This skill's text is original.

## Baseline gaps (what an agent without the skill does)
Analytical baseline from the three admission requests; no scored with/without run has been executed yet.
1. "I changed module A and B broke": the agent fixes B and adds a test for A; it does not record who depends on A, so the next change repeats the break.
2. "Which tests after this change in a monorepo?": the agent runs the whole suite or guesses by folder name; no dependency evidence, no skip rule, no base commit.
3. "Organise acceptance commands by dependency": the agent writes a prose list; no executable command per module, no scan to keep it true, verdict from its own reading of output.
Gaps: no consumer ledger with evidence, no propagation rule, no pinned base, no exit-code verdict, no untrusted-command caution.

## Claims not adopted
- Any specific tool, graph generator or hook from the source collection (kept tool-neutral).
- Fixed thresholds beyond "about three interdependent modules", which is a rule of thumb, not a measurement.

## Reading limits
Neighbor skills read in this pack for boundaries only. No external URL fetched.
