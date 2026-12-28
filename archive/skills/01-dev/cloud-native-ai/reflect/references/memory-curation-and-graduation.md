# Auto-Memory Curation, Graduation & Error Lessons

Read when reviewing what an agent has learned (`MEMORY.md` and topic files), pruning stale notes, or deciding whether a discovery belongs in auto-memory, an enforced rule file, or a reusable skill. Companion to `agent-rules-authoring` (rule/instruction authoring) and `skill-creation-workflow` (learned-skill extraction gate).

## Contents
- Memory stack roles (observation vs instruction vs skill)
- Curation and graduation lifecycle
- Memory health audit checklist
- Post-error capture hygiene

## Memory stack roles (observation vs instruction vs skill)

`agent-rules-authoring` owns the 4-layer instruction/skill stack (`AGENTS.md`/`CLAUDE.md`, `.agents/rules/`/`.claude/rules/`, `.agents/skills/`, and enforced checks/hooks). Auto-memory (`MEMORY.md` + topic files) holds **temporary hypotheses and local session notes only** — keep `MEMORY.md` <= ~200 lines so it fits the auto-load index, and never duplicate project rules inside it.

## Curation and graduation lifecycle

1. **Capture lightly:** keep transient facts in topic files rather than bloating the root `MEMORY.md` index.
2. **Wait for recurrence:** when the same fix, preference, or repo constraint recurs 2–3 times across sessions, flag it for graduation instead of leaving it as passive background context.
3. **Graduate to the highest enforceable layer (`correct`):**
   - Mechanical check (lint, type, hook, CI check) -> encode in tooling first (`correct`, `principle-encode-lessons-in-structure`).
   - File-scoped invariant -> promote to `.agents/rules/<topic>.md` (`trigger: glob`) or `.claude/rules/<topic>.md` (`paths:`).
   - Repo-wide invariant -> promote to `AGENTS.md` (with `@AGENTS.md` in `CLAUDE.md` via `agent-rules-authoring`).
   - Repeatable multi-step workflow -> run the admission and secret-redaction gate in `skill-creation-workflow` (`references/stocktake-and-learned-skills.md`) before extracting a standalone skill.
4. **Prune the source entry:** once graduated to a rule, hook, or skill, delete the duplicate entry from `MEMORY.md` so the auto-loaded index stays clean.

## Memory health audit checklist

- Check `MEMORY.md` line count against the host auto-load window (~200 lines); split deep details into focused topic files linked from one-line index bullets.
- Delete entries pointing to removed files, renamed symbols, or retired workflows.
- Merge duplicate or paraphrased notes covering the same decision.
- Verify no secret, token, credential, or hostname leaked into memory notes.

## Post-error capture hygiene

When logging recurring tool or build errors for future reflection: record the failing command, one truncated failure signature, the verified root cause, and whether a structural check should prevent the mistake. Keep error capture silent (zero token overhead) when commands succeed.
