# Sources

| Upstream path | Contributed | Not adopted, and why |
|---|---|---|
| `upstream/superpowers/skills/requesting-code-review/SKILL.md` | precise brief instead of session history, when to review, severity handling | mandatory review triggers and "never" lists: made proportional; revision-selection commands |
| `upstream/superpowers/skills/requesting-code-review/code-reviewer.md` | read-only rule, no nested reviewers, declined-to-judge list, spec silence, check areas, verdict | persona framing, long worked example: no effect on defects found (the strengths section is carried since foundation parity) |
| `upstream/superpowers/skills/receiving-code-review/SKILL.md` | clarify all items first, check against the code, unused-feature check, reasoned pushback, fix order, reply in thread | phrase bans and discomfort signal: absolute or host-specific |
| `upstream/pstack/skills/interrogate/SKILL.md` | run-to-break brief, rerun each finding, count dropped, review-only does not fix | host model configuration, the upstream fan-out procedure it borrows, dropping reading findings in every mode: both review styles are valid when labelled |
| `upstream/pstack/skills/blast-radius/SKILL.md` | where search stops, the one safety fact, evidence ladder, risks versus cleared | companion skill names, writing-style pass |

Licence: both upstreams are MIT (Jesse Vincent 2025; Lauren Tan 2026). Text here is restated in new words.

## Later additions (paths from the repository root)

Ideas restated in new words; no text or code copied.

| Path | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/engineering-security/github-actions-security-and-ci/` | CI checks in `references/security-and-limits.md`: expression injection, env/output files, privileged triggers, token scope, action pins | MIT (repository `LICENSE`) |
| `archive/skills/01-dev/architecture/backend-and-api-engineering/` | owner or tenant check on by-id access, boundary validation, rate limit keys | MIT (repository `LICENSE`) |
| `upstream/ecc/skills/security-review/` | authorization before sensitive operations, probes for missing credential and bad input | MIT |
| `upstream/ponytail/skills/ponytail-review/SKILL.md` | assumed load, probes around limits, no concrete case no finding, marked shortcuts | MIT |

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/production-audit/SKILL.md`: webhook and queue probes.
- `upstream/ecc/skills/ecc-tools-cost-audit/SKILL.md`: self-triggering automation.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `upstream/agy-fast/CHANGELOG.md` (MIT)
- `upstream/agy-fast/src/tools/batch-search.ts` (MIT)
- `upstream/agy-fast/src/tools/apply-edits.ts` (MIT)
- `upstream/chrome-devtools-mcp/src/utils/network.ts` (BSD-3-Clause)
- `upstream/chrome-devtools-mcp/src/utils/url.ts` (BSD-3-Clause)
- `upstream/markitdown/packages/markitdown/src/markitdown/_archive.py` (MIT)
- `upstream/superpowers/skills/brainstorming/scripts/server.cjs` (MIT)
- `upstream/superpowers/docs/superpowers/specs/2026-06-10-visual-companion-auth-hardening-design.md` (MIT)
- `archive/skills/01-dev/engineering-security/interrogate/references/` (MIT (repository `LICENSE`))

## Foundation parity (2026-12-28)

Restated in own words.

- MIT: `upstream/pstack/skills/poteto-mode/SKILL.md`, `worker.md`, `playbooks/autopilot-full.md`, `references/bugbot-triage.md`
- MIT: `upstream/pstack/skills/no-comments/SKILL.md`, `blast-radius/SKILL.md`, `interrogate/SKILL.md`
- MIT: `upstream/superpowers/skills/subagent-driven-development/` (`SKILL.md` and reviewer prompts), `requesting-code-review/`, `receiving-code-review/SKILL.md`

