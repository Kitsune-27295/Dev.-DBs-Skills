# Sources — Domain Modeling (`domain-modeling`)

Every URL below was checked during skill authoring (2026-11-24).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [mattpocock/skills — `skills/engineering/domain-modeling/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) (`SKILL.md`, `ADR-FORMAT.md`, `GLOSSARY-FORMAT.md`) | 200 OK (raw files read; repository file tree confirms the path) | The skill text and its supporting files. |
| [mattpocock/skills — `LICENSE`](https://github.com/mattpocock/skills/blob/main/LICENSE) | 200 OK | MIT License, Copyright (c) 2026 Matt Pocock. |

## License and attribution

The skill text and supporting files are taken from the upstream repository under its MIT License (Copyright (c) 2026 Matt Pocock); the license notice is preserved here as required.

## Differences from upstream (`Dev.-DBs-Skills`)

- Frontmatter reduced to the portable `name` and `description` (upstream also carries harness keys such as `disable-model-invocation` and `argument-hint`; removed because they are harness-specific).
- Removed the upstream `agents/openai.yaml` (client-specific metadata).
- Example links in `GLOSSARY-FORMAT.md` (domain-modeling) and the map template (wayfinder) turned into code spans so link checks pass.
- Appended "Related skills in this pack" and "Deep references".

## Reading limits

Only the upstream files named above were read; no upstream history or issues were consulted.

## Claims not adopted as fact

None beyond the upstream text itself; other local copies were compared only to decide which generic additions to keep (none kept unless listed above).

## Merge 52 (added 2026-12-01)

Ideas only, no text copied, from the ECC v2.2.3 (MIT) observation fiche for `module-governance` (ECC-skills-S03.md, "Deltas dos MERGE"): module-local rules only add to global ones, discover the boundary before creating docs, no redundant local file (new "Module-local files" subsection under File structure). Local addition, not upstream text.

## Wave 2 (added 2026-12-02): ADR lifecycle and glossary cross-references

Source: mattpocock/skills `skills/engineering/domain-modeling/{ADR-FORMAT,GLOSSARY-FORMAT}.md`, MIT, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02, diffed against the pack files.

- Restored: the "When a decision changes" rule (new ADR with the old approach under Considered Options, delete the old ADR, git keeps it; delete any ADR that fails the bar), and the glossary rule "bold other glossary terms inside a definition" with the Order, Invoice and Customer examples that show it.
- Conflict resolved: the pack's optional Status frontmatter (proposed, accepted, deprecated, superseded) contradicts delete-and-rewrite. Decision: delete-and-rewrite is the default; keep-superseded with a Status field applies only to repos that already keep superseded ADRs or have an audit rule; one policy per repo, never mixed. This policy text is the pack's own, not upstream.
- Added to SKILL.md: a "term missing from the glossary is a signal" section (from upstream `setup-matt-pocock-skills/domain.md`).
