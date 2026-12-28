---
name: revision-pass
description: "Plan and execute a structured 3-scale revision (structure, scene, line) with defect list first and author approval second. Not for initial scene creation (use scene-drafting). Use when refining a drafted chapter or scene systematically."
---

# revision-pass

Use this skill to execute disciplined, multi-tiered manuscript revisions without introducing chaotic or destructive edits.

## The Rule of Order
Never edit prose line-by-line before the scene structure and beat causality are confirmed sound. Fixing sentences in a scene that needs to be deleted or restructured wastes effort.

### Scale 1: Structural Revision
- Check global scene goal, inciting incident, crisis point, and resolution.
- Verify character motivation and causal logic.
- Confirm consistency with Bible AU facts and Canon Baselines.

### Scale 2: Scene & Beat Revision
- Tighten dialogue exchanges: cut filler greetings and redundant affirmations.
- Elevate sensory details and somatic tension.
- Calibrate pacing: expand dramatic turning points and trim transitional travel.

### Scale 3: Line & Wordcraft Revision
- Polish sentence rhythm and cadence.
- Eliminate repetitive vocabulary, weak passive constructions, and unnecessary adverbs.
- Apply humanizer checks: remove artificial AI phrasing, bloated symmetry, or cliché parallelisms.

## Revision Workflow
1. Generate an explicit Defect List citing specific paragraphs.
2. Present the planned changes to the author.
3. Upon approval, apply the edits and re-verify with `nv audit` and `nv lore-check` (`Done when:` both validators exit 0 and cited defects are resolved).

## Gotchas
- Never polish prose lines (Scale 3) before Scale 1 structural causality and Scale 2 beats are approved.
- Never apply manuscript edits before presenting the Defect List and receiving explicit author approval.

## Quick Decision Checklist
- [ ] Defect List generated with paragraph citations across Scale 1 → 2 → 3 in strict order?
- [ ] Author approval obtained before editing manuscript files?
- [ ] Observable verification (`nv audit` and `nv lore-check`) re-run and clean after applying edits?
