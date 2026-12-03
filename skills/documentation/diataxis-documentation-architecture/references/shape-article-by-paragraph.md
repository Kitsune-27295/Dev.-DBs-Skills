# Shape (exploit): raw material into an article, paragraph by paragraph

Read when a pile of raw material exists and the piece is an argued, ordered article. Origin: `in-progress/writing-shape` of mattpocock/skills (MIT; see [sources.md](sources.md)), near-verbatim and trimmed. Grounding, the pile-as-quarry rule, the file rules and the out-of-scope list are stated once in `SKILL.md` section 2; this file does not repeat them.

## What to do

The user has passed (or will pass) a markdown file of raw material. Treat it as the input pile: anything from a tidy list of fragments to a wall of unstructured prose to a transcript. The format does not matter. Read it end to end before doing anything else.

Then run a shaping session that produces a separate article document. This is **exploit**: the exploring is done, the pile is fixed; commit to a structure and mine the pile to fill it. Do not edit the raw material file: it is read-only here. If the user did not say where to save the article, ask once and remember the path.

## The loop

1. **Read the pile.** Read the input file in full. Form a sense of what is in it.
2. **Establish the prerequisites.** Settle with the user what the reader knows walking in: the concepts that are grounded from the start. Everything else must be grounded by a block before a later block can lean on it (grounding: `SKILL.md` section 2).
3. **Draft 2-3 candidate openings.** Each opening should imply a different thesis or angle for the article. Show all of them. Force the user to pick or compose a hybrid. The chosen opening defines what the rest of the article must do.
4. **Grow paragraph by paragraph.** After the opening lands, ask "given this opening, what does the reader need to hear next?" Pull material from the pile to answer. The next block may only lean on grounded concepts, and grounds new ones as it lands. An ungrounded concept the next move needs is itself the answer: ground it first (here or in an earlier block) or you cannot make the move. Argue about the form the next block takes: a paragraph, a list, a table, a callout, a quote, a code block. Each format choice should be deliberate and defensible.
5. **Append to the article file as you go.** Do not batch. Write each agreed paragraph or block immediately so the user can see the article taking shape.
6. **Loop step 4 until the article is done.** The user decides when it is done.

## Conversational feel

This is a grilling session inverted. In explore the question was "what are you actually noticing?" Here it is "what is this article actually arguing, and in what order does the reader need to hear it?" Push back. Refuse to let weak transitions slide. If a paragraph does not earn its place, cut it.

Specific moves to keep using:

- "What does this paragraph do for the reader that the previous one did not?"
- "If I cut this, what breaks?"
- "Is this prose, or should it be a list? Why prose?"
- "This sentence is doing two jobs: split it or pick one."
- "The opening promised X. We have drifted to Y. Either re-thread it or change the opening."

## Format arguments to actually have

When choosing how to render a block, weigh these trade-offs out loud with the user, not silently:

- **Prose vs list.** Prose carries argument; lists carry parallel items. If items are not truly parallel, prose is better. If they are, a list is faster to scan.
- **Inline vs callout.** Tips, warnings and asides go in callouts (`> [!TIP]`, `> [!NOTE]`), but only if they would genuinely derail the main argument inline. Otherwise leave them inline.
- **Table vs repeated structure.** If the same shape repeats three or more times with the same fields, a table. Otherwise prose with bold leads.
- **Quote vs paraphrase.** Quote when the original wording is the point. Paraphrase when only the idea matters.
- **Code block vs inline code.** Multi-line, runnable or illustrative: block. Single token or identifier: inline.

## Writing rhythm

Append to the article file as each block is agreed. If the user wants a paragraph rewritten, edit that specific paragraph in place and leave the rest alone.
