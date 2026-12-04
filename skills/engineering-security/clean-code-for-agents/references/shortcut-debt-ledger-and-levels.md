# Shortcut debt ledger, pushback levels and the never-cut list

Last verified 2026-12-02. Synthesis of ideas from a public MIT-licensed "lazy senior developer" skill set (attribution in [sources.md](sources.md)); restated in this skill's own words. It adds five things `SKILL.md` does not say: a marker for deliberate shortcuts, a read-only ledger of them, how hard to push back on scope, what simplicity must never remove, and a closing note. Everything else (build only for a real caller, KISS ordering, duplication triage) stays in `SKILL.md`.

## 1. Mark a deliberate shortcut

When you knowingly take the simpler path and you can name where it stops working, leave one comment at the spot:

```
shortcut: <the limit it has>, <the trigger to upgrade>
```

Examples (any comment prefix the language uses): `shortcut: single process, move to a shared store when a second instance runs`; `shortcut: full scan, add an index past ~10k rows`.

Rules:

- Both halves are required. A limit with no trigger rots silently; a trigger with no limit cannot be checked. Name a number, an event or a dependency, not "later".
- Only for a decision you can state. An unexamined hack is not a shortcut; fix it or report it.
- One line, no essay. The why goes in the PR or a decision record, not in a comment block.
- A marked shortcut is a decision, not a defect. A reviewer leaves it alone unless the real load or usage already crosses the stated limit.
- Marking is not permission to skip the part of the work the task needs (section 4).

## 2. Debt ledger: read-only procedure

Use when asked "what did we defer", "list the shortcuts", or before a release or planning pass. It reports; it changes nothing and edits no file unless the user asks for the ledger to be saved.

1. **Harvest.** Search the tree for the marker as a comment, so prose that merely mentions the word is not matched. Skip version-control metadata and everything the ignore files exclude (dependencies, build output, caches). Accept a user-named marker word (for example `TODO`) instead. Example: `git grep --no-index --exclude-standard -nE '(#|//|/[*]) ?shortcut:'`.
2. **Group.** One row per hit, grouped by file. Drop hits that are not a deferral (a keyboard shortcut, a comment about the convention itself).
3. **Parse.** Pull the limit and the trigger straight from the comment. Optionally add an owner per row with a blame lookup on that line.
4. **Rank.** Order rows so the likeliest-to-bite come first: limit already reached or close (check real load or data size where visible), then rows with no trigger, then the rest. Tag a row `no-trigger` when the comment names no upgrade condition.
5. **Report.** One line per row: `<file>:<line>, what was simplified. limit: <...>. upgrade: <...>.` End with `<N> markers, <M> with no trigger.` or, if none, `No shortcut debt.`

Boundary: this lists deliberate deferrals. Finding code that can be deleted, with consumer evidence, is `clean-code-for-agents`; ranking by business value is a planning task, not this one.

## 3. Pushback levels (how hard to challenge scope)

State the level in one word if the user did not choose it; default is `full`.

| Level | Behavior |
|---|---|
| **lite** | Build what was asked. If a clearly smaller option exists, name it in one line and let the user pick. |
| **full** (default) | Apply `SKILL.md` sections 1 to 3 unprompted: do not build the unrequested; take the first construct that fully works. Mention what you left out in one line. |
| **ultra** | Also question the request itself: before building, push back on any part the stated need does not justify, and propose the smaller version first. |

Levels change how much you challenge the *request*. They never change the never-cut list or the rule in section 4. A vague "build me X" gets the smallest version that does the core job, whatever the level.

## 4. Lazy about the solution, never about the change

Minimal code does not mean a partial change.

- Before editing, list everything the change must reach: callers, tests, fixtures, config, exports, docs that quote the behavior. Finish all of it.
- Fixing a bug: look at every caller of the function you touch, then fix the root cause once in the shared code, not a symptom in one caller.
- Moving or merging code keeps its validation and error handling intact.
- Of two options of equal size, take the one correct on edge cases (empty, zero, last item, time zones).
- A short diff that needs decoding is not short. Clarity counts toward size.
- New non-trivial logic (a branch, a loop, a parser, money, security) leaves one small test or an assertion-style self-check; trivial edits need none (test design: `tdd`).
- Check what the change could break for users before calling it done: data it would destroy or expose, callers that would stop working. That is scope. Extra features are not.

## 5. Never cut for simplicity

Simplicity applies to features, flexibility and structure, never to these:

- validation at trust boundaries (rules: `never-trust-the-client`, `validator-input-parser`);
- error handling that prevents data loss or silent corruption (`error-handling-problem-details`);
- security controls (`security-audit` for the review);
- accessibility;
- calibration that real hardware, sensors or external systems need;
- anything the user explicitly asked for, including options that look unnecessary to you (raise the doubt in one line, then do it).

If a simplification would touch one of these, stop and keep the control; note the trade-off in the closing line.

## 6. Closing line

End a coding reply with one or two lines: what you chose not to build or did not check, and any risk the reader must know. Example: `Skipped: retry logic, no caller needs it. Not run: the integration suite (needs a database).` This keeps the minimal change honest and makes a deferral visible to the person who will meet it later; pair it with a `shortcut:` comment when the deferral has a known limit.
