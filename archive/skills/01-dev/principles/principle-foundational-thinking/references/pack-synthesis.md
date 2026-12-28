# Pack synthesis for `principle-foundational-thinking`

Pack additions on top of the pstack `principle-foundational-thinking` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Foundations before software factories (Lauren Tan, SpaceXSI talk; mattpocock/skills software-factory, MIT)

- Scaffold first (`correct`, `create-verification-skill`). Automating a coding loop that still produces slop multiplies the slop and the token bill: harden architecture, lints and runtime or formal verification before adding automated triggers.
- Name the parts of a factory with one vocabulary: task, trigger, run, runner, ticket tracker, ticket source, git host, orchestrator, observability platform.
- Start throttled with three brakes (automated checks, a cold automated review, human review), never auto-merge money, auth or secrets, and keep commits small and single-purpose.
- **Ratchet & Fix tasks:** use scheduled Ratchet tasks to migrate one file per run off an exception list toward stricter lint/type rules; keep automated Fix tasks non-chaining (failures trigger nothing and require human review) and deduplicate ticket sources before creating work.
