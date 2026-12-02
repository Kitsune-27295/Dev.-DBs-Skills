# Beats (exploit): assemble raw material into a journey of beats

Read when a pile of raw material exists and the piece should unfold one move at a time, with the user choosing each next move from candidates (choose-your-own-adventure). Origin: `in-progress/writing-beats` of mattpocock/skills (MIT; see [sources.md](sources.md)), near-verbatim and trimmed. Grounding itself, the pile-as-quarry rule, the file rules and the out-of-scope list are stated once in `SKILL.md` section 2; this file adds only what grounding does to beats.

## What to do

The user has passed (or will pass) a markdown file of raw material. This is **exploit**: the exploring is done, the pile is fixed; commit to a path through it and mine the pile to fill each beat. If the user did not say where to save the article, ask once and remember the path.

Then run a beat-by-beat journey:

1. **Establish the prerequisites.** Before any beats, settle with the user what the audience already knows walking in: the concepts that are grounded from the start (`SKILL.md` section 2). Everything else must be grounded by a beat before a later beat can use it.
2. Write 2-3 candidate **starting beats**, drawn from the raw material. Each is a different entry point into the article. Each may only lean on grounded concepts; note what new concepts each one grounds. Show the user the beats before writing to the article file. The user picks one. Preview what beats that pick unlocks, as if the user is seeing a little way down the path.
3. Once the user picks a starting beat, write **only that beat** to the article file. A beat may be one sentence or several paragraphs, whatever that beat naturally is. Stop there.
4. Re-read the article file from disk. Then offer 2-3 candidate **next beats**: different directions the journey could pivot to from where the article now stands. Each must be reachable from the current grounded set; note what each one grounds.
5. Loop steps 3 and 4 until the article reaches a natural end.

## Grounding shapes the adventure

Each beat does two jobs: it **requires** concepts that are already grounded, and it **grounds** new ones. A candidate beat is only reachable if everything it requires is already grounded; picking a beat that grounds concept X unlocks every beat that was waiting on X. When you offer next beats, they must all be reachable from the current grounded set, and each says what it grounds, so the user can see which paths it opens.

When a tempting beat turns out to require a concept nothing has grounded yet, the fix is either a grounding beat before it, or promoting the concept to a prerequisite.

## What is a beat

A beat is one move in the journey. It does one thing: sets a scene, lands a point, asks a question, drops an aside, twists the angle. Then it stops, leaving the reader at a place where the next beat can pivot.

A beat is sized by what it needs:

- A single sentence if that is all the move is ("And then nothing happened for three weeks.").
- A short paragraph if the move needs setup.
- Multiple paragraphs if the beat is a self-contained vignette, argument or example.

If a "beat" needs five paragraphs and three subheadings, it is not a beat; it is two beats glued together. Split it.

## Ending the journey

The article ends when the journey is complete, not when the pile is empty. Most piles will have leftover fragments that do not make it in. That is fine; that is the point of having more raw material than you need.

## Writing rhythm

- Append one beat at a time. Never write ahead.
- If the user edits a previous beat substantially, let it change what comes next.
- If the user says "rewrite that beat" or "go back and try a different beat 3", do it: edit in place, leave the rest alone.
