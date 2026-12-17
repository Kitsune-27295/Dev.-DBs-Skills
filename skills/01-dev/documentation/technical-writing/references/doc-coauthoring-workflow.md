# Co-authoring a document with the user

Read when the user is starting a substantial document (spec, proposal, decision doc, RFC, PRD, design doc) and the knowledge that must go into it sits in their head, not in the repo. Not for a short edit, a README fix or prose cleanup (`unslop`).

One idea: **the writer knows things the agent does not, and the reader knows nothing; close the first gap before drafting, and test the second before declaring done.** Offer the workflow once and let the user decline; if they do, write freeform.

## 1. Gather context (before any draft)

1. Ask five short meta questions: document type, primary reader, what the reader should do or decide after reading, a required template or format, other constraints. Shorthand answers are fine.
2. Ask for an unordered dump: background, why the alternatives were rejected, past incidents, deadlines, dependencies, stakeholder worries. Read any linked document or thread the host can open; if it cannot, say so and ask for a paste. Do not search tools for unfamiliar names without asking first.
3. Ask 5 to 10 numbered questions about the gaps. Accept shorthand ("1: yes, 3: no, backwards compatibility").
4. **Done when** your next questions are about edge cases and trade-offs, not basics.

## 2. Build section by section

- Agree the section list first (3 to 5 for a type the user does not know); start with the section with the most unknowns (the core proposal or technical approach) and leave the summary last.
- Create the scaffold once: every heading with a one-line placeholder, in a file or the host's document tool.
- Per section: (a) 5 to 10 clarifying questions; (b) brainstorm 5 to 20 numbered candidate points, drawing on context the user may have forgotten; (c) the user keeps, drops or merges by number, with a reason, because the reasons teach you their priorities; (d) one gap-check question; (e) draft it into the placeholder; (f) refine with small targeted edits, never by reprinting the whole document.
- Ask the user to say what to change instead of editing the file by hand; if they do edit it, read the diff and learn from it.
- After three rounds with no substantive change, ask what can be cut.
- At about 80% done, re-read the whole document for flow, contradictions, repeated points and filler sentences.

## 3. Test with a reader who has no context

Run in a fresh context (no conversation history, only the document text), by a subagent when the host has one, otherwise ask the user to paste the document into a new chat.

1. Predict 5 to 10 questions a real reader would ask of this document.
2. Give the fresh reader only the document and one question at a time; compare each answer with what the author intended.
3. Ask the fresh reader what is ambiguous, what knowledge the document assumes, and where it contradicts itself.
4. Fix each gap in the section that caused it, then retest. **Done when** the reader answers correctly and finds nothing new.

Close by telling the user to read it once themselves and re-check facts, links and numbers: they own it.

## Gotchas

- A reader test that reuses the authoring conversation proves nothing; the context must be clean.
- Brainstorm lists belong in the chat, not in the document file.
- Images without alt text are invisible to an agent that reads the document later; offer to add descriptions.
