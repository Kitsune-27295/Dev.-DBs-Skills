---
name: web-quality
description: "Use when a site or page is slow, scores badly in Lighthouse, fails Core Web Vitals, has console errors, weak security headers or CSP, cookie or login trouble, leaks memory, or needs SEO, indexing or structured data work, also in Chrome DevTools. Covers field and lab measurement, DevTools MCP and CLI, performance fixes, delivered-page hardening, search technicals. Not for visual design (`ui-design`), animation code (`motion`) or a full application security audit."
---

# Web quality

One idea: measure the real page, fix what the evidence points to, and measure again under the same conditions.

> **Kind:** procedure, model-invoked. **Role:** auditor and fixer; a score is a diagnostic, not proof of fast, safe or ranked.

## 1. Set scope and gates

Name the URL or route, its state (logged out, logged in, local, production) and the question. Then:

- A connected browser tool sees every tab's data and session of that browser. Use an isolated context or a throwaway profile; never copy cookie or token values into reports.
- Ask before: installing a CLI globally, changing production config, headers, DNS, `robots.txt`, `noindex` or redirects, adding analytics, or running anything that submits, buys or deletes. Audit only sites the user controls or is authorised to test.
- A reload loses unsaved state: audit a snapshot, or ask.

Done when: target, state, question and pending approvals are written.

## 2. Measure before editing

| Evidence | Says | Does not say |
|---|---|---|
| Field (CrUX, own RUM) | what users got, p75 | why, or the effect of today's deploy |
| Lab (trace, Lighthouse) | why, reproducibly | what users get |
| Source reading | hypotheses | that there is a problem |

Core Web Vitals good at p75 (web.dev, read 2026-12-28; check current docs): LCP at most 2.5s, INP at most 200ms, CLS at most 0.1, mobile and desktop separately. Missing field data is "unavailable", never "passing". INP needs interaction: a load-only run does not measure it, and TBT is only a proxy.

Lab comparisons record URL, tool version, device, throttling, cache and login state, run at least 3 times and report median and range.

Read [references/devtools.md](references/devtools.md) when driving Chrome through DevTools MCP or its CLI, or when that connection fails.

Done when: a baseline with conditions is saved, or the report says nothing could run.

## 3. Work the matching area

| Symptom or ask | Read |
|---|---|
| slow load, poor LCP, INP or CLS, heavy bundle, RUM | [references/performance.md](references/performance.md): read when the problem is speed or responsiveness |
| headers, CSP, mixed content, third-party scripts, console errors, deprecated APIs | [references/delivered-page.md](references/delivered-page.md): read when hardening or cleaning what the browser receives |
| ranking, indexing, titles, sitemap, structured data, AI crawlers | [references/seo.md](references/seo.md): read when the ask is search visibility |
| 401 or 403, lost sessions, consent banner, growing memory | [references/cookies-and-memory.md](references/cookies-and-memory.md): read when debugging sessions, cookies or leaks |

Change only what a measurement or a confirmed finding implicates. For accessibility, Lighthouse finds only part of the faults: check keyboard, focus and names by hand.

Done when: each change traces to a finding.

## 4. Re-measure and report

Repeat the same run. Report a table (signal, conditions, before, after, source), then: measured failures, causes with trace evidence, unverified hypotheses, fixes, and what stays pending. Field numbers and search indexing lag the deploy by weeks: mark them pending.

Done when: every claim has its evidence or the label "hypothesis".

## Gotchas

- DevTools MCP's `lighthouse_audit` excludes performance; use a performance trace for that.
- Testing localhost or a dev build measures unminified code and no CDN. Use a production build.
- Extensions and a warm cache skew local runs.
- A hero image with `loading="lazy"`, or set as a CSS background, is a classic LCP cause.
- `Disallow` in `robots.txt` does not remove a page from Google, and hides its `noindex`.

## Quick Decision Checklist

- [ ] Target, state and approvals clear; no secrets in output
- [ ] Field and lab kept apart; baseline has conditions
- [ ] Fixes tied to findings
- [ ] Same run repeated; medians reported
- [ ] Pending field and indexing effects stated

Sources and licences: [references/sources.md](references/sources.md), read when auditing where a rule came from.
