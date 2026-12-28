# Fallbacks, licences and sources

Read in step 2 of `SKILL.md` when no native type or host skill exists, and before copying any text from a vendor's skills.

## Contents
- 1. Open-source fallback per kind
- 2. What must not be copied
- 3. Findings from the 2026-12-10 research
- 4. Unverified

## 1. Open-source fallback per kind

Library names come from general knowledge, not from fetched pages: confirm the current licence and version, and that the target host can install it, before you rely on one. Write your own code; do not paste a vendor's script.

| Kind | Fallback | Inspect with |
|---|---|---|
| Doc (docx) | A document library such as python-docx or docx-js | Convert to PDF with a headless office suite, render pages to images |
| Doc (pdf) | HTML printed to PDF by a headless browser, or a PDF library | Render pages to images |
| Slides (pptx) | A deck library such as python-pptx or PptxGenJS | Convert to PDF, render each slide to an image |
| Sheet (xlsx) | A spreadsheet library such as openpyxl or XlsxWriter; formulas as strings | Open with a headless office suite, recalculate, read values back |
| Design | Plain HTML and CSS with design tokens (colors, type scale, spacing) and an accessibility pass (contrast, focus, 320 px, 200 percent zoom) | Screenshot at several widths |
| Dashboard | One self-contained HTML file with a charting library fed by a read-only query script; each chart cites its query | Screenshot; compare each number with the query output |
| Motion | SVG and CSS or a JavaScript animation library, captured frame by frame with a headless browser and encoded to MP4 with ffmpeg (check the ffmpeg build's licence) | Scrub the frames; check timing, text on screen long enough to read |

Fallbacks are snapshots: a static dashboard does not refresh, a generated deck is not an editable shared doc.

### Vendored in this pack, and candidates not vendored

Vendored unmodified (each folder has an `UPSTREAM.md` with source, commit, licence and omissions): from `anthropics/skills` (Apache-2.0) `docx`, `pptx`, `xlsx`, `pdf`, `frontend-design`, `theme-factory`, `canvas-design` (without its `canvas-fonts/` folder); from `greensock/gsap-skills` (MIT) `gsap-core`, `gsap-timeline`, `gsap-performance`.

Not vendored, with the reason (a survey by `gh` on 2026-12-10; licence lines read from each repo, folder contents only skimmed):
- `anthropics/skills`: `web-artifacts-builder` (a binary archive of unverified contents), `slack-gif-creator` (depends on GPL FFmpeg), `brand-guidelines` (Anthropic trademarks), `claude-api` and `academy-guide` (Anthropic-name content), `doc-coauthoring` (no licence file; its ideas are restated in `technical-writing`, `references/doc-coauthoring-workflow.md`).
- Remotion (video as React): its library is under a custom Remotion licence, free for individuals, for-profit organizations with up to 3 employees, non-profits and evaluation, and a paid company licence beyond that; it is not open source, so do not vendor its code. Motion Canvas (MIT) is the permissive alternative; no official agent skill for it was found.
- Community repos with permissive licences that could be adapted after a provenance check: `alirezarezvani/claude-skills` (MIT; design-system and slide folders), `bergside/awesome-design-skills` (MIT; design-system presets), `TerminalSkills/skills` (Apache-2.0; chart skills, provenance unclear). No SQL-backed dashboard skill with a clear permissive licence was found.
- Avoid: repositories with no licence file, non-commercial (CC BY-NC) or AGPL-licensed ones, and mirrors that copy Anthropic's skills (take the upstream instead).

## 2. What must not be copied

- Any text that extracts or reconstructs the Claude app's hidden instructions for Doc, Slides, Design, Motion or Dashboard (not published; also against the terms of use).
- Any Anthropic skill folder whose LICENSE you have not read. The research read the LICENSE of the docx, pptx and frontend-design folders of the public skills repository as Apache-2.0; if you adapt such text keep the licence and notices, mark what you changed and do not use the Claude or Anthropic names in a skill name (reserved words). The licences of the other folders were not confirmed; treat them as all rights reserved until you read them.
- Third-party fonts or scripts bundled inside any skill folder, without their own licence check.
- Trademarks and branding.

This is a working summary, not legal advice.

## 3. Findings from the 2026-12-10 research

- The only slash command documented among the five is for Motion (https://claude.com/resources/articles/dashboards-and-motion); Motion is also reachable from the output menu of the message box or an Artifacts tab template (https://support.claude.com/en/articles/17454997-get-started-with-claude-motion). Doc, Slides, Design and Dashboard are asked for in conversation and are artifact templates, not skills. The full slash menu itself was not described on any official page that could be reached.
- Motion: short animated explainers built as editable code, MP4 export, Team and Enterprise. Dashboard: a plain-language question becomes a dashboard with an inspectable query per chart. Both announced in beta around 2026-10-08, per secondary coverage (testingcatalog.com, unite.ai), not an Anthropic page.
- The public skills repository https://github.com/anthropics/skills says many skills are open source (Apache 2.0) and that the skills are for demonstration and education; the Claude documentation says pre-built document skills exist for the API and are not available in Claude Code, where custom skills live in `.claude/skills/`.
- In this environment the artifacts connector listed these types for the account: Data (dashboards), Design, Design System, Docs, Motion, Sheets, Slides and Whiteboard.

## 4. Unverified

The licences of the pdf and xlsx folders of the public skills repository; the marketplace terms for plugins; the Dashboard help page (read only through secondary coverage); the licences and current versions of every fallback library named above.
