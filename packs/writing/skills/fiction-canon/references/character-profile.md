# Character profile

## Intake
Mode: **A** shown in canon; **B** only mentioned; **C** original, maybe built from references; **D** variant (alternate universe, crossover, later age) on top of another. Size: sketch, standard (default) or deep. State the snapshot (which point of the timeline) and assumptions in one line. Ask at most one question, only if subject or mode cannot be inferred.

## Evidence tags
Each row has a basis and a confidence (H, M, L).
E explicit in text · B behaviour observed · R reported by a character · A imported from another version · W wiki or secondary · I your inference · S designed by you · F fan material.
- I or S alone, and any row containing A, never get H. In mode B, H needs E or B.
- Designed content is never worded as canon.

Run `python -I <skill-dir>/scripts/check_profile_tags.py <profile.md>` (run; `--selftest` first) on tables that have `Basis` and `Conf` columns.

## Collect
Read scenes for action, thought, speech, others' reactions and context; weigh choices that cost something above easy ones. Separate what the character says about themselves from what the story shows.

Mode B: keep a hearsay table (speaker, relation, motive, witnessed or second hand, timing, claim). One speaker stays low; independent agreement raises it; a rival's praise weighs more than a friend's; a topic everyone avoids is evidence. Another version may fill gaps only if identity and world match and the author allows it; the target canon wins.

## Analyse
1. Traits from behaviour only, before reading any summary; two anchors from different scenes per rating.
2. Then motives, beliefs, coping, morality (see `character-lenses.md`).
3. Log contradictions: first try "depends on the situation", then "changed over time", then "weak source".

## Background and situations
- Timeline rows: event, the lesson the character drew, what it left (belief, habit, trait). Add something protective for each wound. One event alone rarely explains a broad trait.
- World rules (rank, danger, law, magic cost, taboo): keep only those with a consequence for this person.
- If-then rows: situation, how they read it, what they feel and want, what they do, what it costs. Rows with identical behaviour add nothing. Include one that surprises and explain it.
- Stress stages: baseline, strain, breakdown, recovery, with observable signs.

## Synthesise
One sentence of core organising principle that the rows obey. Two or three tensions, each with a rule for which side wins when. For originals: each reference contributes at most two layers, none supplies both wound and coping, and the result differs from every reference in several of: wound, goal, coping, morals, role, voice. Check for a renamed copy and for a flawless favourite (no costs, universal admiration).

Test with three situations the sources never show: the profile must predict a specific answer. If it cannot, add the missing row.

## Output, in order
Scope (mode, size, snapshot, sources) · essence · traits · values, goals, coping, morals, self-image · life timeline · situations and stress · voice and habits · relationships (including one where the other sees them differently) · possible growth and regression · writer's do and do-not with sample reactions · confidence by area, contradictions, invented items, open questions, sources · `Not checked:` what you could not read or verify.

A sketch keeps scope, essence, traits, goals, situations and audit. An area with no evidence says so; it is not padded.
