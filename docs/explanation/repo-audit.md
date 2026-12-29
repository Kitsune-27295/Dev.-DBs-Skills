# Repository audit with the core skills

Date: 2026-12-28. Each of the 18 core skills was read and used as a lens on this repository. "Found" lists defects;
all listed ones were fixed in the same change unless marked open.

| Skill | What was checked | Found |
|---|---|---|
| `poteto-mode` | Routing table against the folders; README entry point | README did not list `formal-verification` or `session-diagnosis`, or mention packs |
| `designing-changes` | The pack work has a recorded decision before the build (ADR 0008) | Nothing |
| `writing-plans` | No plan files live in the repository | Not applicable |
| `executing-plans` | Its bundled scripts run in CI (`test/scripts.smoke.test.mjs`) | Nothing |
| `delegating-work` | Writer and reviewer briefs: one owner per folder, reads checked against transcripts | Nothing |
| `principle-fix-root-causes` | Swallowed errors and raw stack traces in `src/` and `bin/` | A wrong `--packs` name printed a stack trace |
| `test-driven-development` | New checks seen failing first (`test/packs.test.mjs`, `test/parity.test.mjs`) | Nothing |
| `verifying-work` | Claims in the docs against the repository; the npm package installed and served with all packs | The release guide pinned a `v7.0.0` tag that does not exist |
| `reviewing-changes` | Non-author review of every pack and the new core references; CI workflow | CI ran the skill checkers on `skills/` only; a Compose example could bake a secret into an image; a wizard example corrupted `.env` values with an apostrophe |
| `shipping-changes` | Release, migration and security pages against `main` | Migration guide still spoke of v7 as unmerged and of one plugin; `SECURITY.md` did not mention packs or bundled scripts |
| `engineering-principles` | One home per fact in the new code (`skillRoots` shared by server, installer and checker) | The installer parsed `--pack` differently from the server |
| `principle-migrate-callers-then-delete-legacy-apis` | Leftovers of the removed v6 interface in active code and docs | Nothing |
| `technical-writing` | README and reference pages | CLI and how-to pages did not describe the pack rules |
| `skill-creation-workflow` | Front matter and strict lint on every skill; trigger evals | Three new core references could not be reached by any description (0 of 6); two now trigger, course exercises still do not (open) |
| `agent-rules-authoring` | `AGENTS.md` against the layout | It did not know about `packs/` |
| `ai-evals` | Trigger and effect harnesses in `evals/` | Trigger harness could not run a pack |
| `formal-verification` | Concurrent `install` runs (staged copy and rename) | No model was needed; nothing found by reading |
| `session-diagnosis` | No session to diagnose in the repository | Not applicable |

## Open

- Course exercise requests do not load `technical-writing`; the reference is read only once the skill is loaded.
- Three pack skills did not trigger on their prompt ([pack trigger evals](../packs/trigger-evals.md)).
- No `v7.*` release tag exists.
- No behavior gain from the catalog or the packs is shown ([rules effect eval](rules-effect-eval.md)).
