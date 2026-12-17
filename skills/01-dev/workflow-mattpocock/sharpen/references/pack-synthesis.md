# Pack synthesis for `sharpen`

Pack additions on top of the pstack `sharpen` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Frontier grilling (mattpocock/skills grilling and grill-me, MIT)

When decisions remain open, map them as a design tree and ask one **frontier round** at a time: numbered questions, each with a recommended answer, waiting for answers before opening the branches that depend on them. Never ask the user for a fact the repo already shows.

## Workflow loop spec (mattpocock/skills loop-me, MIT)

When the task is a recurring workflow, the rewritten prompt defines its `Trigger` (event or schedule), any `Checkpoint`, `Push right` (move human checkpoints as late as possible) and the `Brief` it returns.

## Questionnaire for someone else (mattpocock/skills to-questionnaire, MIT)

When an open decision needs knowledge only another person holds, do not interview the user about the subject. Ask them only about the send, in two exchanges: who receives it (role, expertise, relationship) and what they need back (the decisions or facts they cannot settle alone). Then write `to-questionnaire-<slug>.md` in the working folder and report the path. Done when every item from the second answer has a question.

- Sections in order: title; purpose and the decision riding on it; from, to, and how the answers will be used; one paragraph of context; how to answer (deadline, rough effort, and that partial answers and "I don't know" are useful); themed `##` groups of questions; a closing "Anything else?".
- Most important questions first, since an async reader may give one pass. One idea per question, each an `###` heading with a `>` answer stub; add a one-line "why this matters" only where the question could be misread.

## Stress-testing & EARS testable specs (`brainstorming`, `writing-plans`, `kiro-spec-driven`, `egm-draft`, `code-to-prd`)

- **Design-before-code gate:** for ambiguous features, trace existing routes/enums/mocks first (`code-to-prd`), compare alternatives before committing to one shape, and never offer reflexive praise or echo assumptions — lead with concrete failure modes, edge cases, and blind spots (`egm-draft` critique-first stance).
- **EARS testable requirement phrasing (`kiro-spec-driven`):** express ambiguous wishes ("fast", "reliable") as observable triggers: `WHEN <trigger/state> THE SYSTEM SHALL <observable response + threshold>` so every requirement maps 1-to-1 to an automated check.
- **Self-contained step sizing (`writing-plans`):** size each plan step so an engineer with zero prior context knows exact target files, public signatures, verification commands, and expected failure/pass output.
