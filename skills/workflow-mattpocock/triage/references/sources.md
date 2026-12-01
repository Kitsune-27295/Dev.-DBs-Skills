# Sources — Triage (`triage`)

Every URL below was checked during skill authoring (2026-11-24).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [mattpocock/skills — `skills/engineering/triage/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/triage) (`SKILL.md`, `AGENT-BRIEF.md`, `OUT-OF-SCOPE.md`) | 200 OK (raw files read; repository file tree confirms the path) | The skill text and its supporting files. |
| [mattpocock/skills — `LICENSE`](https://github.com/mattpocock/skills/blob/main/LICENSE) | 200 OK | MIT License, Copyright (c) 2026 Matt Pocock. |

## License and attribution

The skill text and supporting files are taken from the upstream repository under its MIT License (Copyright (c) 2026 Matt Pocock); the license notice is preserved here as required.

## Differences from upstream (`Dev.-DBs-Skills`)

- Frontmatter reduced to the portable `name` and `description` (upstream also carries harness keys such as `disable-model-invocation` and `argument-hint`; removed because they are harness-specific).
- Removed the upstream `agents/openai.yaml` (client-specific metadata).
- Appended "Related skills in this pack" and "Deep references".
- Added one line (local addition, generic): require user confirmation before publishing to the issue tracker.

## Reading limits

Only the upstream files named above were read; no upstream history or issues were consulted.

## Claims not adopted as fact

None beyond the upstream text itself; other local copies were compared only to decide which generic additions to keep (none kept unless listed above).

## Merge deltas (2026-12-01, ticket 70)

| Origin | Licence | Ficha | Adopted idea (own words) |
|---|---|---|---|
| `issue-review` (ECC skill + command) | MIT (ECC v2.2.3); idea only, no text copied | `ECC-skills-S02.md`, "Deltas MERGE" | Untrusted-content section; duplicate and earlier-fix check by root cause; triage report (completeness, severity, verdict, suspicious content, reply draft); publishing opt-in only. |

Already covered (no change): verifying the claim against the current code (steps 1 and 3 of "Triage a specific issue or PR").

