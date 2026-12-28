# Evidence for web pages and web performance

## The page under test

Confirm first that the screenshot or snapshot shows the intended page and state. An error page, a sign-in or consent wall, or a blank render has no findings and is not a pass; report it as not checked.

## What to look at

- **Console and network:** read errors and failed requests, including those from page load and earlier navigations, which some tools drop unless asked to keep them. A page can look right while a request failed.
- **Widths:** 375, 768 and 1440 px. At each, `document.documentElement.scrollWidth <= window.innerWidth`, and nothing clipped, overlapped or hidden behind a sticky header.
- **Images:** `img.complete && img.naturalWidth > 0`, not merely an `img` element in the page. Scroll lazy-loaded ones into view first. Check that the intended web font loaded, not a fallback.
- **Keyboard:** Tab and Shift+Tab through the flow and read which element has focus. The focus mark is visible; a dialog takes focus and keeps it until closed.
- **Names:** read the accessibility tree, not only the markup. Icon-only buttons and inputs have an accessible name.
- **States:** error and empty states, not only the filled one.

## Automated scores are partial

A score of 100 in an accessibility audit is not conformance; automated rules find a subset of barriers, so the keyboard and name checks above stay. Scripted contrast checks can be wrong over transparency, gradients and images. An audit that reloads the page destroys signed-in or typed state: use a snapshot mode there, and never reload over unsaved input. Some audit tools exclude performance; check what the run covered.

## Field and lab are different samples

| Evidence | What it is |
|---|---|
| Field (public real-user data, your own monitoring) | many real visits over a window; public Chrome data is normally about 28 days |
| Lab (trace, synthetic audit, an observer in one tab) | one session under conditions you chose |

- A lab rerun shows that the lab case improved. It does not show that users did: field data needs new visits. Report field as pending.
- Do not compare one lab value with a field 75th percentile.
- No field data means unavailable, never passing. Label site-wide data as such when page data is missing. Keep phone and desktop apart.
- Poor in the field but good in the lab: the lab missed real conditions. Good in the field but poor in the lab: a fragile case, not a proven user problem.
- State URL, page state, form factor, CPU and network throttling, cache state and tool version. Run count and spread follow [trusting-a-number.md](trusting-a-number.md).

Core Web Vitals "good" at the 75th percentile: LCP 2.5 s, INP 200 ms, CLS 0.1 or less. Check the current documentation before relying on them. For a slow LCP, split it into server response, resource load delay, load duration and render delay before fixing; shrinking one part may only move the time into another.
