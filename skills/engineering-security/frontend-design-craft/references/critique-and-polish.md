# Critique, polish, harden and refine passes

Read when the ask is "review this design", "final pass", "make it production-ready", or a single-axis change. All four passes are refinement: they preserve the incumbent world (see [modes-and-direction.md](modes-and-direction.md) section 6). A tool or linter result is defect evidence, not proof of quality; inspect the render and the real interaction path.

## 1. Critique (report only)

Edit nothing. Output is a report the owner acts on. Boundary: access conformance (WCAG) and hostile-data stress are `frontend-design-craft`; critique judges usability, hierarchy and specificity.

**Steps**

1. State mode, target, viewports and states looked at, and what you could not run.
2. Look at the render at shipped sizes (see [sweep-and-evidence.md](sweep-and-evidence.md)); read the real copy and the structure.
3. Run the floor as an evidence pass (greps and measures from [floor-and-gates.md](floor-and-gates.md)); list hits as findings, not edits.
4. Score the 10 heuristics, the cognitive-load checklist and the specificity verdict.
5. List every defect as its own finding with severity; do not bundle or cap them, so the next run can check each one.

**Heuristic scores, 0-4 each** (4 means genuinely excellent; most real interfaces land at 20-32 of 40). One question per heuristic:

| # | Heuristic | Ask |
|---|---|---|
| 1 | Visibility of system status | does every action and wait show feedback and current location? |
| 2 | Match with the real world | does it speak the user's language, in a natural order? |
| 3 | User control and freedom | undo, cancel, back, clear, escape from long flows? |
| 4 | Consistency and standards | same thing, same look and behavior; platform conventions kept? |
| 5 | Error prevention | does the design stop the error before a message is needed (constraints, defaults, confirmation of destructive acts)? |
| 6 | Recognition over recall | is what is needed visible, not remembered from a previous screen? |
| 7 | Flexibility and efficiency | shortcuts, defaults, bulk actions for experts |
| 8 | Aesthetic and minimalist design | does every element earn its place; is hierarchy obvious? |
| 9 | Error recovery | do messages name the problem and the way out? |
| 10 | Help and documentation | findable, short, in context |

Scale: 0 absent or hostile; 1 rare, most paths fail; 2 partial, main gaps; 3 good, minor gaps; 4 excellent. Heuristics 7 and 10 may be `n/a` on Persuade and Experience surfaces, and any other heuristic that genuinely does not apply may be `n/a` with the reason; never print "/40" over a partial set: the maximum is 4 times the number scored. Bands on the percentage: 90%+ excellent, 70%+ good, 50%+ acceptable, 30%+ poor, below that critical.

**Cognitive load**, eight yes/no checks: single focus; chunking (about four items per group); grouping by proximity or surface; obvious hierarchy; one decision at a time; minimal choices (at most about four visible options at a decision point, one primary action and one or two secondary); no memory bridge between screens; progressive disclosure. 0-1 fails is low load, 2-3 moderate, 4 or more critical. Common violations: wall of options, hidden navigation, jargon barrier, equal visual weight everywhere, inconsistent patterns, context switching to gather one decision's facts.

**Specificity verdict**, short and honest: (a) squint test: can you tell the most important element with blurred eyes? (b) cover the name: could this belong to any other product? (c) which spent default (floor reflex list) is present, and what would replace it; (d) what is the one signature, and is it on the first screen? Never invent a weakness to fill a field; a clean result names what was cut to earn it.

**Severity** (tag every finding): **P0** blocks task completion; **P1** causes significant difficulty or confusion, fix before release; **P2** a noticeable flaw, fix soon; **P3** polish. If unsure between two levels: would a user contact support? Then at least P1.

**Report shape**

```
Target, mode, viewports, states, not run
Score: heuristics table (score, key issue, next point), total with its own maximum, band
Cognitive load: n of 8 failed, which
Specificity verdict
What works (2-3 strengths to keep)
Findings: F1.. | severity | heuristic or floor item | where | what is wrong | fix direction
Questions for the owner (decisions only they can make)
```

Optional persona red flags (power user, first-timer, someone in a hurry, someone on a small phone or keyboard only): a sentence each, tied to a finding. A re-run states the earlier score and the delta with the same maximum.

## 2. Polish (final pass before shipping)

Refinement, never a hidden redesign: if the concept is wrong, say so and stop. Work the **whole path**, not one corner; do not perfect one screen while another stays below the bar.

