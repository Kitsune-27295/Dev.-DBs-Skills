---
name: product-launch-and-store-notes
description: "Plan product launches, verify computed business-plan viability, and write user-facing App Store (<= 4,000 chars) and Google Play (<= 500 chars) release notes from git history: map actions across Owned/Rented/Borrowed channels in three phases (pre-launch, launch day, post-launch), compute profitability/break-even verdicts strictly from numbers rather than prose wishes, and distill internal git commits into benefit-led store bullets while stripping chore/refactor/ci/SDK noise. Not for technical PR descriptions (`git-branch-and-pull-requests`) or API documentation (`technical-writing`). Use when planning a launch, checking launch readiness or unit-economics completeness, or generating mobile app store What's New release notes."
---

# Product Launch, Viability Check & Store Release Notes

One idea: **gate every launch on balanced Owned/Rented/Borrowed channels and computed unit numbers, and translate git history into user benefits rather than internal code changes.**

## 1. Plan Multi-Channel Launches (ORB + 3 Phases)

A launch fails when it optimizes only launch day or one social channel:
- **Cover all three ORB channels:**
  - **Owned** (email list, blog, in-app banners, docs) — activate first because you control reach.
  - **Rented** (social platforms, developer communities, algorithmic feeds) — format natively per platform.
  - **Borrowed** (partner newsletters, podcasts, integrations, Product Hunt) — start relationship outreach 2-6 weeks before launch day.
- **Sequence three phases:**
  1. **Pre-launch (2-6 weeks):** waitlist/beta feedback, borrowed-channel commitments, final product/screenshot assets, launch checklist score.
  2. **Launch day:** synchronized announcements across Owned/Rented/Borrowed, live founder/team response window, real-time funnel/error checks.
  3. **Post-launch (30 days):** comparison guides, customer wins, onboarding fixes, follow-up lifecycle emails.

## 2. Compute Viability & Readiness Verdicts Strictly From Numbers

When assembling a founder/launch summary:
- **Never write a manual optimistic verdict** (`Profitable` / `Ready`) — compute unit margin (`price - variable_cost`), operating profit after fixed costs, break-even volume vs capacity, and launch checklist readiness (`Owned channels ready` + `Assets ready` + `Measurement working`).
- If cost, capacity, pricing, or conversion inputs are missing, mark status **`Incomplete`** and list the missing inputs explicitly — never invent financial projections.

## 3. Generate App Store & Google Play Release Notes From Git History

1. Collect commits since last release tag (`git log <last-tag>..HEAD --oneline`).
2. **Drop internal noise:** strip `chore`, `refactor`, `ci`, `build`, `test`, dependency bumps, internal SDK swaps, and internal metric tweaks silently (do not mention skipped internal work).
3. **Deduplicate by user feature** and translate engineering phrasing into user outcomes (`"Refactored cart cache"` -> `"Faster checkout when switching payment methods"`).
4. **Enforce strict platform character caps:**
   - **App Store:** `<= 4,000` characters, scannable `New` / `Improved` / `Fixed` bullets.
   - **Google Play:** `<= 500` characters — compress to the top 3-5 highest-impact user-visible changes.
   - Count exact characters programmatically (`len(text)`) before outputting!

## Quick Decision Checklist

- [ ] Launch plan spans Owned, Rented, and Borrowed channels across pre/day/post phases?
- [ ] Viability/readiness verdicts derived strictly from stated numbers (`Incomplete` when missing)?
- [ ] Store release notes drop internal commits, speak user benefits, and verify exact `<= 4,000` / `<= 500` character limits?

## Deep references

- [references/sources.md](references/sources.md): origin attribution (`launch-strategy`, `founder-plan`, `common-store-changelog`). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
