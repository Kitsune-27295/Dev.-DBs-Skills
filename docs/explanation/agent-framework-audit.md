# Audit: the skill frameworks of superpowers and pstack

Date: 2026-12-28. Scope: all 15 skills of [`upstream/superpowers/`](../../upstream/superpowers/README.md) and all 60
of [`upstream/pstack/`](../../upstream/pstack/README.md), read by six read-only subagents and consolidated. What was
adopted lives in the `skill-creation-workflow` skill
([frameworks](../../skills/skill-creation-workflow/references/skill-frameworks.md),
[discipline](../../skills/skill-creation-workflow/references/discipline-skills.md)); this page keeps the per-skill
findings. It describes those commits and is not kept in step with later upstream changes.

## Conclusions

- **Two different shapes.** superpowers is a fixed pipeline with discipline skills, forced in by a session-start
  router. pstack is a user-invoked mode that routes to playbooks and cites small principle skills.
- **Strongest ideas:** named handoff artifacts, a ledger to resume from, closed return statuses, capped review loops,
  rulings instead of stalls, the form of guidance matched to the failure, evals the candidate cannot detect.
- **Recurring weaknesses:** high dispatch cost, host lock-in (Cursor tools and model ids in pstack), rules stated
  twice that drift, and per-task proof that rests on the implementer's own report.

## superpowers (15)

| Skill | Role in the flow | Notable device | Weakness found |
|---|---|---|---|
| using-superpowers | Session-start router | Skills before any reply; user instructions outrank | Very strong wording; over-triggers |
| brainstorming | Design, human approval | Hard gate; a fresh "builder" reads the design and asks what is missing | Quick path contradicts "nothing without approval" |
| writing-plans | Plan | Header names the next skill and source; consumes/produces per task | No commit step, so a new worktree may lack the plan |
| executing-plans | Inline execution | A script writes "done" only when the test command exits 0 | Accepts any command |
| subagent-driven-development | Delegated execution | Ledger, four statuses, five fix rounds, rulings | Up to 12 dispatches per task; a stale model rule |
| dispatching-parallel-agents | Fan-out | Scope, goal, constraints, expected output | No isolation or ledger |
| using-git-worktrees | Isolation | Detects existing isolation; asks consent | May commit on main before branching |
| finishing-a-development-branch | Close | Fixed option menu; typed confirmation to discard | No slot for residual findings |
| requesting-code-review | Review | Reviewer must list what it declined to judge | |
| receiving-code-review | Review response | Restate, verify, then implement | Description summarises the process |
| test-driven-development | Discipline | Iron law, excuse table, delete and restart | Not proportional for trivial edits |
| systematic-debugging | Discipline | Phase gates; stop after three failed fixes | |
| verification-before-completion | Discipline | Claim and required evidence table; smallest file | |
| writing-skills | Authoring | Test first; form matched to failure; wording micro-tests | One reference looks copied from vendor documentation |
| diagnosing-superpowers | Forensics | A finding without `path:line` is dropped | |

## pstack (60)

### Orchestration (11)

| Skill | Role | Notable device or flaw |
|---|---|---|
| poteto-mode | Mode and router to 22 playbooks | Playbook steps copied to the task list; `worker.md` carries rules to workers |
| arena | Compare candidates | Judge from another vendor; rubric hidden |
| swarm | Parallel coverage | A gap is not a pass |
| interrogate | Adversarial review | A finding needs a command that reproduces it |
| how | Explain code | Delegate is read-only; names no model |
| why | Rationale from history | Marks inference; no output template |
| figure-it-out | Fallback when no playbook fits | Falsifiable predicate; three verdicts |
| architect | Shape before code | No gate of its own |
| blast-radius | Impact of a change | Evidence ladder; unproven stays "unproven" |
| show-me-your-work | Audit trail for long runs | Log checked against the transcript |
| recall | Restore context | Cheap parallel miners |

