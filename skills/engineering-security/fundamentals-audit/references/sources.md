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

Both are SKILL.md "Optional lenses". Nothing already covered was found, so no "ja coberto" entries.

## Reading limits

- The video transcript could not be re-fetched in this pass, so video-only content (timestamps, numbers, anecdotes) was removed or demoted. The handout was read through a summarizing fetch, not raw HTML.
- No scripts exist in this skill.

## Claims not adopted as fact

- Statistics and anecdotes from the video or handout (low-code row-level-security figures, a market for leaked keys, the mid-project productivity dip, the author's years of experience): unverified, not reproduced.
- Video chapter timestamps and the video's separate ordering of race and idempotency: not re-verified; SKILL.md follows the handout grouping.
- `AUDIT.md` is an English rename of the handout's Portuguese report file name; intentional.
- The pointers to `security-audit`, `database-audit`, and the "database alone" check in step 3, are this pack's additions, not source claims.
