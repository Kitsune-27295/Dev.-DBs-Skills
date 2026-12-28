# Sources

| Upstream path | Contributed | Not adopted, and why |
|---|---|---|
| upstream/pstack/skills/principle-fix-root-causes/SKILL.md | Definition of root cause, legitimate-state test for guards, fix every instance, cheap always-on signal | Nothing |
| upstream/pstack/skills/principle-attack-the-premise/SKILL.md | Premise written and tested, failure distribution | Nothing |
| upstream/pstack/skills/correct/SKILL.md | Enforcer ladder, prove the check on a real past mistake | Rule table, one commit per class, exception syntax: repository program, beyond one bug. "Twice makes a class" left out: one real break is enough to consider an enforcer |
| upstream/pstack/skills/no-comments/SKILL.md | Encode a do-not-remove constraint as a check | The comment-review agent and its workflow: host-specific |
| upstream/pstack/skills/poteto-mode/playbooks/bug-fix.md | Same-surface reproduction, narrowing hypotheses, revert refuted changes, failing repro first | Mandatory delegation, model ids, control tools, pull request step: host-specific or owned elsewhere |
| upstream/superpowers/skills/systematic-debugging/SKILL.md | Read errors, check changes, boundary evidence, working-example comparison, single hypothesis, escalation at 3 | Absolute wording and rationalization tables |
| upstream/superpowers/skills/systematic-debugging/root-cause-tracing.md | Backward trace, instrumentation, polluter search | Diagrams and session anecdotes |
| upstream/superpowers/skills/systematic-debugging/defense-in-depth.md | Guards at boundaries and destructive operations | "Validate at every layer": conflicts with removing guards for impossible states |
| upstream/superpowers/skills/systematic-debugging/condition-based-waiting.md and condition-based-waiting-example.ts | Condition polling, timeout, justified fixed delay | Project-specific helper code |
| upstream/superpowers/skills/systematic-debugging/find-polluter.sh | One-file-at-a-time search | Carried later as `scripts/find-polluter.sh`, see `scripts/UPSTREAM.md` |
| upstream/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md and scripts/hitl-loop.template.sh (MIT) | Red-capable command before theory, minimising, raising a flake's rate, ranked falsifiable hypotheses, tagged logs, redaction, missing test seam as a finding, checking that a forced failure landed | The script itself, glossary and ADR lookup, fixed hypothesis count (3 to 5), absolute wording |

Licence: MIT for both upstream trees (copyright 2025 and 2026; holders named in each upstream LICENSE). Restated in own words.

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/plankton-code-quality/SKILL.md`: loosened configuration as a disguise.
- `upstream/ecc/skills/click-path-audit/SKILL.md`: actions that undo each other.

## Rule parity with pstack and superpowers (2026-12-28)

MIT. Restated in own words.

- `upstream/pstack/skills/poteto-mode/playbooks/bug-fix.md`
- `upstream/pstack/skills/poteto-mode/playbooks/runtime-forensics.md`
- `upstream/pstack/skills/poteto-mode/playbooks/trace-forensics.md`
- `upstream/pstack/skills/correct/SKILL.md`
- `upstream/pstack/skills/no-comments/SKILL.md`
- `upstream/pstack/skills/principle-attack-the-premise/SKILL.md`
- `upstream/superpowers/skills/systematic-debugging/SKILL.md`
- `upstream/superpowers/skills/systematic-debugging/defense-in-depth.md`
- `upstream/superpowers/skills/systematic-debugging/find-polluter.sh`
- `upstream/superpowers/skills/systematic-debugging/root-cause-tracing.md`
