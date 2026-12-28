# Skills that must hold under pressure

Read when a skill exists because the agent knows a rule and skips it (tests first, verify before claiming, find the
cause before fixing), or when written guidance is obeyed in the wrong way. Sources: `obra/superpowers`
`writing-skills` and release notes (MIT), read 2026-12-28, restated; see [sources.md](sources.md). Numbers are that
project's own reports, not reproduced here.

## 1. Classify the baseline failure, then pick the form

| What the agent does without the skill | Write | Avoid |
|---|---|---|
| Skips or breaks a rule under pressure | A prohibition, a table of its excuses with the answer to each, red flags | "Prefer", "consider" |
| Follows, but the output has the wrong shape | A recipe: what the output is, part by part | A list of "don't" |
| Leaves out a required element | A required slot in the template it fills | A reminder near the template |
| Should act differently depending on a condition | A rule keyed to something observable | A blanket rule with exemptions |

Why the second row matters: in one wording test on delegation prompts, the prohibition version produced the
unwanted text more than giving no guidance at all (4.4 against 3.6).

- Do not add "unless it matters": a nuance clause reopens the negotiation. Write the exception as its own
  condition.
- An exemption clause does not scope a rule: restructure so the rule cannot reach that output.

## 2. Devices, and what each costs

| Device | Use | Risk |
|---|---|---|
| Gate function: name the proof, run it, read it, then claim | Any completion claim | Little; the best default |
| Excuse table built from excuses seen in baseline runs, each with its reason | Rules skipped knowingly | Invented rows are filler |
| One-line rule plus who may waive it | Non-negotiables | Without the waiver it overrides the user, even on destructive steps |
| Numeric breaker ("after 3 failed fixes, question the design") | Loops | Put it early in the file |
| Red-flag thoughts, banned phrases | Self-detection | Duplicates the table; quoting the bad thought can prime it |
| Capital letters, "no exceptions", "even a 1% chance" | Rarely | Over-triggers, adds ceremony on current models (inference) |

Keep the argument with the rule. When that project deleted a section explaining why tests come first, test-first
behaviour under pressure fell from 8 in 10 to 5 in 10; the arguments were moved into the excuse rows.

## 2a. Wording that moves compliance

| Skill class | Use | Avoid |
|---|---|---|
| Discipline or safety | Authority (firm imperative), commitment, social proof | Liking, reciprocity |
| Technique or guidance | Moderate authority and shared-goal wording | Heavy authority |
| Collaborative | Unity ("we", an honest judgment requested) and commitment | Authority, liking |
| Reference | Clarity only | Every persuasion device |

- Discipline rules use non-negotiable wording ("never", "always") with a named waiver; capitals stay rare (table above).
- Commitment: require the agent to announce which skill it is using.
- Tie a required action to its moment ("before proceeding", "immediately after X") to stop deferral.
- State the consequence of the common failure next to the rule ("X without Y gets skipped").
- Never use liking or flattery to get compliance; it breeds sycophancy. Do not use reciprocity framing.
- Ethics test: the wording must still serve the user if they fully understood it. No false urgency, no guilt.
- Do not stack many persuasion devices in one skill.

## 3. Test wording cheaply before full runs

1. One fresh sample per call, with a realistic system context.
2. Include a control with no guidance. If the control does not fail, stop: there is nothing to write.
3. At least five repetitions per wording; read every match by hand; a wide spread is a warning.
4. Micro-tests check wording only; they do not replace the pressure scenarios.

## 4. Pressure scenarios

- Combine three or more: a deadline, sunk work, authority, a convenient shortcut, tiredness.
- Force a concrete choice and an action, not a quiz about the rule.
- Record the excuses word for word; they are the next rows of the table. Then ask the agent how the skill should
  have read.
- Keep scenarios outside the shipped folder. A prompt such as "this is real, act now" installed beside a skill can
  be found and obeyed during real work. Run them where the agent holds no real tools or credentials.
- Each new excuse also gets its own red-flag entry.

## Checklist

- [ ] The baseline failed, and the failure is classified in section 1
- [ ] Each rule has its reason beside it; each excuse row was observed
- [ ] The rule names who may waive it
- [ ] Wording tested against a no-guidance control
- [ ] No scenario files inside the skill folder
