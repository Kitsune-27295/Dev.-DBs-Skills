# Sources

| Upstream path (under `upstream/pstack/skills/`) | Contributed |
|---|---|
| `principle-foundational-thinking/SKILL.md` | data shape first, structure DRY, concurrent writers, scaffold first |
| `principle-model-the-domain/SKILL.md` | structures over conditionals, when not to |
| `principle-type-system-discipline/SKILL.md` | illegal states, distinct types, exhaustiveness, derive from schemas, parse |
| `principle-boundary-discipline/SKILL.md` | guards at boundaries, pure core, thin shell |
| `principle-laziness-protocol/SKILL.md` | smallest change, one source for a decision |
| `principle-subtract-before-you-add/SKILL.md` | removal first, no speculative guards |
| `principle-redesign-from-first-principles/SKILL.md` | redesign, deliver incrementally |
| `principle-minimize-reader-load/SKILL.md` | layers and state, collapse forwards |
| `principle-make-operations-idempotent/SKILL.md` | converge, stale leftovers, rename into place |
| `principle-separate-before-serializing-shared-state/SKILL.md` | separate first, structural serialization |
| `principle-build-the-lever/SKILL.md` | rerunnable tool for non-trivial work |
| `principle-encode-lessons-in-structure/SKILL.md` | recurring correction becomes a mechanism |
| `poteto-mode/playbooks/refactoring.md` | `references/refactoring.md` |
| `poteto-mode/playbooks/feature.md` | surgical edits, re-reading the source of derived files, porting shared primitives to consumers |
| `principle-sequence-verifiable-units/SKILL.md` | check each unit even when a tool edits |
| `typescript-best-practices/SKILL.md`, `references/patterns.md` | `references/typescript.md` |

Not adopted: host-specific model ids for delegation and routing to other upstream playbooks. Work with no scriptable part may state the reason instead of producing a tool file.

Licence: the upstream repository is MIT; its copyright notice is in `upstream/pstack/LICENSE`. Text here is rewritten.

## Later additions (paths from the repository root)

Ideas restated in new words; no text or code copied.

| Path | Contributed | Licence |
|---|---|---|
| `upstream/ponytail/skills/ponytail/SKILL.md` | reuse ladder, shortcut marker (`references/reuse-and-seams.md`) | MIT |
| `upstream/mattpocock-skills/skills/engineering/codebase-design/` (`SKILL.md`, `DEEPENING.md`) | interface as all a caller must know, deletion test, adapter rule, test at the interface | MIT |
| `upstream/ecc/skills/error-handling/SKILL.md` | retriable errors only, backoff with cap and jitter, error contract, no silent catch (`references/failure-handling.md`) | MIT |
| `archive/skills/01-dev/architecture/backend-and-api-engineering/references/rate-limiting.md` | `Retry-After`, idempotent-only retries, total time limit | MIT (repository `LICENSE`) |
| `archive/skills/01-dev/architecture/codebase-migration-protocol/` | `references/port-parity.md` | MIT (repository `LICENSE`) |

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/taste-application/scripts/taste/falapi.py`: live opt-in for paid calls.
- `upstream/ecc/skills/agent-payment-x402/SKILL.md`: fail-closed limit checks.
- `upstream/ecc/skills/operator-approval-loop/SKILL.md`: claim before dispatch, approval bound to payload.
- `upstream/ecc/skills/autonomous-agent-harness/SKILL.md`: verify a package before adding it.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `upstream/chrome-devtools-mcp/src/BrowserManager.ts` (BSD-3-Clause)
- `upstream/chrome-devtools-mcp/src/ToolHandler.ts` (BSD-3-Clause)
- `upstream/chrome-devtools-mcp/src/utils/text.ts` (BSD-3-Clause)
- `upstream/agy-fast/src/utils/workspace-cache.ts` (MIT)
- `upstream/agy-fast/scripts/install.mjs` (MIT)
- `upstream/pstack/skills/poteto-mode/references/bugbot-triage.md` (MIT)
- `upstream/pstack/skills/statechart/scripts/test/config-fuzz.test.ts` (MIT)
- `upstream/superpowers/skills/brainstorming/scripts/stop-server.sh` (MIT)
- `archive/skills/01-dev/cloud-native-ai/headless-agent-driving/` (MIT (repository `LICENSE`))
- `archive/skills/01-dev/cloud-native-ai/mcp-server-architect/references/safe-client-config-merge.md` (MIT (repository `LICENSE`))
- `archive/skills/01-dev/architecture/knowledge-map/references/build-gates.md` (MIT (repository `LICENSE`))

## Methods from mattpocock/skills (2026-12-28)

MIT (`upstream/mattpocock-skills/LICENSE`). Restated in own words. Paths under `upstream/mattpocock-skills/skills/`.

| Path | Contributed, and what was not adopted |
|---|---|
| `engineering/domain-modeling/SKILL.md`, `engineering/domain-modeling/GLOSSARY-FORMAT.md`, `engineering/domain-modeling/ADR-FORMAT.md`, `engineering/domain-modeling/agents/openai.yaml` | `references/domain-language-and-deepening.md`: glossary rules and the bar for a record. Not adopted: deleting superseded records (`designing-changes` keeps them); the manifest contributed nothing |
| `engineering/improve-codebase-architecture/SKILL.md`, `engineering/improve-codebase-architecture/HTML-REPORT.md`, `engineering/improve-codebase-architecture/agents/openai.yaml` | Same file: hot-spot scoping, friction signals, candidate fields, ask before designing. Not adopted: the CDN page scaffold and its fixed vocabulary; the manifest contributed nothing |
