# Sources

| Upstream path | Contributed | Not adopted, and why |
|---|---|---|
| `superpowers/skills/executing-plans/SKILL.md` | Inline execution, ledger, conflict scan, rulings, completion contract, single final review, effect-based grading | Never asking except four cases: widened to include changed requirements and scope. Mandatory commits and test-first: made subject to project rules and a substitute check |
| `superpowers/skills/executing-plans/scripts/` | Recording the base per task and logging the result only on success | The scripts: the format here adds none and they assume an upstream directory layout |
| `superpowers/skills/subagent-driven-development/` (SKILL, prompts, references) | Brief and report files, review package, two-verdict review, fix loop, resume, batching | Delegation as the preferred mode: inline is the default. Resuming the same implementer for rounds 1 to 3: a new subagent reads the report instead. Model tiers by name: roles only |
| `superpowers/skills/subagent-driven-development/scripts/` | What a brief and a review package contain | The scripts, same reason |
| `superpowers/skills/using-git-worktrees/SKILL.md` | Detection, native tool first, ignore check, base check, baseline tests | Committing the ignore entry automatically: commits follow project rules |
| `pstack/skills/poteto-mode/playbooks/worktree-cleanup.md` | Deletion gates, list from git, in-use check | Simulator and editor cache reclaim, audit script: platform and tool specific |

Licence: MIT. `superpowers` copyright 2025 Jesse Vincent; `pstack` copyright 2026 Lauren Tan. Text is rewritten; mechanisms are credited above.
