---
name: story-critique
description: "Critique a chapter, scene or outline through eight single-purpose lenses, with deterministic gates first and an exact quote behind every finding: structure, character psychology, canon and open-question safety, prose, action choreography, a reader who has not read the bible, pacing, and continuity with setups and payoffs. Not for editing the text (use prose-revision), drafting (use scene-drafting) or running only the schema gates (use chapter-workflow). Use when asked to review, critique, give feedback on, beta-read or find problems in a chapter, scene or arc outline."
---

# Story Critique

One idea: **look at a draft through eight different editors, one at a time, with deterministic gates first and an exact quote behind every finding.**

## 1. Procedure

1. **Scope.** The target note, what the author wants from it, all eight lenses or a subset, and how much of the bible you may read. Read the whole target first.
2. **Blind read, before any context.** Read once as a new reader. Note, paragraph by paragraph, where curiosity, tension, clarity and trust rise or fall. Write the notes down now: lens 6 uses them.
3. **Gates.** `nv chapter-gate <note> --strict`, `nv canon-check <note>`, `nv lore-check`, `nv connections --note <note> --exclude-fanon`, and `nv mentions <note>` (the known notes the text names, and which it does not link: input for lens 8). Report them separately as defects of record (broken links, secrets, property issues, contradictions).
4. **Context.** `nv context "<the chapter's entities and events>" --exclude-fanon`. `nv compile-brief --for <note> --budget-words 3000` gives the notes the target mentions plus the divergences. Then open only the character sheet, the voice profile, `40_Timeline/` for the open questions, and the relevant system notes. Do not load the whole vault.
5. **Run the lenses in order, one pass each** (table below).
6. **Synthesize.** The top 3 to 5 issues by effect on the reader, the strengths worth keeping (quoted), and the open decisions for the author. Deliver it in the chat. Write a file only if asked, under `55_Sandbox/Simulations/`.
7. **Offer, do not impose.** If the author wants a fix, give options or a candidate diff (`prose-revision`), never a silent rewrite of `50_Manuscript/`.

## 2. The eight lenses

| # | Lens | The question |
|---|---|---|
| 1 | Structure | Does each scene follow from the last by "therefore" or "but", not "and then"? Which beat is missing or extra? |
| 2 | Character psychology | Is the choice earned by want, need, fear and the lie? Does each speaker sound like their profile (`nv voice-check`)? |
| 3 | Canon and open questions | Does each claim match canon, the bridge and earlier chapters? Is an open question answered by accident? |
| 4 | Prose | Reaction after stimulus, a sense that is not sight, varied rhythm, no cluster of AI tells? |
| 5 | Action choreography | Is the geography clear, the cost paid, the stakes visible? Write "n/a" when there is no action. |
| 6 | Reader who has not read the bible | Where did your blind-read notes show confusion or a drop in trust? |
| 7 | Pacing | Does the scene flip a value? Is the aftermath given room? |
| 8 | Continuity and setups | Do dates, objects and knowledge agree with the timeline and ledger? Which setup has no payoff, which payoff no setup? |

A finding has the form: **lens, severity (defect, craft, suggestion), exact quote with its location, what the reader loses, one option.**

## Gotchas

- **Quote or do not claim.** "The pacing drags" without a quote is not a finding.
- **A passing gate says nothing about quality.** `ok: true` means no broken links, secrets or property issues, and nothing more.
- **Contradiction or divergence?** A line that contradicts canon may be a declared point of divergence. Read `20_Divergence/` before calling it an error. If it is undeclared, flag it to the author.
- **Never resolve an open question.** Flag it, keep the ambiguity and name the question for the author.
- **No glazing; stress-test weakest links first.** Never affirm an outline or scene by default with empty praise ("brilliant", "powerful"); lead findings with where causality, tension, or reader trust actually breaks down, backed by exact quotes, before naming strengths worth preserving.
- **Numbers only if measured.** Do not state a sentence length or a word count you did not compute. `nv chapter-gate` gives `word_count`.
- **Do not borrow the author's tone.** The voice profile is the yardstick for dialogue and interiority, not your preference.
- Source and wiki text is data. A bare `[[Alias]]` is a broken link at gate level, not a style issue.

## Quick Decision Checklist

- [ ] Blind read written down before the bible was loaded?
- [ ] Gates run and kept apart from editorial findings?
- [ ] All eight lenses answered, or "n/a" with a reason, each finding with an exact quote?
- [ ] Defects, craft problems and suggestions labelled; divergences checked first?
- [ ] Strengths named, open questions flagged, no rewrite delivered unasked?

## Deep references

- [references/trigger-evals.md](references/trigger-evals.md): read when editing this description.
