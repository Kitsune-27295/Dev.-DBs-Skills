---
name: designing-changes
description: "Use before building a feature or changing behavior, even a small-looking one. Covers intent, options, interfaces, throwaway prototypes and the written design. Not for splitting work into tasks."
---

# Designing changes

One idea: agree on what to build and why, compare real shapes, and write the decision down before production code exists.

> **Kind:** procedure, model-invoked. **Role:** designer; the user owns intent and approves the design.

Splitting an agreed design into tasks belongs to `writing-plans`; finding the cause of a fault belongs to `principle-fix-root-causes`.

## 1. Size the change

Size decides how much of this procedure runs, so ceremony never costs more than a wrong build.

| Size | Sign | What the design is |
|---|---|---|
| Shown whole | the actual lines fit in one message | the change itself plus why this way |
| Small | one behavior, few files, one sensible shape | a short note covering the points of step 6 |
| Project | new feature, redesign, several modules, or costly to reverse | the full written design |

A request that states everything that matters (a color, a label), or a one-off script whose gaps have obvious defaults, is done directly; say which defaults you chose. If the work turns out to be several independent projects, say so, agree an order and design one at a time. If it grows mid-task, stop and move up a size.

Done when: the size is stated in plain words and the user can override it.

## 2. Look before you ask

Read what the user pointed at and the code it connects to until you can explain how the relevant parts work today and what the change would touch: callers, contracts, data, other writers. Do not ask what the project already answers or reopen what was decided, because each such question spends the user's attention for nothing.

Read [references/external-api-lookup.md](references/external-api-lookup.md) when the design depends on an external library, CLI or API.

Done when: you can list what the change touches, from files you read.

## 3. Say the intent back

Restate in your own words the goal, who it is for and why, in the user's vocabulary. Mark what you filled in as your reading ("I think ..."), never as something they agreed to. Report any constraint, conflict or cheaper path that changes what they asked for; a mere limit or possible extension gets one line and their scope stands.

Ask a question only when its answer would change what gets built and neither request nor project answers it. Ask one at a time, the one that changes most first; until the why is known, ask it open, without example answers that would steer. Otherwise state your call and its reason, and continue. Process choices (where files go, what else to read) are yours.

Done when: goal, user and purpose are written, with assumptions marked, and no open question would change the build.

## 4. Define the experience and the done check

The user is whoever consumes the result: an end user, the colleague calling an API, the next maintainer. When implementation convenience conflicts with their experience, favor the experience. Every feature, option and control must serve the central workflow or be cut; three polished features beat ten rough ones. Include error states and feedback. State goals, non-goals and what would make this a failure even if it technically works, then "done" as a check that can fail.

Done when: a non-author could run or observe the done check, and non-goals are listed.

## 5. Compare shapes

Sketch two or three structurally different ways: types, signatures, module boundaries, or for product work what the person would see. Drop those that work against the purpose or that the existing system rules out. Prefer the shape where each piece of state has one owner, each task has one way to be done and callers need to know least. If a shape needs repeated workarounds, redesign it. The rules for data shape, boundaries and shared state are in `engineering-principles`.

Present them with trade-offs and a recommendation, and let the user pick when the choice is theirs. When only one way is sensible, say why the others do not fit; do not invent filler. Show a text sketch or mockup whenever seeing is easier than reading.

A novel interaction or an architectural choice with no precedent in the codebase deserves two or three competing prototypes compared side by side. A question that running something can answer is settled by running it, not by asking: read [references/prototypes.md](references/prototypes.md) when you build one.

Done when: the chosen shape and each rejected one have a stated reason.

## 6. Write the design

Write it so a capable builder could plan from it without returning to the user:

- intent, goals, non-goals, constraints (exact values copied, not paraphrased)
- approaches considered, the choice and why
- the contract: data shape, invariants, interfaces
- failure modes: bad input, retry, interruption, concurrency
- tests to write first, or the substitute check where no cheap test exists
- what is left to the builder
- for costly-to-reverse decisions (schema, auth, public contract, money, deletion): the way back

Put it where the project keeps design documents, or say where you put it. Record a decision that reverses an earlier recorded one as a new decision record. Commit it only where the project's rules allow commits, and then only that path.

Read [references/records-contracts-criteria.md](references/records-contracts-criteria.md) when a decision may need a record, two sides share a boundary, or the change touches security, data, money or a public interface.

Done when: every bullet that applies has content and no line says "TBD".

## 7. Check and get approval

For a project-sized design, start a subagent in a fresh context as the builder: it reads only the design file and writes to a report file the questions whose wrong guess would change the plan. Without subagents, reread it in that role. Answer from what you know, settle minor ones and mark them as your call, and bring the user only the rest, in one round.

Then get approval of what is written; agreement to an idea does not cover a document they have not seen. Building before that (product code, scaffolding, dependencies) risks the wrong thing. If the user opted out of questions or delegated the decision, proceed on reversible work and list your calls; costly or irreversible choices still wait. Next stage: `writing-plans`, or `test-driven-development` for a change shown whole.

Done when: approval, or the delegation that replaces it, is recorded with the design.

## Gotchas

- A menu of options offered before the user has described the goal replaces their intent with yours.
- A default the user never heard is one they could not reject.
- "They may need more than they asked" is a one-line note, not added scope.
- A working spike is not the product. Keeping its code is a new request through step 6.

## Quick Decision Checklist

- [ ] Size stated, and the depth matches it
- [ ] Code and context read before any question
- [ ] Intent restated, assumptions marked
- [ ] Alternatives compared, or the single option justified
- [ ] Contract, failure modes and first tests written
- [ ] Approval or delegation recorded

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
