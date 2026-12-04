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

## Merge 2026-12-02 -> 2026-12-04 (moved to `clean-code-for-agents`)

The Ponytail (`ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`; MIT, DietrichGebert, https://github.com/DietrichGebert/ponytail) synthesis — Reuse-First Ladder, `shortcut:` debt ledger, pushback levels, and never-cut list — now lives in `clean-code-for-agents`. The earlier `benchmark-method-and-command-map` and `native-over-dependency-catalogue` notes were pruned as redundant with `dependency-supply-chain` and `SKILL.md` §2.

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
