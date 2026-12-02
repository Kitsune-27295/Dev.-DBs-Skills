# Docs page per skill: authoring template

Read when a library gives each promoted skill a human-facing page (published docs, a wiki), when creating, renaming or re-syncing one, or when reviewing such a page. Source: the maintenance guide of a curated public skill library (`.agents/writing-docs.md`, MIT; see `sources.md`), restated in original words. For splitting documentation by reader need (tutorial, how-to, reference, explanation) use `diataxis-documentation-architecture`; this file is only the one-page-per-skill pattern. The site-specific rules are marked **(site)**.

## Purpose

The page is **not** the skill and not a copy of `SKILL.md`. Most skills in such a library are user-invoked, so the human is the index that has to remember each one exists. That memory is cognitive load; the page relieves it by orienting one reader around one skill: what it is, when to reach for it, where it sits. Together the pages act as a distributed router, each page a node.

## When to create or re-sync

- A promoted skill is added, renamed or changes behaviour: create or re-sync its page. Non-promoted skills (rarely used, beta, deprecated) get none.
- Rename: the file moves too (the published address tracks the name). A skill moving between buckets moves its page to the matching folder.
- Removed promoted skill: keep the page, open it with an "Archived" notice naming the version removed and any replacement, so the address keeps resolving.

## Section order (keep it; delete what a skill does not need)

| Section | Content | Bar |
|---|---|---|
| **What it does** | One or two paragraphs: the one-sentence job, then the **defining constraint**: the single fact that makes the skill differ from the obvious default (for a spec writer: it does not interview again, it synthesises what is known) | Plain declarative sentence, never a labelled aside ("The key thing:"). The most valuable line on the page; never omit |
| **When to reach for it** | (1) Invocation mode: you type it, or the agent fires it. (2) Trigger boundary: "reach for this when...", plus the sibling to use instead when confusable | A table or list for any branch, not a paragraph |
| **Prerequisites** | Only if real: a workspace it writes into, prior setup it needs, repo tooling | Omit the heading when none |
| **Middle (free-form)** | One to three short sections in the skill's own vocabulary (the loop, the artifact, the fork, the anti-pattern it kills) | Must surface the **leading word** (the term the reader will later think with, such as "tight feedback loop" or "deep module") |
| **Common questions** | Questions readers really ask, each in bold with the answer under it; no sub-headings | Observed beats invented; ordered by frequency; the count is honest to the evidence (a well-discussed skill earns six, an obscure one one or two or none); say the unflattering thing where it is true |
| **It's working if** | A few bullets of what the reader sees when the skill does its job | Each checkable without opening `SKILL.md` (a signal in their own work or trace); a compliance check on the skill's internals fails the bar |
| **Where it fits** | Always present: the role (chain step, run-once setup, periodic maintenance, standalone), the one or two neighbours each with a because-clause, a link to the router skill's page | A standalone's map may be one honest sentence |

Where to hunt for real questions: the maintainer's notes or wiki of audience confusion if one exists, the library's issue tracker searched by skill name (a question filed twice is owed an answer), and the changelog (anything renamed, moved or changed generates "where did it go?").

## Conventions

- Explain **why**, never the process: do not reproduce `SKILL.md` steps or template dumps.
- Use the skill's leading words so page and skill speak one language; use the house glossary's term where one exists and link only its first use, never inside a heading, a code span or an existing link.
- **Branches go in a table or list**, never a paragraph: the reader is scanning for the one matching row.
- **Never name the author** or quote them; state the substance as a plain claim about the skill. Quoting an anonymous user ("one user reported...") stays fine as evidence from the field.
- **(site)** No H1 (the title comes from the slug). Every link absolute (repo-relative links break once published). No install commands: the site renders the install widget itself, and a hand-written copy goes stale beside it.
- Keep the page itself low-load: spare headings and restated links are what it argues against.

## Done when

- The page exists at the matching path and no stale page survives a rename or bucket move.
- What it does states the defining constraint as plain prose; When to reach for it states invocation mode and trigger boundary; Where it fits names the role and links the router.
- A prerequisite is stated where one exists and absent where none does; the middle surfaces the leading word.
- Every multi-way branch is a table or list; sections appear in template order.
- The question hunt ran and Common questions is sized to what it found; every It's-working-if bullet is checkable from outside `SKILL.md`.
- Names no author; every link resolves.