1. **Establish the system.** Read the design file, tokens, shared components and neighbouring flows. Classify each drift before fixing: missing token (the system needs a value), one-off (a shared component should replace it), conceptual mismatch (flow or hierarchy differs from comparable areas), local defect. Fix at the narrowest correct level; ask when a binding principle cannot be inferred.
2. **Gather evidence.** Use the feature at the shipped sizes and with the states and lengths users meet; confirm the path is functionally complete; ask the quality bar and what is deliberately unfinished.
3. **Triage in this order:** (1) broken or blocked tasks, data loss, misleading state, inaccessible paths; (2) missing loading, empty, error, success, disabled and permission states; (3) flow, hierarchy, responsive and system drift; (4) visual and motion inconsistencies; (5) code and asset cleanup.
4. **Fix by area:**
   - Flow and hierarchy: match neighbours' terminology, disclosure, save behavior; make the primary task and current state obvious without flattening all weights; connect arrival, transition, empty and recovery paths.
   - Layout and type: align to the grid and spacing scale, optically as well as numerically; tight within groups, generous between; same-role type identical everywhere; test measure, wrapping, text expansion (German runs about 30% longer), zoom and font loading.
   - Colour, imagery, icons: semantic tokens with stable meanings across themes; contrast in every state; one icon family, stroke and size; no image layout shift, correct aspect ratios, useful alt.
   - Interaction and state: every control's states; visible focus, logical tab order, labels, touch targets; interruptible, coherent motion; no animation added just to show polish.
   - Content and code: consistent terminology and capitalisation; ask before changing claims; remove debug output, dead code, unused styles, polish-made duplication; promote values to tokens only when genuinely reusable.
5. **Verify** with mouse, keyboard and touch where they apply at mobile, intermediate and wide layouts, all states, zoom, contrast, focus, console errors, layout shift; agree with the design file and the user's scope.
6. **Finish with the source diff:** remove churn, orphaned code and temporary artifacts. Ship only when the path is complete and consistently finished.

## 3. Harden (the fix side)

Designs that work only with perfect data are not production-ready. **Finding** the failures (hostile values through mocked responses, 320 px, 200% zoom, right-to-left) is `frontend-design-craft` worst-case data mode, read-only; **fixing** them is this list. Work from the finding list if one exists.

- **Overflow and wrapping:** `min-width: 0` on flex and grid children that shrink; `overflow-wrap: break-word` for long unbreakable strings (e-mails, URLs, German compounds); one-line ellipsis only on secondary text with the full value available on focus or activation; line clamp for multi-line previews; never truncate numbers, amounts or dates; middle-truncate identifiers that differ at the end.
- **Size stability:** `aspect-ratio` or explicit size on images and embeds; reserved space for async content; skeletons that match final layout; no layout jump on load or error.
- **i18n and direction:** logical properties (`margin-inline`, `padding-block`, `inset-inline`) instead of left and right; test expansion of 30-40% and short scripts; `lang` set; dates, numbers and currency through `Intl`; icons that imply direction mirror; avoid text baked into images.
- **Data shapes:** distinct handling of `null`, `0` and empty string; plural forms through the platform, not `+ "s"`; zero, one and thousands of items (pagination or virtualisation past a threshold); `tabular-nums` for figures that align.
- **Error and wait states:** loading, slow (a message after a few seconds), offline, partial, failed (name the problem and the recovery, offer retry), permission-denied, rate-limited, empty (say what to do next); success that is visible only when real.
- **Input and forms:** validation on blur and on submit with messages next to the field and focus moved to the first error; disable double submit; preserve typed data on failure; handle paste, autofill, IME composition, and very long input; destructive actions confirmed or undoable.
- **Robustness:** no content that exists only after JavaScript succeeds for essential reading; images with `alt` and a failure state; fonts with a fallback and `font-display`; graceful behavior if a third-party script fails.

## 4. Refine passes (one axis at a time)

Each preserves identity, copy and structure outside its axis. State the axis and what stays untouched before editing.

| Pass | Do | Guard |
|---|---|---|
| **Bolder** | for safe or bland results: more scale contrast, a committed colour strategy, one stronger signature, tighter density | one dominant move, not more decoration; hard floor still holds |
| **Quieter** | for aggressive or tiring results: lower saturation, fewer competing accents, calmer motion, fewer effects | do not flatten hierarchy; keep one point of emphasis |
| **Distill** | strip to essence: remove sections, copy, effects, controls that carry no fact or action | removal list agreed before cutting product copy |
| **Typeset** | fix hierarchy, face pairing, scale, measure, leading, weight steps, numerals | at most two families (plus one outlier role), three weights |
| **Layout** | fix spacing rhythm, grouping, alignment, hierarchy at each breakpoint; more space above a heading than below it | tokens for every value; no new containers |
| **Colourise** | add strategic colour to a monochrome UI by role (state, selection, data series, one accent) | contrast measured; colour never the only cue |
| **Animate** | one authored moment, exponential ease-out, from a visible default; reduced-motion fallback | floor items 2-4 |
| **Clarify** | UX copy: controls name their action, errors name problem and recovery, labels consistent | ask before changing facts or claims |
