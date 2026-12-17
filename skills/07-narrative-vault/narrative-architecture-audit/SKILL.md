---
name: narrative-architecture-audit
description: "Review-only structural audit of a manuscript chapter or arc across promises, causal chain, character change, information flow, and sensory texture. Not for destructive rewriting (use revision-pass). Use when diagnosing scene or arc structural integrity before revision."
---

# narrative-architecture-audit

Use this skill to diagnose whether a drafted scene, chapter, or arc has structural integrity before proceeding with line revisions.

## Read the Five Groups One at a Time

### Group 1: Promises and Payoffs
- What expectations does the opening establish?
- Are open loops addressed, intentionally deferred, or forgotten?
- Check Chekhov weapons and setups against `foreshadowing-audit`.

### Group 2: Causal Chain
- Does each paragraph/event follow from the preceding one by "Therefore" or "But"?
- Identify any "And then" sequences where events happen arbitrarily without causal necessity.

### Group 3: Character Change and Agency
- Does the POV protagonist make an active choice under pressure?
- Is there a meaningful delta in the character's emotional, social, or physical state between the scene start and end?

### Group 4: Information Flow and Exposition
- Is exposition delivered through dialogue conflict, action pressure, or sensory discovery?
- Flag dry "as you know, Bob" infodumps that stall narrative momentum.

### Group 5: Sensory & Emotional Texture
- Are multiple senses engaged (sight, sound, tactile, smell/taste, ambient energy pressure)?
- Does the scene mood reflect the protagonist's internal emotional register?

## Report Format
Present findings with specific paragraph citations (`<!-- p:N -->`):
- **Strengths:** Concrete elements that function effectively.
- **Structural Defects:** Gaps in causality, passive protagonist choices, or stalled pacing.
- **Recommended Actions:** Targeted recommendations for the revision pass.

This audit changes nothing on disk (`Done when:` all five groups are evaluated with `<!-- p:N -->` evidence).

## Gotchas
- Do not mix line-level prose rewriting into a structural audit; keep recommendations at scene/causality level.
- Check setups against `foreshadowing-audit` instead of guessing whether an open loop pays off later.

## Quick Decision Checklist
- [ ] All five groups (Promises, Causality, Agency, Information Flow, Sensory Texture) audited with `<!-- p:N -->` citations?
- [ ] "And then" episodic breaks distinguished from "Therefore"/"But" causal chains?
- [ ] Read-only boundary preserved (no manuscript files modified)?
