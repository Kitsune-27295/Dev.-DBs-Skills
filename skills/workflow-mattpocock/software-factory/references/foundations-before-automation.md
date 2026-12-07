# Foundations before automation

Read when the user wants to switch on a trigger, task or loop in a factory, when a team asks where to put effort first, or when an agent keeps repeating the same mistake. This page is the ordering rule; the mechanics it points to have their owners.

## Contents
- The trust pyramid, as an order of effort
- The correction ladder
- Agents copy the codebase
- Foundations before automation
- Review by verification artifacts
- Caveats

## The trust pyramid, as an order of effort

Spend effort from the bottom up; the layer below makes the one above cheaper and safer.

1. **Deterministic code layers:** API design, architecture and module boundaries, types, compilers, lint, tests. Fast, repeatable, run on every change.
2. **Verification:** running the real thing and showing the result (runtime checks, scenario runs, contract tests). Slower, costs tokens.
3. **Prose:** rules, skills, `AGENTS.md`. Advisory, cheapest to write, weakest to rely on.

Prose is a guide, never the proof. Guides and sensors, and which to prefer: `context-and-harness-engineering` (`references/harness-guides-sensors-and-steering.md`). What belongs in a rule file at all: `agent-rules-authoring`.

## The correction ladder

When a human corrects an agent, take the highest rung that works, and stop there:

1. **Remove the class by design:** make the wrong thing impossible (a type, a narrower API, a banned import enforced by a dependency check, a directory layout that carries the context).
2. **Add a deterministic check:** a lint rule, structural test or ratchet that fails the change. Its message must name the root-cause fix ("use X instead", with the reason), not only the symptom, because the agent reads the message and acts on it. A count ratchet that only goes down suits a pattern that cannot be banned yet.
3. **Prose last:** a rule or skill line, only when nothing above can express it. Say in one line why a check was not possible.

A correction that ends as prose alone is a debt marker, not a fix. The agent also reaches for comments and Markdown to justify skipping the right thing: a justification written in place of a fix is a smell to turn into a check, not to accept.

## Agents copy the codebase

An agent treats what it finds as the established pattern. A workaround, an anti-pattern or a piece of debt that stays in the tree is reproduced in the next change, and the next run copies the copy. Keep the code the agent reads close to what you want written, and remove or fence a bad pattern before pointing a factory at that area. Plausible and widely reported, not measured here.

## Foundations before automation

Every trigger is an accelerator (see _Start slow_ in `SKILL.md`). Automating a loop whose output is slop multiplies the slop and the tokens spent re-reviewing and re-fixing it. Order of work:

1. Make the checks (pyramid layers 1 and 2) trustworthy for the area: they fail on a seeded defect, and a green run means something.
2. Fix or fence the patterns agents would copy.
3. Only then add the trigger, throttled, with human review on every PR.

If a task keeps producing the same defect, stop opening the throttle and climb the correction ladder first.

## Review by verification artifacts

As checks earn trust, a reviewer's time moves from reading every line to reading evidence: a screenshot or short recording of the changed behavior, a diagram or state chart of the flow, the check output, a shared vocabulary of user-visible features so "done" is described the same way each time. Evidence is attached by the run, and a human can still open the diff.

## Caveats

- The numbers in the source talk (about 11,000 PRs in a month, a revert rate near 0.5%, 70% of tokens on verification) are self-reported by an employee of the vendor, and the 70% is a quoted tweet. None is independently verified; do not cite them as evidence.
- A revert rate misses every defect nobody reverted; it is a weak proxy for quality.
- Skipping deep human review or auto-merging is not for code that guards tenant isolation, money or secrets: keep a human reading the diff there, behind permissions and hooks.
- Banning comments (the talk bans about 99%) is a team choice, not a rule. Comments that say why (a constraint, an invariant, a trade-off, a decision link) stay; the rule for them belongs to the project's coding standard.
- TLA+ and Lean for some flows, and property-based UI tests, are experimental in the talk ("not a silver bullet"); not adopted here.
- The talk is one team's practice on one vendor's models and a large product; results depend on the model and the codebase.
