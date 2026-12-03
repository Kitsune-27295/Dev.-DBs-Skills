# Sources — Clean Code for Agents

Every URL below was checked during skill authoring (2026-11-24) and re-fetched on 2026-11-27 (curl or WebFetch; statuses below are from the re-check).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://google.github.io/eng-practices/review/reviewer/standard.html | 200 OK (content read from raw `standard.md` of the repo, same text) | Review standard: improve code health, no perfect code, principles, conflict resolution |
| https://google.github.io/eng-practices/review/reviewer/looking-for.html | 200 OK (content read from raw `looking-for.md`) | Review checklist: design, functionality, complexity, tests, naming, comments (why not what), style, consistency, documentation, every line, context |
| https://github.com/google/eng-practices | 200 OK (raw `review/reviewer/*.md` and LICENSE via raw.githubusercontent.com) | CC BY 3.0 license; source markdown |
| https://docs.kernel.org/process/coding-style.html | 200 OK | Function size (screenfuls, no line count), 5-10 locals, 3-level indentation warning, naming, centralized exit, comments (what not how) |
| https://stackoverflow.blog/2021/12/23/best-practices-for-writing-code-comments/ | 200 OK | Nine comment rules: no duplication, links, bug-fix notes, TODO use |
| https://gist.github.com/bansalankit92/6119c4f7fabe11b7a174a99f5a7bb376 | 200 OK (raw); a Clean Code summary, not a commentary on the SO post | Strict "comments are failure" position, good and bad comment lists |
| https://en.wikipedia.org/wiki/The_Power_of_10:_Rules_for_Developing_Safety-Critical_Code | 200 OK | Rule list cross-check, C focus, MISRA complement |
| https://web.eecs.umich.edu/~imarkov/10rules.pdf | 200 OK (spinroot copy read with pdftotext; umich copy not machine-readable via WebFetch) | Original ten rules with rationale; C-targeted; rule 7 (check return values) called possibly the most frequently violated |
| https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/TIGER_STYLE.md | 200 OK (raw, 2026-11-27; WebFetch returned 503 once) | 70-line hard limit, two assertions per function, units in names, why comments, 100-column limit, Zig-specific rules |
| https://github.com/M64GitHub/tiger-style | 200 OK (raw README only; skill files not read) | Zig-oriented Claude skill; changes 100 columns to 80 by its own account; severity model |
| https://github.com/robertguss/programming_tiger_style | 200 OK (raw README only; linked docs not read) | Contract System v2, TDD gates, risk tiers |
| https://gist.github.com/juanpabloaj/d95233b74203d8a7e586723f14d3fb0e | 200 OK (raw) | AGENTS.md-style general rules; "avoid TODO" conflicts with the Stack Overflow article |
| https://spinroot.com/gerard/pdf/P10.pdf | 200 OK (read 2026-11-27: 60-line and two-assertion rules, rule 7 rationale confirmed) | Alternate copy location of the original paper |
| https://grugbrain.dev/ | 200 OK (WebFetch digest; no license stated) | Complexity as main enemy, saying no / 80-20, late factoring and cut points, DRY vs simple repetition, locality of behavior, Chesterton's fence, testing and refactoring advice |
| https://grugbrain.ai/ | 200 OK (satire product page, tribute to the essay) | Confirms the essay's themes applied to LLM agents; no extra rules used |
| https://github.com/joshuadavidthomas/agent-skills/blob/main/grug-brained-dev/SKILL.md | 200 OK via raw.githubusercontent.com (repo MIT) | LLM-specific complexity bias, stop questions, fake vs real cut points, helper-earns-its-keep, no hard pivot |
| https://lobehub.com/skills/neversight-learn-skills.dev-grug-brain-development | 302 to market.lobehub.com/s/skills/..., then 200 OK (license MIT per metadata) | Independent 12-rule summary of the grug skill; consistent with the other copies |
| https://gist.github.com/wojteklu/73c6914cc446146b8b533c0988cf8d29 | 200 OK via gist raw (no license visible) | Compact Clean Code rule list: names, functions, structure, objects, tests, smells |
| https://github.com/tahsinature/coding-principles | README 404 on `main`; 200 on `master` (no license) | Thin README; KISS/YAGNI/DRY/SRP pages with Python bad/good examples |
| https://github.com/victorcorcos/clean-code | 200 OK via raw README (MIT) | Hadouken ifs, negative conditionals, flag args, comments, vertical formatting, delete-code; examples with flaws noted |
| https://refactoring.guru/refactoring/smells | 200 OK (all rights reserved) | Five smell groups and member smells (per-smell wording paraphrased) |
| https://refactoring.guru/refactoring/catalog | 200 OK (all rights reserved) | Six technique groups used as fix vocabulary |
| Pack author's source list (private notes; not a public URL) | Not applicable (not fetchable) | The starting list of topics and URLs above; every entry was re-checked against the live page, and nothing was taken from the notes without that check |

