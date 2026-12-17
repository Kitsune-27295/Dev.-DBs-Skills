# Skill-library maintenance invariants

Read when you maintain a library of skills (add, change, retire, rename, review a change request), when deciding whether a request is worth acting on, or when one skill needs to call another. Source: a curated public skill library's own maintenance rules (`CLAUDE.md`, `SCOPE.md`, `.agents/invocation.md`, ADR 0001, `.out-of-scope/*`, `CONTRIBUTING.md`; MIT; see `sources.md`). These are that maintainer's house policy, kept here as a worked, coherent set: adopt a rule when your library has the same problem, not by default. Spec facts stay in `skill-spec-and-authoring-rules.md`; admission of a new skill in `skill-admission-and-baseline-first.md`.

## 1. The bar for a change (observed failure and fit)

A change request stays open only if it clears both parts:

1. **Observed failure:** what was run, what the skill did, what was expected, in a real session. "It would be better if..." does not clear it.
2. **Fits the philosophy:** it is not on the rejected-decision log, not a config option, not a harness-specific branch, not a tweak for one person's workflow (those belong in the user's own instruction file or a fork).

Size is irrelevant (a one-word fix and a rewrite face the same bar). Reactions and +1 comments do not count. An unclear request gets **one round of questions** and a `needs-info` label; no reply in 14 days closes it (the number is that maintainer's taste default). Frozen skills (kept but unmaintained) close every request. For issues written with an agent: one problem per issue, short, repro first, no pasted specs or rewritten `SKILL.md`; and an agent that files its own project's tickets into the library's tracker has the wrong repo.

## 2. Hard versus soft dependency on setup

When skills rely on per-repo configuration seeded by a setup skill (tracker, label names, doc layout), split them:

| Kind | Test | Rule |
|---|---|---|
| **Hard dependency** | Without the mapping the output is wrong, not fuzzy (publishes to a tracker, applies a specific label) | Say once, explicitly: the config "should have been provided; run setup if not" |
| **Soft dependency** | It only sharpens output (glossary vocabulary, ADR awareness) and degrades gracefully | Mention "the project's domain glossary" and "ADRs in the area" in vague prose only; no setup pointer |

This keeps soft skills token-light and stops the setup pointer being pasted where it is not load-bearing.

## 3. Invocation: who may call what

- **Model-invoked** (default): reachable by the model or the user; the description is model-facing and keeps its trigger phrasing. **User-invoked:** reachable only when the human types the name; the description is human-facing, with no trigger list.
- **The test:** could the model usefully reach for this autonomously? Reuse is not the test (reuse is why you extract a skill, not why it is model-invoked).
- A user-invoked skill may call model-invoked skills but **can never reach another user-invoked skill**, not even by naming it to the Skill tool. When a step's precondition is a user-invoked skill (a setup skill), write it as an instruction to the human ("tell the user to run X"), never as a tool call.
- **Operative dependencies** are an explicit instruction to call the Skill tool with the name, not a deep `../other/FILE.md` link and not a bare slash mention left to interpretation; naming the tool raises the hit rate. The tool takes **one skill per call**: a step needing two says "call it twice, for A and for B". Router prose that only names skills for a human to pick from invokes nothing and keeps the plain labels. Shared reference docs live inside the skill that owns them; other skills reach them by calling that skill.
- How a host excludes a skill from the model differs (a frontmatter switch, a metadata policy file); keep every host's switch in sync, so a skill is user-invoked in all of them or none. Whether to state it in a body is a separate pack decision; see `writing-for-agents-pointers-and-pruning.md` (invocation choice).

## 4. Dispatching skills carry a fresh-context line

Every skill that dispatches a subagent says to start it with a **fresh context window**. Some harnesses fork the parent conversation by default, and a fork inherits exactly the context the subagent was meant to escape. Check this line whenever you add or edit a dispatching skill.

## 5. Keep indexes, docs and the router in step

- Skills live in buckets (promoted, rarely used, beta, deprecated). A promoted skill needs an entry in the top-level index and in the plugin manifest's skill list; a non-promoted skill appears in neither. Each bucket index lists every skill with a one-line description and a link.
- A human-facing docs page per promoted skill, re-synced whenever the skill is added, renamed or changes behaviour: template in `docs-page-per-skill-template.md`.
- **Router re-check:** whenever a user-reachable skill is added, renamed, removed or changes where it fits, re-read the router skill and update it. A router that never mentions a new skill, or still routes to a stale one, lies.
- A rename moves its docs file; a removed promoted skill keeps an archived page; a skill moving buckets moves its page.
- House style rules (this maintainer bans em-dashes in all prose and rewrites each sentence by hand, never a blind character substitution) are the library's own; if you adopt such a sweep, run `strict-frontmatter-check.md` afterwards, because that sweep is what broke six skills.

## 6. Rejected-decision log

Keep one short file per rejected concept (what is out of scope, why, prior requests that asked for it), link the list from the scope document, and judge every request against it. Decisions recorded by the reference library, as examples of the shape:

| Rejected | Reason in one line |
|---|---|
| A native question tool (a harness's picker) for interviews | Skills stay harness-neutral; pickers push toward multiple choice, the opposite of an open interview. A per-user preference belongs in the user's instruction file |
| A cap on the number of questions | Plans need three questions or fifty; steering by natural language is the control, and "too many" conflates under-specified plans with low-value questions |
| Guards against subagents recursing into skills | Stopping loops is the harness's job and holds for every skill at once; a prose guard covers one skill, costs tokens per run and depends on obedience. Report runaway nesting to the harness |
| Renaming a skill to dodge a harness built-in | Built-ins keep arriving; use the namespaced invocation; how a harness resolves two same-named skills is the harness's behaviour |
| First-class support for more trackers than the three it can keep correct | Each backend hard-codes a CLI shape and is permanent maintenance; other trackers go through a free-text "other" option |
| A verify mode or verify skill for the setup skill | Setup is prompt-driven: ask it to verify in prose |
| Deferring a reference load in a skill that judges agent-facing writing | The reference defines the yardstick (what a no-op is); loaded lazily, the judgement has none |
| New skills from outside contributors | The set is what the maintainer uses daily; composable behaviour does not get a skill |
| Changes to frozen, unmaintained skills | Keeping them at the promoted bar costs the same for a fraction of the use |

If your pack applies a different decision, record that instead; the value is the log and the habit of checking it, not these verdicts.

## Checklist before merging a library change

- [ ] An observed failure is cited and the request is not on the rejected log.
- [ ] Hard-dependency skills carry the setup line; soft ones do not.
- [ ] No skill calls a user-invoked skill; every operative dependency names the Skill tool, one skill per call.
- [ ] Every dispatching skill has the fresh-context line.
- [ ] Index, plugin manifest, docs page and router all match the change.
- [ ] `strict-frontmatter-check.md` run if any description text changed.