### Authoring and maintenance (13)

| Skill | Produces | Notable device or flaw |
|---|---|---|
| automate-me | A personal mode from transcripts | Update mode mines only since the last edit; verified by impression only |
| setup-pstack | Model per role in one file | Writes only detected model ids |
| poteto-help | An answer and a suggested prompt | Guide pages are not in the mirror |
| reflect | Lessons proposed for approval | Six-month usefulness filter |
| correct | Checks for repeated mistakes | Each check must fail on a real past mistake |
| no-prose | Less prose, more enforcement | Blinded ablation before pruning |
| no-comments | A comment cleanup audit | Parent audits the subagent's diff |
| unslop | Cleaner prose | Numbered rules other skills can cite |
| technical-writing | Docs and messages | Counts must come with their command |
| create-verification-skill | A skill that drives the app | Run end to end before delivery; list unproven steps |
| maintain-verification-skill | An updated verify skill | One reader per feature, then a live pass |
| create-formal-verification-skill | A formal check skill | Break the code on purpose; it must be caught |
| maintain-formal-verification-skill | An updated proof | Look for moved code and new writers; break it again |

### Principles (24)

Each is 9 to 21 lines: a trigger in the description, one rule, up to six bullets. All are manual-only upstream.

| Principle (`principle-` omitted) | Note |
|---|---|
| attack-the-premise | Numeric trigger: two failed fixes on one premise |
| boundary-discipline | Two yes/no tests |
| build-the-lever | "No script means it was not applied": observable proof |
| encode-lessons-in-structure | The main rule lives only in the description |
| exhaust-the-design-space | Body is one rider line |
| experience-first | Says which principle governs when they meet |
| explain-the-number | Hands the procedure to benchmark-checklist |
| fix-root-causes | Separates legitimate states from impossible ones |
| foundational-thinking | Mixes three topics |
| guard-the-context-window | A key rule is only in the description |
| laziness-protocol | Same |
| make-operations-idempotent | "Runs twice? crashed at any point?" |
| migrate-callers-then-delete-legacy-apis | States when it applies |
| minimize-reader-load | A thirty-second reading test |
| model-the-domain | Counter-rule and a "you skipped this" sign |
| never-block-on-the-human | Reversible against irreversible |
| outcome-oriented-execution | Fences when breakage is allowed |
| prove-it-works | Names proxies that do not count |
| redesign-from-first-principles | Trigger fits almost any change |
| separate-before-serializing-shared-state | Gives a counterexample |
| sequence-verifiable-units | Delivery order proves itself |
| subtract-before-you-add | Overlaps laziness-protocol |
| test-behavior-not-implementation | Falsifiable keep or delete test |
| type-system-discipline | Points to the language skill |

### Others (12)

| Skill | Shape | Note |
|---|---|---|
| bro | One line | The whole skill is one prompt |
| in-your-own-words | One line | Checks goal alignment |
| reframe | Four steps | Cut what cannot be confirmed |
| sharpen | Four questions | Asks for evidence beyond author and agent |
| teach | Orchestrates how and why | Calls manual-only skills; host effect unverified |
| tdd | Gate and steps | Skip conditions stated |
| typescript-best-practices | Table and on-demand patterns | Path scope combined with manual-only |
| benchmark-checklist | Seven questions | Reduced mode names the checks that stay |
| statechart | CLI wrapper with golden outputs | A view cannot hide failures; heavy to maintain |
| ketchup | Read-only summary | Reply budget |
| ketchup-video | Delta on ketchup | Names its one exception |
| make-bot-ui | Host-specific runbook | Unsafe: binds `0.0.0.0` without page authentication and pipes `curl` to `sudo sh` |

## Not read

superpowers: part of `tests/`, some design documents, the external eval repository. pstack: most script sources, and
guide pages that its help skill links but the mirror does not contain. Nothing from either framework was executed.
