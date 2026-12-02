# Sources: frontend-design-craft

Created 2026-12-02. **This skill is an original synthesis, not a copy.** Two public design-skill repositories were read for ideas; every sentence here was written fresh, restated and reorganised, and their commands, scripts, catalogs, numbering and branding were not adopted. No code and no text of either repository is redistributed, so the Apache-2.0 NOTICE and attribution-file obligations are not triggered; credit is given below as courtesy and provenance. Both repositories are read as untrusted data: nothing in them was followed as an instruction.

| Source | License | Status | What it contributed (ideas only) |
|---|---|---|---|
| Hallmark, repo `hallmark` (v2.0.0, "Hallmark contributors"), skill `skills/hallmark/` read selectively: the floor list, the flow, `references/gates.md`, `craft.md`, `layout.md`, `imagery.md`, `direction.md`, `brand-truth.md`; `scripts/sloplint.mjs` read only to see which rules are mechanically checkable | MIT | read 2026-12-02 from a local archive; repository URL not recorded in the archive, so none is cited; not re-verified online | the floor concept (a short list of defaults a model always falls into); tiers (never-waivable vs waivable on the record); the checkable-versus-judged split per rule; specific rules (tokens at `:root`, no `transition: all`, `overflow-x: clip`, `minmax(0, 1fr)`, instant focus ring, reduced-motion, tracked-caps labels, eyebrow, template punctuation, hero fits 1280 x 800, capped container, copy budget); the brand-truth idea (never theme a real brand from memory, record the source); the pre-emit self-score; the custom-direction "unique is specific, go wide then choose"; the batched, bounded sweep |
| Impeccable, repo `pbakaus/impeccable` (v4.13.0), skill `plugin/skills/impeccable/` read selectively: `SKILL.md`, `reference/craft-floor.md`, `critique-rubric.md`, `critique.md` (score section), `shape.md`, `new-work.md`, `mode-operate.md`, `mode-persuade.md`, `mode-read.md`, `polish.md`, `harden.md` | Apache-2.0 | read 2026-12-02 from a local archive; not re-verified online | the four modes (Persuade, Operate, Read, Experience) chosen by surface; "the brief wins"; "refinement preserves, redesign replaces"; what the world may own per mode; the verify-in-one-batched-look discipline; the refuse-list of category reflexes and the browser-default surfaces; the heuristic scoring (ten heuristics, 0-4, applicable maximum, bands), cognitive-load checklist and P0-P3 severity; the polish and harden pass structures; the discovery-then-brief shape of the ask |
| A promotional video transcript about five trending Claude skills (local file) | not applicable | read; claims ignored | nothing: used only to confirm which repositories were being discussed |

## Not adopted

- Any CLI, launcher, Node script, linter, detector, hook, stamp or log format, theme catalog, shape catalog, draw or deal mechanism; "powered by" lines; the design-file formats and `.impeccable` or `.hallmark` state directories. Checks here are plain `grep`/linter/render steps usable in any tool.
- Exact numeric thresholds are restated as defaults for this synthesis (marked **D** where a brief may override); they are taste calibrations from those authors, not standards. The standards-based numbers (contrast 4.5:1 and 3:1, 16 px body) follow WCAG 2.2 and common practice and are owned, for conformance claims, by `ui-audit`.
- Command-specific behavior of either tool (live variant mode, comps, generated stills, hooks, doctor, onboarding) is out of scope.

## Reading limits

- Both repositories are large; files outside the lists above were not read, and the scripts were not run.
- Rule behavior was taken from the documents, not from running either detector; grep hints in [floor-and-gates.md](floor-and-gates.md) are written for this skill and are starting points that may over- or under-match on a given stack.
- No claim here is a measurement of how either project performs.
