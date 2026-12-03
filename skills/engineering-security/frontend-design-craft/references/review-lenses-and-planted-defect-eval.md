# Review lenses and the planted-defect eval

Read when a screenshot review needs deterministic "other ways of looking" (squint, gray, notan, mirror, weight, plus layout wireframes), when you claim a visual-consistency finding ("this card is 4 px off the column") and want evidence beyond eyeballing, or when you must show that a reviewer, a lens or a checklist can actually see defects. Read-only like the rest of this skill: a lens produces evidence for a finding, it never edits the page. A lens does not prove accessibility; hand contrast and colour-only claims to the A11y mode and [wcag-2-2-criteria-map.md](wcag-2-2-criteria-map.md). Where the lenses meet the ten design-system dimensions: [design-system-pass.md](design-system-pass.md) (hierarchy, spacing rhythm, radius consistency). Build-side use of the same ideas (the squint test, critique and polish): `frontend-design-craft`, its `critique-and-polish.md`.

## 1. The lenses

Each lens is a pure transform of one screenshot (or of the page's measured layout), so the same input gives the same view. Label every view by its name only when you hand it to another reviewer; a hint in the label leaks the answer.

| Lens | Transform | What survives | Ask of it |
|---|---|---|---|
| **gray** | luminance only (Rec. 709 weights) | value, not hue | does the hierarchy survive without colour? is any cue carried by hue alone (then check 1.4.1)? |
| **squint** | gray, then three passes of a box blur at about 0.7% of the image width as radius (clamped 2-12 px) | value mass, grouping, silhouette; text identity is gone | can you name the primary, secondary and main groups, in order? are two things equally loud? |
| **notan** | gray, light smoothing (radius 1), then a two-threshold, three-class Otsu split into black, mid-grey (128) and white; class means must differ by at least 6 levels so a flat ground never splits on noise (fallback cutpoints 85 and 170) | figure and ground in exactly three flat values | is the focal element a distinct class? do surfaces separate by value or only by hue? is there an accidental fourth level of emphasis? |
| **mirror** | horizontal flip | balance and asymmetric weight as pure shape, familiarity broken | does the flipped page still feel resolved, or does one side collapse? |
| **weight** | heat map of visual mass per pixel: 0.50 value contrast against the dominant ground, 0.35 saturation, 0.15 local edge energy, plus a 0.25 product term (capped at 1), blurred at about 1.4% of width (clamped 3-22 px, two passes), normalised to the 99th percentile (floor 0.30), 18% grey ghost of the page; a crosshair marks the centre of mass and a badge reports its offset from the geometric centre as percentages | where the eye is pulled | is the centre of mass where the content's importance sits? is the heaviest region the intended one? |
| **boxes** | wireframe on white: bordered or filled containers as light greys (darker with nesting), rules, controls (filled controls dark), media as mid-grey blocks, text lines as black bars | structure without styling | card-in-card? one containment layer per group? is the primary control the only dark filled one? |
| **guides** | alignment hairlines clustered from measured edges, with labelled offsets (a hairlines-only variant exists as an ablation) | shared axes and the elements that miss them | which block misses the axis, by how many px? |
| **gaps** | sibling gaps drawn as bars coloured by size: up to 10 px blue, 11-20 green, 21-36 amber, 37-64 violet, over 64 pink, an off-scale gap red; skips tables, code, paragraph and span parents, inline, absolute and fixed children, and anything under 2 px | spacing rhythm | one rhythm, or random values? does a group gap equal a section gap? |

A contact sheet puts several labelled views in one picture for a single batched look (default set: boxes, guides, gaps). A reviewer without the tool can approximate: squint is close to a CSS `blur()` whose standard deviation equals about 0.7% of the viewport width on a greyscale screenshot (own derivation, not a measured equivalence), mirror is `scaleX(-1)`, notan is a three-level posterise, weight is a squint plus a judgement of the centre of mass. Say "approximated by hand" in the report when you do.

Report shape for a lens-backed finding: lens name, viewport and state, what the view showed, the measured value if any (offset in px, gap in px, centre-of-mass offset in %), and the severity from user impact. A lens result is never a verdict alone: confirm in the real page before calling it a defect.

## 2. The planted-defect eval (does the method see anything?)

Purpose: before trusting a lens, a model reviewer or a checklist, plant known defects in clean pages and measure whether it finds them, including how often it invents defects on clean controls. Compare each arm to the raw screenshot with no lens.

**Suite design.** Seven clean base pages (a landing page, pricing, settings, a KPI dashboard, a monitoring page, a library docs page and a quickstart page; light and dark; Persuade, Operate and Read surfaces). Cases per defect type and magnitude: six, one per base page; plus six clean controls. Defect types and how each is planted (injected CSS on a copy, selector recorded):

| Defect | Planted as | Magnitudes |
|---|---|---|
| alignment shift | `margin-left` or `translateY` on one element off its shared axis | 2, 4, 8 px |
| off-scale gap | one sibling gap replaced with a value off the page's scale | about 21-45 px against an 8-16 px rhythm |
| equalised gaps | intra-group gaps set equal to inter-group gaps, so grouping collapses | 16-24 px |
| demoted primary action | contrast washed out to pale grey on pale grey (or dark on dark) | low contrast |
| near-duplicate radius | one card or row in a sibling set given a clearly different radius | 2-3 px against 12 px, or 24 px against 8 px |
| clean control | no change | 6 cases |

48 cases total (3 shift magnitudes x 6, four other types x 6, 6 controls). Record exact ground truth per case: base, selector, injected CSS, defect type, magnitude, location keywords, a one-line summary.

**Protocol.** Fixed instruction text and zero temperature for every arm; one JSON answer schema (has-defect flag, up to three findings each with category, element, location, evidence); the instruction says not to invent defects on a clean page; views labelled by name only; arm order randomised per case with a seeded shuffle; a resumable per-call cache; a hard spend cap enforced before and during the run.

**Scoring.**

| Measure | Definition |
|---|---|
| Detection % | a finding with the planted category exists |
| Localisation % | that finding's element, location or evidence text contains one of the case's location keywords |
| False-positive rate | has-defect flagged on a clean control |
| Effect of a lens | paired difference against the raw arm, with a 95% bootstrap confidence interval (2,000 percentile resamples); call it a gain only when the interval's lower bound is above zero, harm when its upper bound is below zero, otherwise "inside the noise" |

Report per defect type and size, not only overall: shifts of 2 px are expected to be near the floor of what any view shows. Do not claim a lens "works" from a handful of cases; with six cases per cell the interval is wide, so state it.

## 3. Gate numbers for a comp-led reproduction (frontend-design-craft)

When a build must reproduce an approved comp, the measuring tool compares the build screenshot with the comp (structure, colour, detail and bands scores, per-region verdicts, side-by-side and heat-map artifacts). The tool's own usage line shows a `--threshold 0.75` example and, if a threshold is passed and the overall score falls below it, exits non-zero with "do not build past the hero"; the build-state gates in the source are 0.72 for the hero, 0.65 for responsive widths and 0.4 for a plate. Treat these as taste defaults for the owner to restate; the method (reproduce the hero at the comp's exact dimensions before building below it) is owned by `frontend-design-craft` (`foundations-and-variants.md`). Detector rule thresholds for the generic-pattern flags of the design-system pass are in that skill's `ui-antipattern-catalogue.md`.
