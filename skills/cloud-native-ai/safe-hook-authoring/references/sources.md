# Sources: Safe Hook Authoring

Last verified 2026-12-01.

## Origin

- The idea (a skill for writing and reviewing agent hooks with explicit failure modes) comes from a catalogue entry in an MIT-licensed third-party agent-skills collection, read only through a short internal summary (a "ficha") of that entry. No third-party text, list or code was copied; the wording, the example script and the tests are original.
- The failure cases it responds to (hooks that hang on an open stdin, echo payloads, fail open on security checks) were taken from that summary's security findings, not from the third-party source.
- Neighbor skills read in this pack: `git-guardrails-claude-code` (git-only guard), `codebase-automation-recommender` (recommends, does not write hooks), `validator-input-parser`.

## Licence

Original text and code, released with the pack. The inspiring source is MIT; no restriction applies because nothing of it is reproduced.

## Baseline gaps (admission)

Desk baseline: a model asked the three requests below without the skill was judged from known typical behavior; it was **not** a measured run with fresh contexts. Re-run it with the isolation checklist of `skill-creation-workflow` before release.

1. "Write me a hook that blocks `rm -rf`": typically a one-line shell script using `jq` or `grep` on `$(cat)` with an unquoted command, no stdin cap or deadline, no stated failure mode (missing `jq` silently allows), no tests.
2. "This hook freezes my session, why?": typically guesses at the regex or the timeout setting; rarely names an unclosed stdin or a child process that never exits as first suspects.
3. "Review my hooks before I share them": typically reviews the rule logic and style; rarely checks fail-open vs fail-closed, payload echo, install flags, undeclared writes or an off switch.

Gaps the skill closes: a written failure mode, bounded stdin with an idle deadline, silent no-decision output, no payload echo, no shell or auto-install, watchdog, disable flag, dry-run, capability list, failure-path tests.

Admission check: not covered by `git-guardrails-claude-code` (one fixed rule set) or `codebase-automation-recommender` (recommendation only). Product-specific facts (events, schema) are deliberately left to the host's docs, so the skill is not host documentation.

## Claims not adopted

- Any claim about a hook dispatcher, profiles or hook chaining: out of scope (a separate repository concern).
- Exact event names, matcher syntax, JSON reply fields and timeout defaults: not stated here because they change; the skill says to read the host docs.
- The summary's consent-step idea is reduced to a printable capability list; no consent UI is specified.

## Reading limits

The example script was tested on Windows with Python 3 (12 tests). Process-tree killing for child processes is described but not demonstrated, because the example spawns nothing.
