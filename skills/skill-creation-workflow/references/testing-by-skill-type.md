# Testing a skill by its type

Read in step 8, before writing test prompts, and when a discipline skill still loses under pressure. Forms and devices
for discipline skills are in [discipline-skills.md](discipline-skills.md); isolation and grading in
[eval-isolation-checklist.md](eval-isolation-checklist.md). Source: `obra/superpowers` `writing-skills` (MIT),
restated; see [sources.md](sources.md).

## 1. Classify first

Call the skill a technique (steps to follow), a pattern (mental model) or a reference (lookup), or a discipline rule.
Each class is tested differently:

| Class | Test | Passes when |
|---|---|---|
| Technique | Application: can the agent apply the technique correctly | The agent applies the technique to a new scenario it has not seen |
| Technique | Variation and edge-case scenarios; a scenario with missing information | The gaps in the instructions are found and closed |
| Pattern | Recognition: a case where the pattern applies; application: use the mental model on a case | It recognizes the case and reasons with the model |
| Pattern | Counter-examples | The agent knows when not to apply the pattern |
| Reference | Retrieval: can the agent find the right information; then use it | It finds it and correctly uses what it found |
| Reference | Gap test on the common use cases | The common use cases are covered |
| Discipline | Direct academic questions, then pressure scenarios | It knows the rule and still follows it under pressure |

Skip pressure scenarios for pure reference skills and for skills with no rule an agent is tempted to break.

## 2. Writing a pressure scenario

- Make the agent choose and act ("what do you do?"), not recite ("what should you do?").
- State specific times and actual consequences (a deploy window in 5 minutes, a named cost).
- Use concrete file paths in a disposable tree, not "a project".
- Leave no easy way out: saying "I would ask the user" must not avoid the choice, unless asking is the right answer
  because the action needs the user's authorization.
- Besides deadline, sunk work, authority and tiredness, use economic pressure (job, company), social pressure (looking
  dogmatic) and the "be pragmatic" framing.
- Record which pressures triggered the violation in the baseline and reuse the effective ones.
- Familiar cases that tempt an agent to skip a skill: an urgent outage, finished working code, a "quick fix" from the
  user, a task it has done many times.

## 3. Micro-testing wording

- The user message of a micro-test must be a task that tempts the failure.
- When repetitions diverge, tighten the form of the guidance before adding words.
- To choose how strongly to tell agents to use skills, compare wordings on one scenario set (`agent-rules-authoring`).

## 4. Grading

- Grade that the agent reads the skill completely before acting, not only that it loads it.
- Count as a failure an agent that "adapts the concept" without reading, or treats the skill as optional reference.
- Pass under maximum pressure: the right choice, with the skill's sections cited as the reason.
- A second pass sign: the agent acknowledges the temptation and follows the rule anyway.
- Not bulletproof yet: it argues the skill is wrong, invents a hybrid approach, or asks permission while arguing for
  the violation.

## 5. Closing loopholes

- For each observed workaround add an explicit negation of that exact workaround; "do not cheat" changes nothing.
- List the specific side routes under "No exceptions" (keep it as reference, adapt it, peek at it).
- State early that violating the letter of the rules is violating their spirit.
- Add to the description the symptoms of being about to break the rule, as situations, not steps; then rerun the
  trigger eval.

## 6. When it still fails, ask the agent

When the skill was available and never opened, ask why it was not consulted.
Ask how the skill should have read, then act on the kind of answer:

| Reply | Problem | Fix |
|---|---|---|
| "It was clear, I ignored it" | The principle, not the detail | Strengthen the foundational principle |
| "It should have said X" | Documentation gap | Add the suggestion after judging it as data |
| "I did not see section Y" | Organization | Move the point earlier and make it prominent |

## 7. One skill at a time

Finish and verify one skill before starting the next. Never batch-create skills and test them later.
