# Prompt patterns for rules, briefs and instruction text

Read when a rule or brief is being written or rewritten and the question is how to word it, not where it lives (placement, triggers and budgets are in `SKILL.md`). Own wording; no source text was copied.

## Contents
- What a current model cannot know
- Structure of a rule or brief
- Examples versus rules
- Constraint phrasing
- Output contracts
- Test the wording by eval
- Pitfalls

## What a current model cannot know

A capable model plans, explores a repository and reasons without coaxing. Wording tricks aimed at weaker models mostly add noise: magic reasoning phrases, role preambles, capital letters, threats, step lists for work it can plan itself. What it cannot infer is the part worth writing: your intent, your constraints, your definition of done, and how to check it. Spend the words there.

## Structure of a rule or brief

For anything open to misreading, cover four things, in this order:

1. **Situation:** the current state the reader cannot see (the file, the symptom, what is already ruled out). Include any repro step, log or link you already have.
2. **Task:** what must change, and why it matters.
3. **Approach:** only a preference that is real (a pattern to reuse, a limit); otherwise leave the method open. State the process constraints too: reproduce first, no code yet, no behavior change, or review before proceeding.
4. **Result:** the observable end state, ideally a command whose output proves it.

Skip the structure when the request is unambiguous (delete one unused import). Before sending, ask: could someone without my screen act on this, would two very different outputs both pass, and did I say what success looks like?

## Examples versus rules

- A rule states the boundary; one example shows the shape. When format or style matters, one input and output pair outweighs a paragraph of description.
- For repetition inside a codebase, point at two existing files ("a new handler like `a` and `b`") instead of describing the pattern; the files stay true when the pattern shifts.
- Use two examples that differ in one respect, so the reader can tell which differences matter. One example alone gets copied literally, including its accidents.
- Keep an example out of a rule file unless it prevents a repeated mistake; every line loads each turn.

## Constraint phrasing

| Weak | Better | Why |
|---|---|---|
| "Never edit migrations." | "Do not edit applied migrations; add a new one (they ran in production)." | The reason lets the reader handle the case the rule did not foresee |
| "Do NOT use a cache." | "Read from the database on each request; the data changes per call." | Say what to do, not only what to avoid |
| "Be careful with auth." | "Every route checks the session before the handler body." | A verifiable statement replaces advice |
| Five rules, all emphasized | Two rules that matter, the rest plain | Emphasis everywhere becomes noise, and shouted rules get over-applied |

If a constraint is a hard boundary, it belongs in a permission, hook or lint (`SKILL.md` section 4), not in stronger wording.

## Output contracts

When the result feeds another reader or a parser, name its shape:
- The fields or sections, in order, and what an empty one looks like ("none found", not blank).
- The length cap and the language.
- What to do when the answer is unknown: say so and name what was not checked, never fill the gap. A "none found" also lists what was checked.
- For a brief to a subagent: it returns text only, opens with what it loaded, and separates observed facts from assumptions.

Put long inputs first and the question last; for a review, ask for the quoted passage before the verdict.

## Test the wording by eval

Treat a rule as a hypothesis. Run one realistic task twice in fresh contexts, once with the rule and once without, and keep only the assertions that separate the two runs; an assertion both pass, or both miss, tests nothing. A rule that changes no assertion is a candidate for deletion. Method and result format: `skill-creation-workflow`.

## Pitfalls

- Restating the same rule in a brief, a rule file and a skill: one home, the others point to it.
- Describing the method step by step when the goal and the check would do; the model then returns your average solution.
- Listing skills or steps the reader's procedure already has: the list drops or reorders them. Name a skill only to override one choice.
- Verification missing: "done" with no test, command or screenshot named.
- Saying it twice in chat: the second time it is a rule candidate (`SKILL.md` section 1a, update step 3).
