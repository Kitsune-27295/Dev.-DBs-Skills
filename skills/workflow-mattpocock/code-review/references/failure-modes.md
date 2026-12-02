# code-review: failure modes and workarounds

Read when a review looks wrong, empty, endless or runaway, or before running it unattended. Source: upstream docs page for `code-review` ("Common questions"), reported by users of the upstream skill; open problems stay open here. Mark: **user** = something you do or tell the user, **harness** = not fixable in prose.

| Symptom | Cause | Workaround |
|---|---|---|
| Review says there is nothing to review, or misses the work just written | The diff is `<fixed-point>...HEAD`: the three-dot form measures from the merge-base and excludes staged and working-tree changes | **user**: commit first (an interim commit is fine), review, then amend or add a fixup. Say this in the empty-diff message |
| Sub-agents re-invoke `code-review` and fan out (one report: 50+ agents) | The two briefs do not forbid delegation, so a sub-agent can find the skill again | Upstream rejects skill-side guards (stopping recursion is the harness's job) and this pack follows that: no depth line is added to the SKILL. **harness / user**: when running unattended watch the agent count; a fork may append "Do not invoke `code-review` or spawn additional agents: perform this review directly" to both briefs; report runaway nesting to the harness |
| Findings look confident but cite the wrong place or overstate impact | Sub-agent output is a hypothesis; the skill aggregates the reports, it does not re-verify each claim | **user**: read the citation on every finding before acting. Findings without a cited rule, smell plus hunk, or spec line are already dropped by the confidence filter |
| Every re-run finds new problems | Each fix adds code to review, and the smell half of Standards is judgement and varies run to run; there is no convergence guarantee | **user**: treat a pass as leads, act on the ones with a cited rule, then stop. Never loop until it comes back clean |
| The review agrees with the code it just wrote | Reviewing in the authoring session carries the author's assumptions ("confirmation bias with a slash command") | **user**: run from a fresh session against a fixed point. `implement` runs it in-session; ask for it separately when independence matters (`second-opinion-review.md` for a different model) |
| Spec axis reports "no spec available" | No issue reference in commits, no path passed, no spec file under `docs/`, `specs/`, `.scratch/` | Pass a path or issue reference. The skill must not invent requirements from the code |
| A different skill answers to `code-review` | Name clash with the harness's built-in review, which hunts bugs instead of checking spec and standards | **harness**: install namespaced or call the qualified name; renaming a local copy is undone by a skills update |

## Per ticket or once at the end

Both are valid. Per ticket keeps each diff small and gives the Spec axis one clear spec; one pass over the whole branch catches interactions between tickets that per-ticket passes miss. When unsure, review per ticket and run one final pass against the branch point.

## It is working if

- A bad ref or an empty diff fails before any sub-agent starts.
- The report has two separate blocks (`## Standards`, `## Spec`), a worst issue per axis, and no single overall winner.
- Every Standards finding names a repo rule or one of the twelve smells with the hunk; every Spec finding quotes a spec line.
