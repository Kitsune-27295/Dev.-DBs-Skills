# AI Agent Organization & Observable Verification (`pstack` Cross-Domain Standard)

Read when designing, auditing, or updating any skill in `Dev.-DBs-Skills` — whether for software engineering or any non-code domain (media, 3D/CAD, game dev, documents, product/ops, Second Brain, or Narrative Vault).

## 1. Core Principle

Volume of output (lines, PRs, files, or prose) does not measure quality. Reliable agent autonomy comes from separating **understanding**, **execution**, **independent review**, and **observable verification** into explicit, checkable stages.

## 2. The Five Roles & Playbook Loop

Every skill in this pack should make clear which role(s) it serves and how it fits into the end-to-end loop:

1. **Coordinator / Playbook (e.g. `poteto-mode`):** Matches the request to a structured playbook, tracks observable steps, and dispatches specialist skills without improvising ad-hoc shortcuts.
2. **Investigator (`how` + `why`):** Inspects current live state *and* historical rationale/constraints before changing anything, preventing fixes that cause cascading regressions.
3. **Comparator (`arena`):** For ambiguous or high-risk problems, explores competing approaches in parallel/isolation and selects the winner with explicit rationale for why alternatives were rejected.
4. **Executor / Implementer:** Makes the smallest complete change that addresses the root cause, preserving domain invariants and user intent.
5. **Independent Reviewer (`interrogate`) & Observable Verifier (`verify-*` / `create-verification-skill`):**
   - **Clean-context review:** Any skill that spawns subagents for review or critique must start them in a **fresh/clean context** (unbiased by the author thread).
   - **Observable verification (never trust "done"):** Verify the **real output artifact or end-to-end behavior**, never just unit mocks or a self-reported "completed" message.

## 3. Domain-Agnostic Verification Gates

"Observable verification" applies to every scope in the catalog:

| Scope | Real Observable Evidence (instead of trusting "done") |
|---|---|
| `01-dev` (Code, DBs, APIs) | Real test suite, typecheck, linter, `EXPLAIN`/schema check, or live app flow with before/after evidence |
| `01-dev` (Docs: `docx`, `pdf`, `xlsx`, `pptx`) | Render/convert to images or inspect structure/formulas/layout visually & programmatically |
| `02-media-and-video` (`ffmpeg`, SVG, raster) | `ffprobe` streams/duration/dimensions, spot-frame extraction, SVG/DOM render check |
| `03-game-dev` & `04-cad-and-3d` | Headless/runtime scene load, exported mesh/STEP/STL manifold & dimension check |
| `05-product-and-ops` | Zero-loss diff against raw input, schema/constraint validation, explicit approval gate before external writes |
| `06-second-brain` & `07-narrative-vault` | `sb audit` / `nv audit` / `nv validate`, sealed-hash integrity, frontmatter & wikilink resolution, citation check |

## 4. Authoring Requirements for Every Pack Skill

1. **Declare role & boundaries:** State what the skill does, what it is **Not for**, and `"changes nothing"` for read-only audit/report skills.
2. **Checkable steps (`Done when:`):** Give critical steps an explicit `"Done when:"` observable condition.
3. **Gotchas & Quick Decision Checklist:** Put failure modes agents actually hit in `## Gotchas` and yes/no gates in `## Quick Decision Checklist`.
4. **Re-verify & human gate:** Re-run observable verification after review fixes; require explicit human approval before irreversible, destructive, or material-cost actions.
