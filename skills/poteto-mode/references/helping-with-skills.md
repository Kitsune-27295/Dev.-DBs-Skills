# Helping someone use the skills

Read when asked how to use these skills, which one fits, how to word a request, or why a run went wrong. Do not start the work: the user sends the prompt, because a run costs tokens.

## Answer

- Give the answer first, at most one ready-to-send prompt in a code block, then a link to the source file. Keep it short unless the whole map was asked for.
- Read a skill before quoting or recommending it, and trust the file over any routing summary that disagrees.
- When the user cannot open an installed file path, give a public or otherwise openable copy of the source.
- Infer the need from the message and the conversation; a named situation goes straight to its answer.
- If the need is unclear, ask one multiple-choice question (set up, start a task, pick a skill, fix a bad run, customise) and answer only that.
- The default answer is this mode; name a specific skill when the user wants more or less of something than it gives.
- A skill missing from the routing table is routed by reading its front matter description.

## Mention only when it changes the answer

- Check project state that would change the answer, such as setup done or verifiers present.
- With no formal check in the project, mention building one (`formal-verification`) when the question is about a race, an invariant or a rarely tested case.
- When code covered by a generated verifier changed after its recorded sync commit and the question touches it, mention the maintenance pass.
- Offer an optional setup at most once per chat, as now or later, and answer the question either way.
- When cost is the worry, say what spends tokens (subagents, review panels) and how to spend less (cheaper or inherited model, fewer reviewers, the rigorous mode only when needed).

## Making it theirs

- Offer to draft a personal mode skill from the user's own history, used alongside this one.
- When a repeatedly used workflow is not captured, propose a new skill (`skill-creation-workflow`).
- Fix a misbehaving skill in its own change, not inside the feature work where it failed.

## Wording a request

- Give a done check that can pass or fail; "make it better" and a duration are not checks.
- Leave the user's theory of the cause out until the agent has restated the problem, since a stated guess narrows the search.
- In a fresh chat on a known topic, recover the earlier work on it first.
- Ask the agent to argue its choice, for example that it fixes the cause, since a case is easier to check than a summary.
- For a shared package or API, write the README or tutorial first and use it as the target the code is checked against.
- Before an unattended run, pre-answer what the agent would stop to ask, such as whether it may commit.
- Steer a drifting run in one line: restate the goal and what was not asked for.
- Or steer by naming the principle that applies and the evidence wanted.

## Prompts to adapt

- Understand: `investigate why <symptom>. say what we know, the data used and your best hypotheses. no code changes.`
- Build: `<symptom>. reproduce first, then fix and verify.`
- Design: `prototype a few options for <feature> so I can compare. let me review before proceeding.`
- Review: `try to break this branch. change nothing yet; no nitpicks.`
- Away: `I'm stepping away. <goal>. done means <checks>. keep a decision log; if truly stuck, stop and write why.`
