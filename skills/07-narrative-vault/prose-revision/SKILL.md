---
name: prose-revision
description: "Revise existing chapter or scene prose at line level without moving a fact: gate it, build a do-not-touch list, diagnose rhythm, AI-sounding patterns, telling, empty senses, order slips, voice drift and redundancy, then hand the author a candidate diff of small before and after edits. Not for drafting new text (use scene-drafting), structural critique (use story-critique) or schema and link checks (use chapter-workflow). Use when asked to polish, tighten, line-edit, de-AI, smooth or improve the prose of an existing chapter or scene."
---

# Prose Revision

One idea: **change the fewest words that fix a diagnosed problem, prove that no fact moved, and give the author a diff, not a new chapter.**

## 1. Procedure

1. **Scope.** Name the file and its `status`. Offer the result as a candidate diff in `55_Sandbox/Simulations/<Chapter>-revision.md`. Edit the chapter in place only when the author asked for that and it is a draft.
2. **Gate before.** `nv chapter-gate <note> --strict`. Record the word count, broken links and property issues. List gate failures that are not prose; fix them only if asked.
3. **Read the whole chapter once and change nothing.** Build the **do-not-touch list**: names, numbers, dates, stated powers and costs, anything near an open question in `40_Timeline/`, and each speaker's fixed idioms. Load the point-of-view character's voice profile.
4. **Diagnose, then edit.** Mark problems from the seven diagnoses below. Skip a line that already works. Priority: facts, then voice, then rhythm, then patterns.
5. **Edit surgically.** One problem, one smallest fix. Keep the author's diction and images unless the image is a flagged cliche. Never merge, reorder or delete scenes: that is a structure question for `story-critique`.
6. **Log each change** as `before | after | reason`. Expect 10 to 30 edits per 2,000 words. More means the draft needs `scene-drafting` or a critique, not a polish.
7. **Gate after and compare.** `nv chapter-gate <note> --reindex --strict`, `nv canon-check --strict <note>`, then `nv voice-check <chapter> <character>` for each speaker you touched. Check the do-not-touch list against the result. The word count stays inside the band.

## 2. The seven diagnoses

1. **Rhythm monotony.** Three or more consecutive sentences within about three words of each other, or every paragraph the same length. Merge two, split one, or end a paragraph on a short line.
2. **AI-sounding patterns.** Judge by clusters, not single words: "not X but Y" pairs, "not merely", lists of three, "a testament to", "couldn't help but", stacked em dashes, a closing line that states the moral, staged openers.
3. **Telling.** The narrator names the emotion or explains the subtext. Replace it with the physical beat the character already has.
4. **Empty senses.** A beat with only sight: add one of temperature, texture, sound, smell or body tension. Remove one if there are already three.
5. **Order slips.** A reaction before its stimulus, or speech before the reflex. Restore: stimulus, feeling, reflex, then action or speech.
6. **Voice drift.** A speaker whose sentence length, register or deflection no longer matches the profile. Fix it in the speaker's syntax and keep what the line means.
7. **Redundancy.** The same beat said twice, or a thought that repeats the action just shown. Cut the weaker one.

**Example (illustrative, from the bundled exemplar).**

> Before: The pressure at four hundred fathoms was not merely a physical weight; it was an ancient intelligence pressing its cold palm against the bronze viewport of the salvage rig.
> After: At four hundred fathoms the pressure leaned on the bronze viewport like a cold palm, patient and old.
> Reason: "not merely X; it was Y" is a flagged pattern. The image is kept. Depth, viewport and rig are unchanged.

> Leave alone: Thirty yards ahead, the gate was supposed to have remained dead for four centuries.
> Reason: concrete, carries a canon fact (four centuries), rhythm already varied.

## 3. Restraint

- Voice beats style rules. If the author's cadence is deliberately repetitive, keep it and say so in the log.
- Never change a plot fact, a stated power or cost, or resolve an open question. If a fact looks wrong, flag it to the author.
- In dialogue change the delivery (tags, beats, rhythm), not what the line reveals.
- Keep the chapter's legend for speech, thoughts and system text, and keep wikilinks working and out of table cells.

## Gotchas

- Swapping a word from a list ("delve" for "dig") makes new tells and breaks register. Fix the sentence, not the word.
- An em dash is a pattern only when its density is uniform. Thin it, do not purge it.
- A passing gate says nothing about prose quality, and a revision is not a canon check.
- If the author wants a rewrite from scratch, switch to `scene-drafting`.

## Quick Decision Checklist

- [ ] Gate run before and after, with the real output reported?
- [ ] The result is a candidate diff, or an in-place edit the author asked for?
- [ ] Do-not-touch list built and re-checked, and every edit has a diagnosis and a reason?
- [ ] Speakers still distinct (`nv voice-check`), and the word count inside the band?

## Deep references

- [references/trigger-evals.md](references/trigger-evals.md): read when editing this description.
