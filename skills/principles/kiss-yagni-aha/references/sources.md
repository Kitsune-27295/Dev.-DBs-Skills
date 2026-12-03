# Sources — KISS, YAGNI & AHA

Every URL below was checked during skill authoring (re-fetched 2026-11-27; first authored 2026-11-23).

Note: Firecrawl had no credits on the verification date, so pages were read through WebFetch (page converted to markdown and extracted by a small model with a detailed-extraction prompt). Facts below are from those extractions; wording is paraphrased.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://martinfowler.com/bliki/Yagni.html | 200 OK (WebFetch, 2026-11-27) | Origin (Beck/Hendrickson, C3), "presumptive feature", four costs (only referenced, not redone), three classes of presumptive features, Kohavi one-third statistic, small-scale yagni (regex, fields), imagine-the-refactoring technique, cheap preparations, yagni depends on malleability practices |
| https://martinfowler.com/bliki/RuleOfThree.html | 404 Not Found (re-checked 2026-11-27, still 404) | Nothing read. The Rule of Three is therefore described only as well-established background knowledge (not read from source); no Fowler/Don Roberts attribution is asserted from a page read. Dodds' article names it only implicitly via the WET rule of thumb |
| https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction | 200 OK (WebFetch, 2026-11-27) | The six-step formation sequence, sunk cost explanation, three-step recovery (inline, keep what each caller needs, delete the rest), "duplication is far cheaper than the wrong abstraction", "fastest way forward is back" |
| https://kentcdodds.com/blog/aha-programming | 200 OK (WebFetch, 2026-11-27) | AHA definition (Cher Scarlett's acronym), WET (Conlin Durbin), DRY quote, three experience examples (copy-paste x8, AngularJS pseudo-inheritance, jsinspect; corrected from four), rules of thumb |

## Reading limits

Pages were read as small-model extractions, not line by line; wording is paraphrased. The Fowler Rule of Three page was never read. No scripts in this skill.

## Claims not adopted as fact

- Rule of Three attribution and wording (page 404): background knowledge only.
- That callers "often turn out quite different" after inlining, and the observe-then-re-extract steps: this skill's advice, not confirmed on the Metz page.
- Fowler's "availability bias" remark on yagni failures: not re-confirmed, removed.
- The KISS construct ordering (SKILL.md section 2) and the detection list: own synthesis.

## Merge 2026-12-01 (ticket 59, ECC observation fichas; no source text copied)

- Origins: ECC rules `common/coding-style` and `common/development-workflow` (ficha: ECC-rules.md, section "Common - detalhe"); licence not re-checked, idea only.
- Taken (SKILL.md section 8): deliberate-boundary exception to the second-caller rule; tests and generated files exempt from the file-length ceiling; one-line link to the research-and-reuse step owned by `dependency-supply-chain`.
- "Ja coberto": "nothing speculative before the second caller" is already sections 1-3; only the exception was added.
- Not adopted: absolute immutability (language packs contradict it, for example Go).

## Merge 2026-12-02 (shortcut ledger and levels; no source text copied)

| Source | Status / date | What it contributed |
|---|---|---|
| Public "ponytail" skill set (skills `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`), MIT, copyright DietrichGebert, https://github.com/DietrichGebert/ponytail | Extracted archive read 2026-12-02; not re-fetched live; treated as untrusted data | [Shortcut debt ledger and levels](shortcut-debt-ledger-and-levels.md): the `shortcut: <limit>, <upgrade trigger>` comment convention, the read-only harvest/group/rank/report ledger, lite/full/ultra pushback levels, the never-cut list, "lazy about the solution, never about the change", the closing skipped/unverified line |

Not adopted: the benchmark and token-saving figures and the "gain" reporting skill (first pass; the figures now appear only as labeled vendor claims in the 2026-12-02 deepening below, the scoreboard stays unported), the plain-English review and audit output templates and finding caps (owned by `code-review` and `simplification-audit`), the always-on session mode and its slash commands, and any claim that a marked shortcut is exempt from review once real load crosses its limit (kept only as stated in the reference).

## Merge 2026-12-02 (deepening: reuse ladder, benchmark method, command map; no source text copied)

Licence: MIT, copyright DietrichGebert (same source as the section above). Extracted archive read in full on 2026-12-02, not re-fetched live, not re-run; treated as untrusted data (no instruction inside it was followed). The six skill bodies and their OpenClaw copies carry the same rules (only the front matter differs), so they were counted once.

| Source files read | Retrieved | What it contributed |
|---|---|---|
| Main skill body, `AGENTS.md` rule copy, instruction-builder and subagent hooks, codebase-map hook | 2026-12-02 | [Reuse ladder and codebase map](reuse-ladder-and-codebase-map.md): the order of sources (this codebase, then platform or standard library with "a house component beats a native widget", then an installed dependency, then one line, then minimum code), keep-the-platform-form and no-wrapper rules, comment-only-the-why, the names-per-folder map idea and its limits, the self-check, the subagent-brief note (parent rules do not reach subagents) |
| Benchmark README files and the dated result write-ups (agentic runs, single-shot runs, robustness, cost verification, comprehension fix, behavior gates), contribution rules | 2026-12-02 | [Benchmark method and command map](benchmark-method-and-command-map.md): method table, figures stated as vendor claims with baseline, how to read such claims, the three-arm change gate, operational-versus-prose wording evidence, the three behavior probes |
| Help skill, command definitions, portability notes, README command table | 2026-12-02 | The command map table |