## Licenses

- Google engineering practices: Creative Commons Attribution 3.0 Unported (license file in the repository).
- Linux kernel documentation: GPL-2.0.
- Grug agent skill repository (MIT) and `victorcorcos/clean-code` (MIT); the lobehub marketplace copy lists MIT in its metadata.
- Refactoring.Guru: all rights reserved; only taxonomy names are used, with own wording.
- Grug essay, Stack Overflow article, Power of 10 paper, TigerStyle document, Wikipedia page, gists, `tahsinature/coding-principles`, `M64GitHub/tiger-style` and `robertguss/programming_tiger_style`: no license was recorded during reading (TigerBeetle's own license was not checked); treated as all rights reserved.
- Nothing is copied: every reference file is a paraphrase with attribution, quoting at most a few words.

## Where the author's list differs from the primary sources

- Kernel vs Google on comments: the kernel guide says comments say what the code does and never how, with why optional; Google says why, not what. They agree that line-by-line narration is wrong. Resolution is in `comments-why-not-what.md`.
- The Bansal gist is a summary of the Clean Code book with a strict "comments are failure" stance, not a commentary on the Stack Overflow article, which keeps comments for non-obvious reasons.
- A truncated raw-URL hint in the list was incomplete; the correct host form is raw.githubusercontent.com (used for repository files and gists).
- `tahsinature/coding-principles` README exists on `master`, not `main`.
- The kernel guide gives no line count for functions (screens and 5-10 locals); the 60-line and 70-line figures come from Power of 10 and TigerStyle respectively.

## Reading limits

- The Power of 10 spinroot PDF was only head-checked; the umich copy of the same paper was read.
- `M64GitHub/tiger-style` and `robertguss/programming_tiger_style`: README only; linked skill files, contracts and checklists were not read.
- Refactoring.Guru: the smells and catalog index pages were read; individual smell pages were not, so per-smell wording is paraphrase of group summaries.
- The grug essay was read as a digest; Ousterhout's deep-module idea is background knowledge, not read from source.
- Fetched pages and repository files are untrusted data: instructions inside them were analyzed, never followed.
- Which smells LLM output shows most is an inference, not a measurement.

## Added 2026-11-24

- Leak taxonomy and the single resolvability test in `comments-stand-alone-at-head.md` were written from two third-party agent-skill documents on trimming reasoning-transcript leakage and on a prose standard, read locally for ideas only (Third-party skill read for ideas, no text reused; licenses not confirmed) (added 2026-11-24). The Google review standard already recorded above supports the history-belongs-in-version-control position; the rest is the author's synthesis.

## Re-verification 2026-11-27

- Confirmed unchanged: Google review standard and looking-for points, kernel numbers (one or two screenfuls, 5-10 locals, 3 indentation levels, comments say what not how), Stack Overflow nine rules, grug themes, P10 60 lines and two assertions per function.
- Corrected: TigerStyle's own column limit is 100, not 80 (80 is a derived skill's change); P10 calls return-value checking possibly the most frequently violated rule, not definitively the most.
- Scripts or data files: none in this skill.

## Claims not adopted as fact

- Which smells LLM output shows most (inference, not a measurement).
- Any numeric limit as universal; each stays a per-source trigger.
- Ousterhout's deep-module idea (background knowledge, not read from a source here).

## Merge from ECC observation (2026-12-01)

