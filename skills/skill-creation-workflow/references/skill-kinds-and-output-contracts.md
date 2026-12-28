# Skill kinds and output contracts

Read in step 2 and step 3, when you decide what kind of skill you are writing, or when a skill's reply shape keeps varying between runs. Spec facts stay in `skill-spec-and-authoring-rules.md`; invocation and dependency rules in `library-maintenance-invariants.md` (section 3).

## Contents
- 1. Pick the kind before writing
- 2. Sticky-mode skills
- 3. One-shot skills
- 4. Output contract for a report skill
- 5. Evidence gate and deferral marker
- 6. Size budgets

## 1. Pick the kind before writing

| Kind | Test | Consequence |
|---|---|---|
| **Procedure** | A task the agent does, step by step | Numbered steps, each with a "done when" |
| **Sticky mode** | Changes how the agent behaves for the rest of the session | Needs a way to switch off, a persistence rule and, for a guarantee, a hook |
| **One-shot report** | Reads, judges, reports, changes nothing | Needs an output contract and an explicit "changes nothing" line |
| **Reference** | Vocabulary or rules other skills consult | No steps; other skills reach it by calling it, never by a deep link |

Then choose the invocation mode with the test in `library-maintenance-invariants.md` section 3: could the model usefully reach for this on its own? A sticky mode or a report that spends real tokens is usually user-invoked.

## 2. Sticky-mode skills

State, in the body: how it is switched off (name the phrases), whether it lasts for the session or is saved as a default, and the precedence when several sources set it (environment, then user config, then default). If only part of the body applies at a time (levels), keep the levels in a table so a hook can inject only the active row. Advisory text does not survive context compaction; when the mode must hold, put the re-injection in a hook on session start, resume, clear and compact, and on subagent start. Keep the hook fail-open. One-shot skills must never write the mode flag.

## 3. One-shot skills

End the body with one boundary line ("Lists findings, changes no code."). Give an empty-state line so a clean result is not padded. Never print a number you cannot measure; say what is missing and name the skill that can measure it.

## 4. Output contract for a report skill

A template beats prose for shape (spec best practices). Fix these parts, then let the content vary:

1. One opening line that says what was examined.
2. Findings in severity buckets (must fix, should fix, nice to have), **numbered globally** so the user can answer "fix 2 and 5".
3. Each finding in four parts: what it is, the problem, the fix, the cost of skipping it. Include one worked example.
4. A verdict line.
5. A **Not checked:** line listing what was out of reach.
6. An empty-state line and a cap (for example 20 findings) with the overflow stated, not dropped.

## 5. Evidence gate and deferral marker

- **Evidence gate:** "No case, no finding." A finding names the input or path that triggers it; otherwise it is dropped or labelled unproven.
- **Deferral marker:** when a skill tells the agent to cut a corner on purpose, make the cut greppable (`shortcut: <limit>, <when to upgrade>`) and let a sibling skill list the markers. A deferral nobody can find is a bug waiting.

## 6. Size budgets

Spec numbers and the library cap are in the spec reference and the `SKILL.md` shared rules (a byte budget is not a rule). A sticky mode or a one-shot report is paid on every load: keep it as short as you can and measure it by script. Source of the patterns: the `ponytail` skills (MIT), read 2026-12-10 (see `sources.md`).
