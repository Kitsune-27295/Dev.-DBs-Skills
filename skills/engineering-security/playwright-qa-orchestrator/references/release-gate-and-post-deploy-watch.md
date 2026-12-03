# Release Gate and Post-Deploy Watch

Sources: own design from the ECC synthesis fichas (`browser-qa`, `canary-watch`); no external page read for this file · Last verified 2026-12-01

Two small add-ons to phase 6. Every number below is a starting point to tune per app, not a vendor figure.

## 1. Release gate: SHIP or NO-SHIP

Use only when someone asked for a release decision on a PR or build. Run it in Plan or Test mode against a local or staging target (ENV).

| Check | How | Blocks release when |
|---|---|---|
| Critical journeys | the P1 rows of the plan, run once (SCOPE) | any P1 fails, unclassified or class B |
| Visual regression at three widths | snapshots at a narrow, a middle and a wide viewport (for example 375, 768, 1280), reviewed, never blindly overwritten (INTEG) | an unexplained diff on a P1 page |
| Automated accessibility scan | an axe-style rule run on the P1 pages; scope and WCAG judgment stay with `frontend-design-craft` | a new serious or critical violation |
| Console and network | no uncaught console errors, no failed first-party requests on the P1 path | any |

Verdict rules: **SHIP** only when every row passed from commands run this turn (VBC); otherwise **NO-SHIP** with the failing row, its class (FCLASS) and the evidence path. Skipped or unverified rows are listed and make the verdict at most "SHIP with named risk", decided by the human. A flaky pass is not a pass: report it.

## 2. Post-deploy watch (read-only)

A watch after a release looks, it never mutates: ENV forbids mutating flows on production, so use GET requests and passive page loads only, with no login that creates data.

| Signal | Example alert threshold to tune |
|---|---|
| HTTP | any 5xx on a key route, or a status that differs from the pre-deploy baseline |
| Streaming (SSE or websocket) | connection fails to open, or no first event within a set time |
| Assets | any 404 on a script, style or font the page references |
| Console | a new uncaught error type not present before the deploy |
| Performance | key timing worse than the baseline by a set margin, for example 20 percent |

Capture the baseline before the deploy, poll for a fixed window, then write a short status report: window, signals checked, baseline vs now, verdict (healthy, degraded, rollback candidate). Rollback itself is a human decision under `ops-safety`.
