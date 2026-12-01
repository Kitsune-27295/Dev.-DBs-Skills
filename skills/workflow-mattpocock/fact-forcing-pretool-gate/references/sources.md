# Sources - Fact-Forcing Pre-Tool Gate

## Origin

- Idea only: ticket 20 and a maintainer clean-room spec sheet describing the behaviour of a community "gateguard" hook (deny first touch, require facts, allow the retry). Only the observable behaviour is described here; the source's text, code and wording were not read or copied. The example script and its tests are original code written for this skill.
- Neighbors read for boundaries: `git-guardrails-claude-code` (hook placement and fail-closed pattern), `ops-safety`, `skill-orchestrator`, `verification-loop`.
- No web page was fetched. The hook contract (JSON on stdin, exit 2 denies with stderr) follows this pack's existing `git-guardrails-claude-code` skill; confirm against the host's current hook documentation before relying on it.

## Licence

The source hook's licence is **unverified** (its header cites a third-party repository), so no text or code was taken. The example script is original and covered by this repository's licence.

## Baseline gaps (agent without the skill)

Real requests: (1) "the agent keeps changing files without checking who imports them"; (2) "make it confirm the data format before it writes the migration"; (3) "write a hook that makes the agent justify the first edit of each file". Typical baseline: suggests a prose rule only, writes a hook that blocks forever or on every edit, fails open when the state or input is broken, echoes file content in the message, treats the stated facts as verified, ignores Bash-based writes, and gives no cost or "not worth it" guidance. The skill adds deny-once state, fail-closed behaviour, bypass limits and a measure-first stance. Baseline reasoned from request types, not a scored run.

## Claims not adopted

- The source's reported gain (a small improvement from two A/B tests) is weak evidence and is **not** repeated as a result; this skill claims no effect size and asks for local measurement.
- The source's extras (research credit, sensitive-file classes, destructive-command handling, parent-to-subagent approval inheritance, expiry) were not implemented; YAGNI, the core is deny, state facts, allow.
- Scored trigger and output evals have not been run against a host.

## Reading limits

The example script was exercised only by its own test file on one machine (Windows, Python standard library); the host's live hook payload was not captured.
