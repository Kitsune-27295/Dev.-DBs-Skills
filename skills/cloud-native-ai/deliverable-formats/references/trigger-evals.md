# Trigger Evals: deliverable-formats

Expected skill in brackets. Not run against a host; see the run note at the end.

## Should trigger
1. "Make me a 10-slide deck for the board from these Q3 numbers and give me a PowerPoint." [deliverable-formats]
2. "Turn this report into a Word doc and a PDF I can send to the client." [deliverable-formats]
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
