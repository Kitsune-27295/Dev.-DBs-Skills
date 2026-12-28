# Launch plan, readiness and store notes

## Channels and phases
Cover owned (list, blog, in-product, docs), rented (social, communities, feeds) and borrowed (partners, podcasts, launch sites). Lead with owned: you control its reach. Borrowed needs relationship work weeks ahead.

| Phase | Typical content |
|---|---|
| Before (2 to 6 weeks) | waitlist or beta, partner commitments, assets and screenshots, tracking tested |
| Launch day | coordinated posts, someone answering, funnel and errors watched |
| After (about 30 days) | customer proof, onboarding fixes, follow-up mail, comparisons |

## Campaign order
Research brief, position, landing page, email sequence, social, short video (timed blocks, written for ear and screen), ad variants testing different angles, calendar. Each layer reuses the one above. Gate the hero: in five seconds a stranger can say who it is for, what it does and why now.

## Readiness and viability verdicts
Compute, never judge by prose: unit margin = price minus variable cost; profit = margin times volume minus fixed cost; break-even volume = fixed cost / margin, compared with real capacity. A margin of zero or less has no break-even. A missing price, cost, volume or capacity gives `Incomplete` plus the missing inputs; no invented projections. Not financial advice.

## App store notes (checked 2026-12-28; check current docs)
1. Collect commits since the last released tag: `git log <tag>..HEAD --oneline`.
2. Drop build, CI, test, refactor and dependency noise without mentioning it. Keep a dependency change only if users can see its effect.
3. Merge by feature and write the user's outcome, not the code change.
4. Count characters with code, per language.

| Field | Limit |
|---|---|
| App Store "What's New" | 4,000 characters |
| App Store promotional text | 170 characters |
| App Store keywords | 100 bytes, not characters |
| Google Play release notes | 500 Unicode characters per language |

Google Play says release notes are not for promotion or for asking the user to act. A change that did not ship in this build does not appear.
