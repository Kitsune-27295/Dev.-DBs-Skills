# Sources — Fundamentals audit and run order

Every URL below was re-checked on 2026-11-27 (WebFetch; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Author's handout, https://manodeyvin.com.br/p/fundamentos-de-engenharia-de-software | 200, article text read through a summarizing fetch (2026-11-27) | The four pre-run safety rules, the run order, the combined read-only audit prompt (five steps) and the report shape (top five risks first, one table per step, "not verified" rule, which fix to run first) |
| Companion video, https://www.youtube.com/watch?v=G8SeOH0qerk, plus the handout clipping and the full transcript supplied by the curator (2026-12-02) | Full transcript read locally; the earlier web fetch had returned only the title | Re-read against this skill: no behavioral change needed. Checked as already covered: Redis or cache locks rejected in favor of constraint, atomic update or row lock; retries multiplying external calls; in-process state not surviving retries; public vs secret key prefixes; `auth.uid()` ownership filter failing with an error when unauthenticated; characterization tests and no bug fixing during a refactor; tests on the same engine as production, never the production database; no skipped or loosened tests. Author's statistics (Matt Palmer's 170 of 1,645 apps, the Lost in the Middle claim) stay claims, not facts of this skill. Transcript order: integration tests, client trust, races, idempotency, separation; same as the run order |
| Martin Kleppmann, https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html | 200, read (2026-11-27) | Why leases plus process pauses make lock-only protection unsafe, and why fencing tokens or database constraints are needed; backs the "database alone" check |
| Vitest guide, https://vitest.dev/guide/ | 200, read (2026-11-27) | Background for the test-tool check: `vitest run` runs once, plain `vitest` watches |
| Playwright, https://playwright.dev/ | 200, read (2026-11-27) | Background only: cross-browser end-to-end tool |

## Merge 2026-12-01 (ticket 54, ECC observation fichas; no source text copied)

| Origin id | Licence | Ficha pointer | What was taken |
|---|---|---|---|
| brownfield-retrospective (ECC skill) | not re-checked; idea only, no text reused | ECC-skills-S00.md, section "MERGE / REJECT (deltas e razoes)" | Reconstruct past decisions; four-axis gap log; forward execution then final re-audit |
| production-audit (ECC skill) | not re-checked; idea only, no text reused | ECC-skills-S04.md, section "MERGE (deltas)" | Production-breakage lens on local evidence only; green CI is not production safety; not a certification |

Both are the method reference "Optional lenses". Nothing already covered was found, so no "ja coberto" entries.

## Reading limits

- The video transcript could not be re-fetched in this pass, so video-only content (timestamps, numbers, anecdotes) was removed or demoted. The handout was read through a summarizing fetch, not raw HTML.
- No scripts exist in this skill.

## Claims not adopted as fact

- Statistics and anecdotes from the video or handout (low-code row-level-security figures, a market for leaked keys, the mid-project productivity dip, the author's years of experience): unverified, not reproduced.
- Video chapter timestamps and the video's separate ordering of race and idempotency: not re-verified; the method reference follows the handout grouping.
- `AUDIT.md` is an English rename of the handout's Portuguese report file name; intentional.
- The pointers to `interrogate`, `database-audit`, and the "database alone" check in step 3, are this pack's additions, not source claims.

## Project foundations checklist and doctor (2026-12-02)

Upstream: repository pbakaus/impeccable, licence Apache-2.0, Copyright 2025 Paul Bakaus. Retrieved 2026-12-02 from an extracted archive (read as untrusted data; no instruction in it was followed; not re-fetched live). Restated in this pack's own words; no source text copied; no code ported. Modifications: re-organized into done, proof and not-proven per item, and the doctor generalized from its tool-specific file names.

| Upstream file | Read | Taken into [project-foundations-checklist.md](project-foundations-checklist.md) |
|---|---|---|
| `crates/foundations-scan/src/lib.rs`, `src/listing.rs` | in full | block A: the 14 file-provable items (exact done rules, file names, thresholds, applicability gates, scan caps, not-proven rules) |
| `crates/cli/src/foundations.rs`, `foundations/registry.rs`, `foundations/local.rs` | in full (registry through its judging functions) | roadmap order, the count and next-item report shape, the network-only `real-packages` and `current-dependencies` rules, the git-tracked secrets scan |
| `skill/reference/foundations.md` | in full | method (one at a time, re-check, no stubs, ask before accounts or keys), site-address rule, the nine items outside the 14 |
| `skill/reference/doctor.md`, `CLAUDE.md` (staleness section) | in full | block B: three drift kinds, severity-as-action, deprecated fields, tier split, weekly throttle, stamp semantics |

Contradictions found (source wins): the ledger called all three of auto, mention and route "drift kinds"; in the source they are **severities**, and the three drift kinds are tool version, schema and truth. The earlier overlapping table in `frontend-design-craft` ordered items "secrets, contrast and tokens, error and 404, supply chain, delivery"; the source orders them launch, paying, scale (list in block A). That table also said `current-dependencies` fails at "more than one major behind"; the code fails at two or more lines behind.

Not taken: the account, sign-in, consent and upload machinery for sending results to a service, the WebAssembly and listing-host wrappers, the deployed-site probes' code (their pass rules are kept in the checklist), the doctor's engine internals and finding-id list, and the native-platform and build-path specifics. The scan's regular expressions are summarized as lists, not copied, and were not re-run: the done rules are a methodology, not measured behaviour of this pack.

## OWASP Top 10:2025 delta checklist (2026-12-18)

Public standard: OWASP Top 10:2025, <https://owasp.org/Top10/2025/> (index fetched 2026-12-18 through `ci_scrape`; the ten category names were taken from it; the per-category pages were not read, so the look-for and check lines are this pack's own reading of the category names). The site footer states CC BY 3.0; no text was copied. A second input, a registry skill named `owasp` with no LICENSE, was read for topic selection only (ideas only: no text, code or structure used). Taken into [owasp-top10-checklist.md](owasp-top10-checklist.md).

## click-path-audit.md (2026-12-22)

Ideas from the ECC v2.2.3 `click-path-audit` skill (MIT, mirror `upstream/ecc`), restated in the pack's own words; no text or code copied. Read in full: the upstream `SKILL.md` (245 lines). Not adopted: its page-by-page agent split naming the author's own application, and its React and Zustand examples (the method is framework-neutral). The six patterns were not re-run against a real codebase in this pass.
