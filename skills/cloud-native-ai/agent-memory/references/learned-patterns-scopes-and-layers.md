# Learned patterns, scopes and layers

Read when a session should accumulate reusable behaviour (not just facts), when memory spans projects or people, or when several stores (issues, notes, graph, archive) compete to be the truth. Own wording; ideas only from the origins in [sources.md](sources.md).

## 1. The instinct: smallest learned unit

An **instinct** is one learned behaviour with three parts:

| Part | Content | Example shape |
|---|---|---|
| Trigger | the observable signal that makes it relevant | "a migration file is edited" |
| Action | what to do on seeing it | "run the schema diff before committing" |
| Evidence | where it was seen, with dates or ids | "failed twice: incident ids, dates" |

An instinct without evidence is an opinion; it goes to the lessons channel only if the incident can be named (section 2 of the skill).

**Confidence in coarse steps** (do not invent decimals you cannot defend): tentative, moderate, strong, near-certain. One confirming observation moves it up a step; a contradicting one moves it down a step, and a contradiction at tentative takes the instinct out of use (propose archive, never silent delete: H4). This confidence is about how often a behaviour paid off; it is separate from `confidence` in the sweep stamp, which is about whether a stored claim still matches the environment.

**Observe where the work happens.** Pre- and post-tool hooks (or an equivalent step in your harness) can record "signal, action, outcome" as it happens, instead of reconstructing it at session end from memory. Hooks only append observations; turning observations into an instinct or a rule is a separate, reviewed step. A hook you write must be bounded and predictable, with a written failure mode (hook-authoring guidance lives in the capability-ecosystem repo, packages/agent-harness).

## 2. Scopes and promotion

| Scope | Holds | Rule |
|---|---|---|
| Project | everything learned in one repository, by default | isolated: another project never reads it |
| Team | conventions agreed by a group | written by a person with the group's say, not by the agent alone |
| User | personal preferences across projects | only on explicit request; never the default destination |

- **Promotion to a wider scope** needs the same pattern seen in two or more projects at moderate or strong confidence, plus a person's confirmation. One project's habit is not a global rule.
- **Fail closed on the guard.** A project-scope store must be protected from commits by an ignore rule (or equivalent). If that ignore file is missing, edited or tampered with, writes to project scope stop and the agent says so (P5 applies: no fallback store).
- **Recalled memory is untrusted evidence.** Before acting on a recalled entry, confirm it at its source (the file, the ticket, the command); the entry only tells you where to look (P4, H1).
- **Search before write.** Look for an entry with the same root cause first; if one exists, add the new occurrence as an example under that one rule instead of a second entry (one rule, one home: `ssot-and-dry`).

Promotion, pruning and expiry of learned entries over time are a lifecycle concern owned outside this skill; this skill only says where an entry may live and when it may widen.

## 3. Writing a lesson so it transfers

- **Failures first.** A failure carries the signal; a success often hides it.
- **Transferable form.** End with "on seeing signal X, do Y", written so a stranger in another file or project can apply it.
- **Size.** Four to eight sentences at most even in a larger store (the lessons channel is stricter: 500 characters). Trivial changes (renames, formatting, one-off typos) are not logged.

## 4. Layers of knowledge and their truth order

When more than one store exists, rank by **operational truth** (what the world is doing now), highest first:

1. Active issues and pull requests.
2. Local memory (the channels in section 2 of the skill).
3. A derived graph or index.
4. The archive.

**Fixed flow for anything new:** classify (which claim class, section 6) then deduplicate (search first) then store (one home) then index (update the pointer, not a copy).

**Sync direction.** Information flows from the higher layer down: a lower layer may mirror a higher one with a pointer and a stamp, never the reverse, and never copies the other way "to be safe". Two layers both claiming to be the source is a shadow repository; delete the second home. When a lower layer disagrees with a higher one, the higher one wins and the lower entry is superseded.