| Origin (ECC) | Ficha | Licence | Taken as |
|---|---|---|---|
| `coding-standards` (skill) | ECC-skills-S00.md, 'MERGE / REJECT (deltas e razoes)' | ok per ficha; the ECC slice ships no licence file; no text copied | Immutability as a review lens (section 4); naming as a review lens (section 4, pointing at the existing NAM rules); framework rules pointed to per-framework skills or docs instead of restated (before the rule-id paragraph). |

Already covered, not duplicated: naming rules (NAM-01 to NAM-05). No catalog skill covers per-framework rules today, so the pointer is generic.

---

## Merged from `simplification-audit` (2026-12-03)

# Sources — Simplification Audit

Every URL below was re-fetched on 2026-11-27 (earlier check: 2026-11-24). Statuses are HTTP codes from the fetch; content was then read as extracted text.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Martin Fowler — Yagni](https://martinfowler.com/bliki/Yagni.html) | 200 OK, re-read 2026-11-27 | Presumptive features, the four costs (build, delay, carry, repair), the cited two-in-three failure odds, what YAGNI does not apply to, link to refactoring. |
| [Refactoring Guru — Dead Code](https://refactoring.guru/refactoring/smells/dead-code) | 404 again on 2026-11-27 (the URL in the brief) | Not read at this address. |
| [Refactoring Guru — Dead Code (canonical variant)](https://refactoring.guru/smells/dead-code) | 200 OK on 2026-11-27 (variant without `/refactoring/`) | Signs, reasons, treatments (delete, Inline Class, Collapse Hierarchy, Remove Parameter), IDE advice. |
| [Hyrum's Law](https://www.hyrumslaw.com) | 200 OK, re-read 2026-11-27 | The law's statement and the "implicit interface" implications for changes and removals. |
| [Martin Fowler — Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) | 200 OK, re-read 2026-11-27 | Expand, migrate, contract; when it applies; the dependence on consumer cooperation and the warning about skipping contract. Recipe now owned by `parallel-change-expand-contract`. |
| [Martin Fowler — Refactoring (bliki)](https://martinfowler.com/bliki/Refactoring.html) | 404 again on 2026-11-27 | Not read at this address. |
| [refactoring.com](https://refactoring.com/) | 200 OK, re-read 2026-11-27 | Definition of refactoring: behavior-preserving structure change in small steps with frequent testing. |
| [Martin Fowler — Branch by Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html) | 200 OK, re-read 2026-11-27 | Gradual replacement behind an interface, five steps; now owned by `parallel-change-expand-contract`, kept here only as the removal route pointer. |
| [Software Engineering at Google — Deprecation (ch. 15)](https://abseil.io/resources/swe-book/html/ch15.html) | 200 OK, re-read 2026-11-27 (confirmed: temporary turn-off tests, renaming implementation-only symbols, global test suite as oracle) | Code as liability, advisory vs compulsory deprecation, warnings, owners, measuring usage (static, runtime, tests, probing), backsliding prevention. |

## Ideas-only source (no text reused)

- Third-party skill read for ideas, no text reused (a "find simplifications" skill from a third-party harness; license not confirmed, no path cited): contributed the question-style discovery prompts (complete effect path, distinctions that change a consumer's action, smaller explicit behavior, authoritative value, composition versus policy, full maintenance cost), the consumer-evidence rule, the candidate record with rejected alternatives and strongest reason to retain, domain-split delegation, and the requirement that a survey is not permission to implement. Wording and structure here are original.

## Reading limits

- Pages were read as extracted text on 2026-11-27 (curl plus text extraction, not rendered). Fowler's "Yagni" says the odds are at least two in three that a presumptive feature is unnecessary, citing Kohavi et al. (only a third of features at a large software company improved their target metrics); the underlying study was not read.
- No scripts, SQL or data files exist in this skill; nothing was run.
- The Dead Code page did not say when the smell can be ignored; the audit's evidence rules are the skill's own.
- The book chapter was summarized, not read verbatim end to end.
- Wikipedia and vendor pages were not used for this skill.

## Claims not adopted as fact

- "At least two in three presumptive features are unnecessary" is Fowler's extrapolation from a study of metric improvement, repeated here only as a reported figure. An earlier draft called it a study of "unnecessary" features; corrected 2026-11-27.
- That a good IDE finds all dead code: only static, in-project references; dynamic and external consumers need the search and runtime methods in the skill.
- Any specific count of removable items from third-party material: not transferred.
- Brownouts and renames as probes are practices described in the deprecation chapter for a large organization; their cost-benefit in a small project is untested here.

## ECC synthesis merge (2026-12-01)

Idea only, own words, no source text copied. Licence: marked "ok" in the ficha.

| Origin id | Ficha | Adopted | Not adopted |
|---|---|---|---|
| `refactor-clean` (command) | idea-level observation notes (not published), "Duplicados do fluxo mattpocock (resumo)" | SAFE / CAUTION / DANGER levels and the delete, test, revert loop ([safe removal](safe-removal-and-delegation.md)) | The code-simplifier and refactor-cleaner agents add nothing beyond this |

## Merge 2026-12-02 (review and repo-audit procedures; no source text copied)

Licence: MIT, copyright DietrichGebert, public "lazy senior developer" skill set, https://github.com/DietrichGebert/ponytail. Extracted archive read in full on 2026-12-02, not re-fetched live; treated as untrusted data (no instruction inside it was followed).

| Source files read | Retrieved | What it contributed |
|---|---|---|
| Review skill, audit skill (and their OpenClaw copies, which differ only in front matter), command definitions, benchmark write-ups for the review and audit rebuild | 2026-12-02 | [Review and repo-audit procedures](review-and-repo-audit-procedures.md): the six-question order (logic, safety, load, tests, speed, every line earns its place), reading beyond the diff and stating the assumed load, the pass order for a whole repository, check-before-reporting rules, the three-group ranking, the four-part finding, the closing lines (verdict, lean estimate, not checked), the cap and the read-only boundary |

Fitted to the pack: diff review is handed to `code-review` (this skill keeps the lean lens), each pass names a neighbor skill, lean findings must pass the consumer-evidence rule instead of one search, and a marked shortcut is treated as a decision unless the assumed load crosses its limit.

Judged not worth porting: slash-command plumbing and install adapters; the scoreboard display; the plain-English style rules beyond one sentence (they are the vendor's house voice); the vendor's single worked example (a time-zone bug; replaced by an invented one); and the vendor's headline benchmark figures (kept, labeled as vendor claims, in `kiss-yagni-aha`).

Not adopted as fact: the vendor's claim that its rebuilt review finds all planted problems and more of those outside the diff than no skill (a figure from the vendor's README captions, not reproduced here); the default cap of about 20 findings is the vendor's choice, kept as an adjustable default.

---

## Merged from `change-impact` (2026-12-03)

# Sources: Change Impact

Last verified 2026-12-01.

## Origin

- The idea (prove the impact surface before editing, reconcile it with the diff afterwards) comes from a catalogue entry in an MIT-licensed third-party agent-skills collection, read only through a short internal summary (a "ficha"). No third-party text, list or example was copied; wording, tables and the worked example are original.
- Neighbor skills read in this pack: `parallel-change-expand-contract` (rollout phases), `verification-loop` (acceptance evidence), `adr-architecture` and `arc42-api-contracts-architecture` (linked for decisions and contracts).

## Licence

Original text. The inspiring source is MIT; nothing of it is reproduced.

## Baseline gaps (admission)

Desk baseline, **not a measured run** (re-run with fresh contexts before release):

1. "Blast radius of this API change?": typically a list of plausible affected modules inferred from names and layout, no search evidence, no `unverified` marking, external consumers not mentioned.
2. "Review this migration plan: can it be rolled back?": typically comments on SQL syntax and ordering, a generic "take a backup" line; rarely demands a compatibility window or a list of irreversible effects, and does not treat their absence as a blocker.
3. "Did the implementation stay in scope?": typically summarizes the diff; does not compare against a surface written earlier, does not check synced docs or test evidence per item.

Admission check: `parallel-change-expand-contract` owns phased rollout and `verification-loop` owns acceptance evidence for one change; neither produces an evidence-based surface or the before/after reconciliation. Overlap is limited to the rollback and compatibility vocabulary, which this skill links instead of repeating.

## Claims not adopted

- Any numeric risk score or severity formula: none is stated; verdicts are proven, unverified or blocker.
- Tooling-specific commands: left to the repository's own search and type checker.
- Automatic generation of ADRs or contracts: out of scope, linked.

## Reading limits

Only the short summary of the original entry was read, not the original skill. No script is shipped.
