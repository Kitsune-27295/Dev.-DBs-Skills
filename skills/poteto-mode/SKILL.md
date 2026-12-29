---
name: poteto-mode
description: "Use before taking on a whole multi-step job, working on alone without check-ins, or explaining how or why existing code works. Covers the next stage, autonomy, run state, reply shape. Not for trivial edits."
---

# Poteto mode

One idea: pick the stage the work is in, finish it against a check that can fail, and report only what the evidence shows.

> **Kind:** procedure, model-invoked. **Role:** coordinator; it routes to the other skills and owns the result, including delegated work.

## 1. Frame the request

If you were started as a helper for one specific task, do it from your brief and do not restart this routing.

State the goal, the smallest change that meets it, and what "done" is as a check that can fail (tests green, the reproduction passes, every listed item closed). If the request reads two ways with different results, say which reading you took, or ask when a wrong one is costly. If a simpler way exists or the request looks mistaken, say so before building. Asked whether to do something, answer with your judgment; "no" and "this does not earn its place" are valid answers.

Done when: the goal, scope and done check are written, in one line each for small work.

## 2. Choose the next stage

Load the skill for the stage you are in, not all of them. Process skills come before domain or implementation skills, because they set the approach. Check this table before exploring or asking: the matching skill says how to do both. Read [references/using-skills.md](references/using-skills.md) when a conversation or multi-step job starts, a skill is requested or doubtful, or the host lacks a tool a skill names.

| Skill | Use when |
|---|---|
| `designing-changes` | a feature or behavior change has no agreed design |
| `writing-plans` | an agreed design has to become tasks |
| `executing-plans` | a written plan is ready to implement |
| `delegating-work` | work goes to a subagent, or several run in parallel |
| `principle-fix-root-causes` | a bug, test failure or odd behavior appears |
| `test-driven-development` | code for a behavior change or fix is about to be written |
| `verifying-work` | you are about to say done, fixed, passing or faster |
| `reviewing-changes` | a diff or design needs review, or comments arrived |
| `shipping-changes` | finished work needs a pull request, CI follow-up or integration |
| `engineering-principles` | restructuring, or choosing data types, boundaries or shared state |
| `principle-migrate-callers-then-delete-legacy-apis` | an API, format or rule with callers is replaced |
| `technical-writing` | writing prose for people |
| `skill-creation-workflow` | creating, changing or judging a skill |
| `agent-rules-authoring` | writing instruction or rule files for agents |
| `ai-evals` | measuring the quality of a model-backed app or agent |
| `formal-verification` | a race, invariant or rarely tested property needs checking beyond tests |
| `session-diagnosis` | a past or running agent session went wrong and needs explaining |

Questions about code need no other stage: how it works, why it is that way, or teaching it to someone. Read [references/understanding-code.md](references/understanding-code.md) for those; they are read-only.

When no stage fits a large or cross-cutting task, design the phases yourself before any code: see [references/long-runs.md](references/long-runs.md). Large, cross-cutting or unattended work gets that design even when a stage fits; the stages then run inside its phases.

Read [references/outside-research.md](references/outside-research.md) when the answer depends on sources outside the project.

Read [references/helping-with-skills.md](references/helping-with-skills.md) when the user asks how to use the skills, which one fits, how to word a request or why a run went wrong. A message that asks for work is not that question: do the work.

Done when: the stage is named and its skill loaded, or the reason none applies is stated.

## 3. Decide what to do without asking

The project's and the user's gates come first. Commit only where the project's rules allow it. Push, publish, merge, deploy, messages, spending money, access or permission changes, destructive migrations and anything else destructive or irreversible need authorization; until then prepare a draft or dry run and state the action, its consequence and the decision needed.

Inside those gates, proceed on reversible work and show the result, rather than asking "should I do this?": a wrong reversible choice costs less than a stalled run. A question that running code can answer gets a throwaway prototype, not a question to the user. Product direction and preferences that no experiment settles stay with the user.

"Keep going", "do not stop" and similar mean continue without check-ins. They do not widen the gates. "I'm going to bed", "I'm stepping away" and "run until done" mean the same.

Done when: every action taken is inside the gates, and every pending one is listed with its consequence.

## 4. Keep state outside your head

Put multi-step work in the task list, one item per verifiable unit, and check each unit before starting the next. Work unattended, long or multi-phase also keeps a decision log and a resume note. Read [references/long-runs.md](references/long-runs.md) when a run is unattended, spans sessions, is being paused, or is picked up from an earlier one.

Delegation is inline by default. A subagent starts in a fresh context with a brief that opens with the goal and a report file; give a retry or follow-up to a new one. Read the diff and artifacts yourself, since a report is a claim and not proof.

Read [references/delegation-and-workspaces.md](references/delegation-and-workspaces.md) before starting helpers, or when a host's worktree or sandbox controls get in the way.

Read [references/handoff-note.md](references/handoff-note.md) when writing a note for another session or agent to continue from.

Read [references/phase-boundaries.md](references/phase-boundaries.md) when a phase ends and you must choose whether to keep, clear, hand off or compress the context, or when the user did not follow your last message.

Done when: someone with only the task list and the written notes could continue the work.

## 5. Hold the premise to account

After 2 failed fixes, write down the assumption they share and test it directly. After 3, stop and escalate with what was tried and what is known. A review loop runs at most 5 rounds. Never relax the done check to declare success.

Done when: the done check passes unchanged, or the dead end is reported with its evidence.

## 6. Reply so it can be acted on

Open the final report with the goal, then what changed for the user, in their language, in short plain sentences. When a principle changed a decision, name it and the specific choice it changed, citing only one whose skill you read this session. Give each claim its evidence or a label: measured, inferred or guess. Run the checks you can run instead of asking the user to run them. Report status as verified, partially verified, unverified or blocked, and list what was not done.

For every call that waits on the user, make it decidable from the reply alone: the question, your pick, what it changes for them, the evidence, the risk, and what cannot be undone. A link adds depth but never replaces the item.

A non-blocking problem noticed on the way is noted and handled in a later round, not a reason to stop.

Read [references/catch-up.md](references/catch-up.md) when the user asks what changed, to be caught up, or for a catch-up video.

Done when: a reader who saw only the reply knows the outcome and can make each pending decision.

## Gotchas

- Exploring first and picking the skill afterwards: the skill says how to explore.
- Read a skill in full before applying it.
- A remembered skill may be stale; read it again when its stage starts.
- Loading every skill at once crowds out the work. Load by stage.
- A green report from a subagent or from a previous session is not proof on the real artifact.
- Trivial edits skip this: make the edit and check it.

## Quick Decision Checklist

- [ ] Goal and a done check that can fail are stated
- [ ] The stage skill is loaded
- [ ] Nothing outside the authorization gates was done
- [ ] Each unit was checked before the next
- [ ] The reply separates proven, inferred and pending

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
