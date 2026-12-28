---
name: technical-writing
description: "Use before writing or rewriting any prose a person will read, even a short one: readmes, docs, PR descriptions, commit messages, reports. Covers structure, plain sentences, machine-text tells. Not for skills or agent rules."
---

# Technical writing

One idea: a tired reader should understand the text on the first read and be able to act on it.

> **Kind:** procedure, model-invoked. **Role:** writer and editor.

## 1. Fix the reader and the purpose

Name who reads it, what they already know and what they will do next. Follow the project's existing style, language and templates where they exist, because consistency beats these defaults. Product interface strings follow the product's copy guide, not this.

Read [references/diagrams-and-long-documents.md](references/diagrams-and-long-documents.md) when you will edit existing text, add or restyle a diagram, or deliver a long document.

Read [references/reframe-and-sharpen.md](references/reframe-and-sharpen.md) when the user asks for the expert terms for what they are building (reframe) or for a deeper version of a task prompt (sharpen).

Asked to restate your last message, say it again in plain words with no jargon, shorter and simpler than the original, as one person talking to another.

Done when: the reader and their next action are stated in one sentence.

## 2. Pick one mode per document

| Mode | Reader wants | Write |
|---|---|---|
| Tutorial | to learn by doing | what they will build; each step with the visible result; explanation in one clause and a link |
| How-to | to reach a goal | action only, competence assumed, forks allowed; title names the task |
| Reference | to look up a fact | description only, complete and dry, mirroring the structure of the thing |
| Explanation | to understand why | one bounded topic, with history, constraints and alternatives; opinion belongs here and in no other mode |

Mixing modes makes each reader skip most of the page, so split and link instead.

Pull request text, commit messages and reports are briefings, not one of these four:

- Commit: a subject that says what changes, then why, in the project's format.
- Pull request: what changes for the user and why, how it was checked, what is risky or left out. It reads in under a minute. Link logs and tables instead of pasting them.
- Report: the outcome first, then changes, checks actually run, limits and next steps. For a choice the reader must make, give every option weighed with its gain and cost, and the current state if there is one.

Read [references/course-exercises.md](references/course-exercises.md) when creating, stubbing or renumbering course exercise folders.

Done when: the mode or briefing type is chosen and no section belongs to another.

## 3. Shape the page

- Put the conclusion or the common case first.
- Headings in sentence case that carry the point; one top heading; no skipped levels.
- Numbered lists for sequences, bullets for the rest, items parallel, a full sentence introducing the list.
- Code, commands, files and flags in code font, with their real names. Interface element names in bold. Serial commas in English lists.
- Link text says where the link goes.

Done when: headings and first sentences alone tell the story.

## 4. Write plain sentences

- Address the reader as "you", present tense, active voice. Passive is fine when the actor is unknown or irrelevant.
- Write instructions as direct commands, never as narration or in the passive. In a procedure, drop "please", "simply", "easy" and "quickly".
- One thought per sentence, one instruction per step. Split steps over about 20 words and sentences over about 25.
- Put the condition or warning before the step it guards.
- Use the short everyday word and one name per thing. Give each word one meaning and use one verb per action.
- Do not invent jargon: use the words a developer would say aloud. Define a term the first time.
- Be specific: "a column rename fails the build", not "schema changes can cause issues".
- Vary sentence length so it does not read as a list of fragments. Do not open consecutive sentences with the same phrase.

Done when: no sentence needs a second reading.

## 5. Remove second readings

- Keep "only" and "not" next to the word they change.
- Point every "it" and "this" at one noun, never at a whole clause.
- Keep articles, "that" and verbs; repeat an article when a series could be misread.
- Break up long strings of nouns. Skip idioms, metaphors, aphorisms, personified code and Latin abbreviations.
- Make clear which parts "and" or "or" joins.
- Prefer a period to a semicolon. In prose, write no slashes between words and no "(s)".
- Text in parentheses is a complete grammatical unit.
- Avoid "-ing" words where you can.
- Spell out arrows and abbreviations in prose.

Done when: a non-native reader could not take any instruction two ways.

## 6. Cut the tells of generated text

Scan for these, then rewrite the sentence rather than swapping one word.

| Tell | Fix |
|---|---|
| filler ("in order to", "it is important to note"), stacked hedges, empty adverbs | delete; keep at most one hedge; give the number |
| "not just X, but Y"; groups of three by habit; false "from X to Y" ranges | state the point; list what there is |
| mirror sentences ("A without B, or B without A") and tidy closers ("it all falls out") | state the point once, then stop |
| inflated words (crucial, delve, leverage, seamless, showcase, pivotal) and "serves as" or "boasts"; additionally, enhance, foster, testament, underscore, vibrant | "use", "is", "has" |
| trailing "-ing" clause that adds no fact ("ensuring quality") | delete, or make it a claim with evidence |
| vague attribution ("experts say") | name the source or delete |
| metaphor nouns (landscape, substrate, north star, flywheel) | the concrete thing or mechanism |
| praise openers, chatbot sign-offs, pre-announcements, generic conclusions | start with the answer; end on a specific fact or plan |
| dashes or mid-sentence colons as connectors | a period or comma, never parentheses in the dash's place |
| curly quotes | straight quotes, unless the project's style says otherwise |
| bold on many terms, bold labels that repeat their line, decorative emoji, title case | plain text, sentence case |
| sentence that would fit unchanged in another project's docs | name the mechanism here, or cut it |

Do not overcorrect: keep the meaning, the author's intended tone and any long sentence that carries one idea well. When a rule makes a sentence worse, rewrite it differently or leave it.

Done when: one full pass over the draft finds none of these.

## 7. Check the text against the facts

Every command, path, count, link and behavior claim is true for the version being shipped: run the command or open the file. Say what was not verified. Give the command that regenerates any count.

Done when: each checkable claim was checked or is marked as unchecked.

## Gotchas

- Editing that changes a number, a condition or a quoted message is a content change, not polish.
- Shortening until articles and verbs vanish makes text denser, not clearer.
- A document that answers "how" and "why" at once usually needs two pages.
- Quoted text, licence text and vendored files stay as written.

## Quick Decision Checklist

- [ ] Reader and next action named
- [ ] One mode or briefing type
- [ ] Conclusion first, headings carry it
- [ ] One thought per sentence, one name per thing
- [ ] Generated-text tells removed
- [ ] Claims checked against the real thing

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
