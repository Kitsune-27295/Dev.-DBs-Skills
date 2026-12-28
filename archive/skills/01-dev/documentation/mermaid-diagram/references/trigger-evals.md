# Trigger Evals: mermaid-diagram

Expected skill in brackets. Not run against a host; see the run note at the end.

## Should trigger
1. "Add a diagram to this ADR showing how a request moves from the browser through the API to the database and back." [mermaid-diagram]
2. "My Mermaid block says 'Unsupported markdown: list' when I label a node '1. Intro'. How do I fix it?" [mermaid-diagram]
3. "Turn this SQL schema into an ER diagram I can paste in the README." [mermaid-diagram]
4. "The state machine in our runbook is a wall of text. Is a diagram worth it, and which kind?" [mermaid-diagram]
5. "Can you clean up the layout of this flowchart without changing any of its nodes or arrows?" [mermaid-diagram]
6. "I need a diagram of the order lifecycle for my Obsidian vault note that also renders in Obsidian." [mermaid-diagram]

## Near misses (belong to neighbors)
1. "Tighten the wording of this paragraph and remove the AI-sounding phrases." [unslop or technical-writing]
2. "Make a dashboard of weekly signups with a chart for each metric." [deliverable-formats]
3. "Draw a statistical chart of revenue by region with confidence intervals." [not this skill: a data chart tool]
4. "Make a short animated explainer video of our checkout flow." [deliverable-formats]
5. "Model the formal state machine of this protocol and check its invariants." [statechart]

## Run note, 2026-12-10

Simulated router, not a host: a haiku-class model saw only the 75 name+description lines, 3 independent runs, the 11 prompts shuffled differently in each run, pass threshold 0.5. Result: 6 of 6 should-trigger prompts routed to `mermaid-diagram` (3/3 each) and 5 of 5 near misses went to their neighbor or to none (3/3 each: the formal state machine to `statechart`, the video and the dashboard to `deliverable-formats`, the wording request to `unslop`, the statistical chart to none). Caveat: the prompts were written by the same author as the description, so the score is likely optimistic.

## Admission and output eval (skill-creation-workflow steps 2 and 8), 2026-12-10

**Admission:** the pack had no owner for Mermaid (three core skills only consume it), the foundation skills must stay intact, and the three source skills overlap and conflict (one forbids HTML, init directives and more than 12 nodes, the others tolerate them), so a pack-original skill with target profiles passed. The upstream extension was then read to verify the licence and the method (see `sources.md`).

**Output eval** (one prompt, fresh context per arm, same model, no tools: add a diagram for a paragraph describing an order flow with three decisions and a retry, and say how sure you are it renders). Both diagrams **parse** (Mermaid 12.4.1, parser only); both quoted labels, avoided the reserved `end` id and said honestly that nothing was rendered; those assertions were dropped. Only the skill arm: stated whether the diagram earns its place and named the profile, stayed within the profile's node limit (11 against 16 nodes in the baseline), wrote a lead-in sentence, used descriptive ids and kept facts in the prose. Only the baseline: a longer list of interpretation questions (whether the backordered path reserves stock, how to draw a retry count). The skill arm gave "roughly 95%" confidence with no basis; the skill only requires saying which check ran. Token cost (subagent totals): 67.7k with the skill against 55.0k without, about 13k more. One prompt, one run per arm, no blind judge, the grader wrote the checklist: a smoke test only.
