---
name: ui-design
description: "Use when designing, restyling or reviewing a web interface: a page, dashboard or component, UI that looks generic, off or cramped, a palette, theme, fonts, design tokens or dark mode. Covers visual direction, type and spacing scales, colour contrast, theming, component states, responsive layout, microcopy, polish details and rendered checks. Not for animation (`motion`), page speed or SEO (`web-quality`)."
---

# UI design

One idea: choose a look for this subject and this job, write it down as tokens whose colour pairs pass contrast, and judge it on the rendered screen.

> **Kind:** procedure, model-invoked. **Role:** designer; the user owns brand and taste, the project's design system comes first.

## 1. Frame the job

Name the subject, the audience, and the one task the screen exists for. If the brief does not say, propose them and state that they are your reading. Then place the work:

| Kind of surface | Bias |
|---|---|
| Tool used daily (admin, dashboard, editor) | dense, quiet, scannable; the working view is the first screen, not a hero |
| Persuasion or editorial (launch, portfolio, story) | one expressive idea, more room, real imagery |

Read the project's tokens, components and icon set before inventing any. An existing system, or a direction the brief states, wins over every default below, including the ones listed as tells.

Done when: subject, audience, primary task, surface kind and the system to reuse (or "none") are written.

## 2. Plan the direction, then attack the plan

Before code, write: 4 to 6 named colours, the typeface roles (one family, or two clearly different), a layout sketch with alignment, and the one memorable element. Everything else stays quiet.

Then ask: would I have produced this for any similar brief? If so, revise and say what changed. Common generated-page tells, fine when asked for and weak as a free choice:

- cream background, high-contrast serif and terracotta accent; near-black with one acid accent; purple-to-blue gradient;
- identical rounded cards with the same soft shadow everywhere, cards inside cards, decorative blobs or glass;
- a small all-caps eyebrow over every heading, one highlighted word in the headline, `01 / 02 / 03` on content that is not a sequence;
- centred hero over stock imagery with vague copy; a big-number stat row as the default opener.

Structure (borders, numbers, labels, dividers) must say something true about the content.

Read [references/direction-and-themes.md](references/direction-and-themes.md) when the user wants a theme to pick, a palette or font pairing, a restyle of slides or documents, or a consistency audit of an existing UI.

Done when: the plan is written and each choice traces to the subject or the job.

## 3. Turn the plan into tokens and check the pairs

Components use semantic names (`--color-surface`, `--color-text`, `--color-danger`), never raw hex. A brand colour is rarely usable as-is: check every text and control pair by computation, in light and dark, with hover, disabled, focus and placeholder states.

WCAG 2.2 level AA (check current standard): text 4.5:1, large text (24px, or 18.66px bold) 3:1, control boundaries, focus indicators and meaningful graphics 3:1. Do not round 4.49 up.

Read [references/tokens-and-contrast.md](references/tokens-and-contrast.md) when building a scale, a fluid type ramp or a dark theme, or when you need the contrast script.

Done when: every foreground and background pair in use has a computed ratio that meets its threshold.

## 4. Build states, layout and words

- Each interactive component: default, hover, active, focus-visible, disabled, loading, error. Each data view: empty, loading, error, one item, very many, very long text.
- Use native elements (`button`, `a`, `label`, `dialog`) before a styled `div`.
- Pointer targets: 24 by 24 CSS px is the AA floor (WCAG 2.2, with exceptions); aim for 44 by 44 on touch (AAA). Expanded hit areas must not overlap.
- Layout holds at 320px width and 200% zoom; labels wrap, and tiles and toolbars do not jump when text or hover changes.
- Words: name things as the user does, not as the system is built. A button says what happens ("Save changes"), and the same verb returns in the confirmation. An error says what happened and how to fix it. An empty state offers the next action.

Done when: each listed state exists or is marked not applicable.

## 5. Polish

Read [references/polish.md](references/polish.md) when the UI feels off, flat, cramped or jumpy, or before calling a screen finished.

Done when: each change is reported as before, after and the file.

## 6. Verify on the rendered page

Open it and look; a screenshot of an error page, login wall or blank render is "not checked", not a pass.

- Widths around 375, 768 and 1440px; no horizontal overflow (`document.documentElement.scrollWidth <= innerWidth`).
- Keyboard only: order, visible focus, nothing hidden under a sticky header.
- Intended fonts loaded (not the fallback); images render undistorted.
- Both colour schemes and reduced motion, if supported.

Without a browser, say the result is unverified visually.

Done when: the checks ran with their results, or each unrun one is named.

## Gotchas

- A palette is not a theme. Four attractive swatches often include pairs near 1.2:1 (pale blue or neon cyan as text on white). Assign roles, then compute.
- `outline: none` without a replacement focus style removes keyboard users' position.
- CSS specificity between a section class and an element class silently cancels spacing; check computed values when padding "does nothing".
- A type scale built down from 16px by 1.25 reaches about 10px, too small to read; stop the small end higher.
- Adding a dependency for one visual flourish rarely pays.

## Quick Decision Checklist

- [ ] Subject, task and surface kind stated; existing system reused
- [ ] Plan checked against the generic default
- [ ] Semantic tokens; contrast computed for both themes and all states
- [ ] States, targets, 320px and 200% zoom covered
- [ ] Looked at the rendered result, or said it was not

Sources and licences: [references/sources.md](references/sources.md), read when auditing where a rule came from.