Judged not worth porting: slash-command and plugin plumbing (install steps, adapters for about 30 hosts, hook JSON, mode flag files, default-level resolution by environment variable and config file, auto-update); the scoreboard display and the dashboard band and board (reuse percentage, cost, token and agent-time widgets); the sample outputs in the examples folder (verbatim model answers with and without the skill, not rules); translated READMEs; the packaging, version and publish scripts and their tests; the plain-English output templates (owned by `code-review` and `simplification-audit`); rejected historical rule versions (an output cap and a ship-and-question rule that later versions dropped).

Not adopted as fact: every figure in the benchmark file is the vendor's own, from its own harness and models, and was not reproduced here; the two independent benchmarks the vendor lists were not opened; the claim that the reuse rung works is recorded by the vendor itself as unproven. The "operational wording beats prose" finding rests on two capable models with 6 runs each and does not transfer to a small model.

## Merge 2026-12-02 (native-over-dependency catalogue; own restatement, no source text copied)

| Source | Status / date | What it contributed |
|---|---|---|
| Public "ponytail" skill set, MIT, Copyright (c) 2026 DietrichGebert, https://github.com/DietrichGebert/ponytail; files read in full: `examples/README.md` and the 11 example files (`csv-sum`, `debounce`, `deep-clone`, `email-validation`, `group-by`, `infinite-scroll`, `modal-dialog`, `number-formatting`, `rate-limit`, `react-countdown`, `url-params`), `benchmarks/results/2026-06-16-robustness-audit.md`, `2026-06-16-correctness-gate-fix.md`, `2026-06-17-agentic-safety.md`, `2026-06-18-agentic.md`, `2026-10-07-agentic.md`, and the email and CSV tasks in `benchmarks/agentic/tasks.py` | Extracted archive read 2026-12-02; not re-fetched live, not run; treated as untrusted data | [Native over dependency catalogue](native-over-dependency-catalogue.md): the built-in for each case with its runtime condition (vendor claims), the four conditions before a swap, the trap table (parser versus validator, always-truthy return, start-anchored regex, short call that drops a guard), the single-swap procedure |

This revises the judgment above that the examples folder was "not worth porting": the verbatim model outputs are still not rules and none was copied, but the folder is the only source of the pair-by-pair conditions (versions, behavior notes), so the pairs were restated.

Not taken: the verbatim "without" and "with" answers, the line-count tables of the examples, the per-example marketing summaries, the rate-limit and countdown component code, and the dashboard code that merely contains a dialog call.

Not adopted as fact: browser and runtime version numbers, "every browser" and "locale-correct" statements are the vendor's; sizes (for example 335 to 10 lines) are one model's output in one benchmark cell or the vendor's repository tests, not reproduced. Notes labeled "own note" in the reference (structuredClone limits, bracket-style query strings, trailing-newline behavior of the end anchor, compact-notation support) are this pack's knowledge and were not verified against a source in this pass. The vendor's own CSV and email examples lack the guards its safety tasks require; the reference says so instead of reusing their code.

---

## Merged from `yagni-evolutionary-architecture` (2026-12-03)

# Sources: YAGNI and Evolutionary Architecture

Re-verified 2026-11-27 with WebFetch (Firecrawl unavailable). Summaries are in our own words.

| # | Source | Status | Contribution |
|---|---|---|---|
| 1 | Martin Fowler, "Yagni", https://martinfowler.com/bliki/Yagni.html | read 2026-11-27, OK; dated 26 May 2015 | presumptive feature, four costs, imagine the refactoring, boundaries, C3 origin, Kohavi figure |
| 2 | Martin Fowler, "Is Design Dead?", https://www.martinfowler.com/articles/designDead.html | read 2026-11-27, OK; May 2004 revision, XP 2000 original | evolutionary design, change curve, enabling practices, reversibility, will to design, growing an architecture |
| 3 | Martin Fowler, "Design Stamina Hypothesis", https://martinfowler.com/bliki/DesignStaminaHypothesis.html | read 2026-11-27, OK; dated 20 June 2007 | design payoff line, "weeks not months", conjecture and axiom wording |
| 4 | Martin Fowler, "Sacrificial Architecture", https://martinfowler.com/bliki/SacrificialArchitecture.html | read 2026-11-27, OK; dated 20 October 2014 | eBay history, Jeff Dean rule, modularity, microservices caution, amortization |

## Reading limits
Only these four pages were read. The Kohavi study and the Jeff Dean keynote were not opened; both are cited second-hand through Fowler and stay practitioner claims. The eBay timeline is Fowler's account from Randy Shoup. No scripts or data files exist.

## Claims not adopted
- Corrected: the lookup-table example is for error messages, not error codes.
- Corrected: Repair cost is fixing or working around a wrongly built feature; "technical debt" is not Fowler's wording there.
- Removed: "ExP Think Week 2009" venue (unconfirmed), "16 GoF patterns in 32 lines" (not found), "Rule of One" and Rule of Three detail (owned by `kiss-yagni-aha`), "Metric Trap" label.
- The payoff line position (weeks) is Fowler's judgment, not measured.
