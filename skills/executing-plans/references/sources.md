# Sources

| Upstream path | Contributed | Not adopted, and why |
|---|---|---|
| `superpowers/skills/executing-plans/SKILL.md` | Inline execution, ledger, conflict scan, rulings, completion contract, single final review, effect-based grading | Never asking except four cases: widened to include changed requirements and scope. Mandatory commits and test-first: made subject to project rules and a substitute check |
| `superpowers/skills/executing-plans/scripts/` | Vendored: task start and close (see `scripts/UPSTREAM.md`) | Nothing |
| `superpowers/skills/subagent-driven-development/` (SKILL, prompts, references) | Brief and report files, review package, two-verdict review, fix loop, resume, batching | Delegation as the preferred mode: inline is the default. Resuming the same implementer for rounds 1 to 3: a new subagent reads the report instead. Model tiers by name: roles only |
| `superpowers/skills/subagent-driven-development/scripts/` | Vendored: workspace, brief and review package (see `scripts/UPSTREAM.md`) | Nothing |
| `superpowers/skills/using-git-worktrees/SKILL.md` | Detection, native tool first, ignore check, base check, baseline tests | Committing the ignore entry automatically: commits follow project rules |
| `pstack/skills/poteto-mode/playbooks/worktree-cleanup.md` | Audit, deletion gates, list from git, in-use check, other disk reclaimers | Forced removal and dropping untracked scratch without asking: the user decides |
| `pstack/skills/poteto-mode/scripts/worktree-audit.sh` | Vendored (see `scripts/UPSTREAM.md`) | Unasked fetch and product-specific paths |
| `pstack/skills/poteto-mode/playbooks/feature.md` | Throughput checkpoint before implementing | Liberal commits: project rules decide |
| `pstack/skills/poteto-mode/worker.md` | Stop list, covered by the rulings step | Passing other external actions: the authorization list is kept |
| `superpowers/skills/finishing-a-development-branch/SKILL.md` | Worktree path recorded before leaving; scratch never force-added | The rest belongs to `shipping-changes` |

Licence: MIT. `superpowers` copyright 2025 Jesse Vincent; `pstack` copyright 2026 Lauren Tan. Text is rewritten; mechanisms are credited above.
