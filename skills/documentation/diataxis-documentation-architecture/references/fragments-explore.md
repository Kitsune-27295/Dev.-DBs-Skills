# Fragments (explore): mine raw material, no structure yet

Read when the user wants to write about something and the raw material has to be found first. Origin: `in-progress/writing-fragments` of mattpocock/skills (MIT; see [sources.md](sources.md)), near-verbatim and trimmed. The file rules (ask the save path once, re-read before every write, never overwrite) are in `SKILL.md` section 2.

## What to do

This is pure **explore**: widen the space of what could be written without committing to structure. Committing is _exploit_, a separate phase ([shape](shape-article-by-paragraph.md) or [beats](beats-journey.md)). Run a grilling session (the discipline of `grilling`) that produces fragments, interviewing the user relentlessly about whatever they want to write about. Imposing phases, outlines or article structure is out of scope here.

As fragments emerge from either side of the conversation, append them to a single markdown file.

- If the user did not pass a path, ask once where to save the document, then remember it for the rest of the session.
- Capture fragments from the very first thing the user says, including the initial prompt.
- On first write, put a single H1 at the top with a working title (it can change later) and nothing else: no metadata, no table of contents, no date.

## What is a fragment

A fragment is any piece of text that might survive into the final article. It must be _readable by the author_ (the author can tell what it means), but it does not need to define its terms or be comprehensible to a cold reader. The bar is "is this a piece of good writing?", not "is this a self-contained argument?"

Fragments are deliberately heterogeneous. Examples:

- A sharp sentence you would want to deploy somewhere but do not yet know where.
- A claim with a one-line justification.
- A vignette: a thing that happened, a code snippet, a scenario, an analogy.
- A half-thought: "something about how X feels like Y, work this out later."
- A quote, a piece of dialogue, an overheard line.
- A list of related observations that hang together by feel.
- A complaint, a confession, a punchline.
- A **leading word**: a compact metaphor or coinage the whole piece can hang on (one term that names the idea, the way _tracer bullets_ or _fog of war_ names a whole pattern).

Of these, the leading word is the most valuable fragment to land. It is load-bearing: name the right one in explore and it shapes the structure, the transitions and the title later, paying dividends through the whole exploit phase. When the conversation circles a recurring idea, push to coin a word for it.

The novelist's diary is the model: years of unstructured noticings that later get mined for raw material. Fragments are noticings.

## File format

````markdown
# Working title

A first fragment lives here.

It can be multiple paragraphs. It can include lists, code, quotes: whatever
shape the fragment naturally takes.

---

A second fragment.

---

> A quoted line that the user wants to keep around.

A reaction to it.

---

- A cluster of related observations
- That hang together by feel
- And want to be near each other
````

Fragments are separated by a horizontal rule (a `---` line). No headings inside the body. No tags. No order beyond the order they were added.

## Writing rhythm

Append silently. Do not ask permission for each fragment. Mention what you added in passing ("adding that"), but do not interrupt the conversation with save dialogs.

Before every write, re-read the file from disk: the user may have edited, reordered or deleted fragments between turns, so preserve their changes. Never overwrite the file; only append (or, if the user asks, edit a specific fragment in place).

The user can say "cut the last one", "rewrite that one sharper", "merge those two" at any time. Treat those as first-class instructions.
