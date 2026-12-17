# Trigger Evals: deliverable-formats

Expected skill in brackets. Not run against a host; see the run note at the end.

## Should trigger
1. "Make me a 10-slide deck for the board from these Q3 numbers and give me a PowerPoint." [pptx, since 2026-12-10; the format skill is vendored in this pack]
2. "Turn this report into a Word doc and a PDF I can send to the client." [docx or pdf, since 2026-12-10]
3. "I need a dashboard of weekly signups with the query behind each chart." [deliverable-formats]
4. "Can you make a 20-second animated explainer of how our checkout works?" [deliverable-formats]
5. "This agent can't produce slides here. What is the fallback to build a deck without the Claude app?" [deliverable-formats]

## Near misses (belong to neighbors)
1. "Tighten this paragraph and remove the AI-sounding phrases." [unslop or technical-writing]
2. "Build the chat UI for our support bot that calls a webhook." [make-bot-ui]
3. "Write a SKILL.md that creates slides." [skill-creation-workflow]
4. "Review the quality of our chatbot's answers with a judge." [ai-evals]

## Run note, 2026-12-10

Simulated router, not a host: a haiku-class model saw only the 65 name+description lines, 3 independent runs, the 20 prompts of both new skills shuffled differently in each run, pass threshold 0.5. Result: 12 of 12 prompts that belong to a new skill routed to it (3/3 each; this counts the near miss in the deliverable-formats list that belongs to ai-evals) and 8 of 8 near misses that belong to a neighbor went to that neighbor and not to a new skill (3/3 each). Caveat: the prompts were written by the same author as the descriptions, so the score is likely optimistic; add prompts from real users before relying on it, and rerun when a description changes.

Sanity run after vendoring nine upstream skills, 2026-12-10 (one simulated router run over 74 skills, 10 prompts, not a host): deck went to `pptx`, Word to `docx`, PDF form to `pdf`, spreadsheet to `xlsx`, landing page to `frontend-design`, staggered web animation to `gsap-core`, the eval prompt to `ai-evals`; the dashboard, the animated explainer and the "which skill for a mockup, a deck or a video" prompts stayed with `deliverable-formats`. Single run, so treat it as a collision check only.

Sanity run after vendoring `canvas-design`, 2026-12-11 (simulated router, haiku-class, 78 skills, 3 shuffled runs, 7 prompts in plain user language): an artistic A3 poster as PNG and a minimalist art piece as PDF went to `canvas-design` in 3 of 3 runs each; merging PDFs went to `pdf`, a distinctive landing page to `frontend-design`, a sequence diagram to `mermaid-diagram`, and a 10-slide deck with no file format named to `deliverable-formats`, all 3 of 3; `canvas-design` fired on none of the near misses. Not a host run.

## Admission and output eval, 2026-12-10 (skill-creation-workflow steps 2 and 8)

**Admission:** native artifact types, host skills and the vendored document skills already cover most production; this skill passes only as a router with a fallback and inspection rules (the overlap is high, and it should stay small). Three should-trigger phrases and near misses exist above.

**Output eval** (one prompt, fresh context per arm: a 6-slide board deck and a one-page dashboard from a CSV in a terminal agent with no document tool). Both arms planned a render-and-inspect step, stated the export format and refused to invent comparisons (dropped). Only the skill arm: named the chosen producer and why in one line, required a source for every number ("not measured", never zero) and said the dashboard is a static snapshot. Defect found: the skill arm chose the fallback library instead of the vendored `pptx` skill because step 2 mixed the platform's pre-built skills (absent in Claude Code) with this pack's vendored ones; step 2 was reworded. Token cost (subagent totals): 67.1k with the skill against 56.3k without, about 11k more. Single prompt, single run per arm, no blind judge: smoke test only.

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| Build me a slide deck presenting our Q3 roadmap to the board. | `deliverable-formats` | 3/3 (re-run after adding the questionnaire Not-for) |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.

## Second round, 2026-12-11: two model tiers

Same method, 21 prompts (the 18 above plus a slide deck, a PR review and a branded-ID boundary), roster-only answers, 3 runs on haiku and 3 on sonnet.

| Prompt | Expected | Result |
|---|---|---|
| Build me a slide deck presenting our Q3 roadmap to the board. | `deliverable-formats` | 3/3 haiku; sonnet 0/3, all three named the vendored `pptx`, which also claims decks: an accepted overlap with a vendored skill that cannot be edited |

## Third round, 2026-12-11: owner of format-less decks stated in the description

The vendored `pptx` description claims every "deck", "slides" or "presentation" and cannot be edited, so sonnet sent a format-less deck there (0/3). The description now says this skill owns deck, presentation, document and spreadsheet requests that name no file format and hands a named `.pptx`, `.docx`, `.xlsx` or `.pdf` file to the vendored skill. 3 sonnet and 3 haiku runs, roster-only answers.

| Prompt | Expected | Result |
|---|---|---|
| Build me a slide deck presenting our Q3 roadmap to the board. | `deliverable-formats` | 6/6 (sonnet was 0/3) |
| Put together a short presentation explaining our new onboarding flow. | `deliverable-formats` | 6/6 |
| Make a one-page dashboard from this sales CSV. | `deliverable-formats` | 6/6 |
| Edit the speaker notes in quarterly-review.pptx and fix the typos on slide 4. (boundary) | `pptx` | 6/6 |
| Extract all the text and tables from contract.pdf. (boundary) | `pdf` | 6/6 |
