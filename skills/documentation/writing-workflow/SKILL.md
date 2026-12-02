---
name: writing-workflow
description: "Write an article or essay in two moves, explore then exploit: mine raw fragments through an interview with no structure yet, then shape the pile into the piece either paragraph by paragraph (an argued, ordered article) or as a journey of beats (choose-your-own-adventure), always grounding a concept before a later block leans on it. Router with one method file per phase. Not for polishing sentences or removing AI-sounding prose (use `text-quality-gate`), for writing instructions that agents read (use `clean-code-for-agents`) or for classifying and splitting technical documentation into tutorial, how-to, reference and explanation (use `diataxis-documentation-architecture`). Use when the user wants to write a blog post, essay or article from scattered notes, ideas, a transcript or nothing yet, asks to mine or capture fragments, turn a pile of raw material into an article, or build the piece beat by beat."
---

# Writing Workflow

One idea: writing splits into **explore** (widen the space of what could be written, no structure) and **exploit** (commit to a structure and mine a fixed pile to fill it). Never mix them in one pass: structure imposed while exploring kills fragments; new material hunted while exploiting stalls the article. Each phase is an interview with the user (the discipline of `grilling`), one file per phase holds the method. Provenance and licence: [references/sources.md](references/sources.md).

## 1. Pick the phase

| Situation | Phase | Method |
|---|---|---|
| The user wants to write about something but has no pile yet, or the pile is thin | Explore: fragments | [references/fragments-explore.md](references/fragments-explore.md) |
| A pile exists (fragments, a wall of prose, a transcript) and the piece is an argued, ordered article | Exploit: shape, paragraph by paragraph | [references/shape-article-by-paragraph.md](references/shape-article-by-paragraph.md) |
| A pile exists and the piece is a journey: story, tour, explanation that unfolds one move at a time | Exploit: beats | [references/beats-journey.md](references/beats-journey.md) |

- Default order is explore, then exploit. Do not start exploit without raw material; do not impose phases, outlines or article structure while exploring.
- Shape versus beats: pick **shape** when the user can state a thesis and the order is an argument; pick **beats** when the path itself is the thing to discover and the user wants to choose each next move from candidates. Unsure: ask once, and default to shape.
- The phases hand over through a single markdown file: explore writes the pile, exploit reads it (read-only) and writes a separate article file.
- A tidy list is as good a pile as a transcript; the format does not matter.

## 2. Shared rules (stated once; the method files point here)

- **Files.** If the user did not give a path, ask once where to save, then remember it for the session. Before every write, re-read the file from disk: the user may have edited, reordered or deleted since the last turn, and those edits are preserved. Never overwrite blindly; edit one passage in place when asked and leave the rest alone.
- **Grounding** (both exploit phases). Every **concept** must be grounded before a block can lean on it: the reader either walked in knowing it or met it in an earlier block. A block that reaches for an ungrounded concept loses the reader. The unit is the concept, not the word for it: a block can lean on an idea the reader lacks even with no jargon in sight. Where a concept has a name (a **term**), grounding it means landing the idea and the term together. A concept is grounded in one of two ways: as a **prerequisite** (grounded before the opening, the reader brings it, fixed at the start) or **introduced** (a block establishes it, and it is grounded for every later block). Keep a running list of what is grounded and update it each time a block lands.
- **The lever.** What you make a prerequisite versus what you ground inside the piece: demand too much up front and you shut readers out; ground too much inside and the opening drowns in definitions. Settle it with the user when establishing prerequisites, and revisit it when a tempting block needs a concept nothing has grounded yet: the fix is a grounding block before it, or promoting the concept to a prerequisite.
- **The pile is a quarry.** Pull a fragment, rework it to fit, place it; split, merge or paraphrase freely. The article reads as one voice. Leftover fragments are fine: the piece ends when the journey is complete, not when the pile is empty.
- **Out of scope for exploit.** Editing the raw material file, mining brand-new fragments (name the gap instead: "we need an example here and the pile has none; give me one now or we cut this section"), publishing, platform formatting, frontmatter the user did not ask for.

## 3. Boundaries

| Need | Use |
|---|---|
| Tighten sentences, remove filler, check prose quality of a finished draft | `text-quality-gate` |
| Write or trim instructions and skills that agents read | `clean-code-for-agents` |
| Decide which kind of technical page this is, split or join doc pages | `diataxis-documentation-architecture` |
| Interrogate a plan or decision before building (the interview discipline itself) | `grilling` |

## Quick Decision Checklist

- [ ] Is there a pile? If not, explore first (no structure, no outline).
- [ ] Shape or beats chosen with the user, and the save path agreed once?
- [ ] Prerequisites settled and the grounded list kept current?
- [ ] File re-read before every write; the raw file never edited in exploit?
- [ ] Each block appended as agreed, never written ahead?

## Deep references

- [Fragments (explore)](references/fragments-explore.md): read when mining raw material with no structure yet.
- [Shape, paragraph by paragraph (exploit)](references/shape-article-by-paragraph.md): read when turning a pile into an argued article.
- [Beats (exploit)](references/beats-journey.md): read when building the piece as a journey of beats.
- [Sources](references/sources.md): upstream paths, MIT licence, what was adapted.
- [Trigger evals](references/trigger-evals.md): read when tuning the description or checking neighbours.
