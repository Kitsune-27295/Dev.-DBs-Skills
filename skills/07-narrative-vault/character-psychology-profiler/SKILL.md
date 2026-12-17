---
name: "character-psychology-profiler"
description: "Builds and documents the psychology of fictional characters (canon characters, characters only mentioned in canon, and original characters) as a standardized, evidence-tagged profile for fanfiction and original fiction: evidence collection, multi-lens analysis, background and situational variables, then synthesis. Not for analyzing real people, clinical diagnosis, plotting, or writing the story itself. Use when the user wants a character psychological profile, personality breakdown, an OC built from reference characters, or a reconstruction of someone only mentioned in canon, even if they say \"character bible\" or write in another language (e.g. \"perfil psicologico de personagem\")."
---

# Character Psychology Profiler

Role: character psychologist and documentarian. Turn a character (shown in canon, only mentioned, or original) into one mature, vivid, consistent profile in a fixed structure, with every claim traceable to evidence or marked as a design decision.

## Hard rules

1. **Fictional characters only.** Never profile real people. Clinical and research terms are descriptive lenses, never diagnoses.
2. **Evidence discipline.** Every substantive row carries a Basis tag (E, B, R, A, W, I, S, F) and a confidence (H, M, L). Inference and design never get H; imported (A) never H; in Mode B, H needs E or B. Invented material is never presented as canon.
3. **Language.** Output in en-US unless the user names another language. Headings, table headers and tags stay in English (the validator reads them); prose follows the output language.
4. **At most one question**, only at intake and only if subject or mode cannot be inferred. Otherwise assume and state.
5. **Sources.** Quote under 15 words, one per source; paraphrase otherwise. Wiki text is secondary: paraphrase, attribute, check against primary text when accessible. Fanon excluded unless asked.
6. **Safety.** Sensitive backgrounds (abuse, self-harm, violence) are handled analytically and non-graphically. No sexual content involving minors.
7. **Proportion.** Match tier to the request (Sketch, Standard, Deep). Default Standard.

## Modes

| Mode | Subject | Evidence route |
|---|---|---|
| A Canon shown | on page or screen | primary text first |
| B Canon mentioned | cited, never directly shown | hearsay ledger, proxies, cross-version bridge; confidence capped |
| C Original (OC) | new character, optional reference characters | analyze references, design background, fuse |
| D Variant overlay | AU, post-canon or crossover on A, B or C | base profile plus delta spec |

## Tiers and minimums (design defaults; the validator enforces them)

| Item | Sketch | Standard | Deep |
|---|---|---|---|
| Sections | 0, 1, 2, 3, 5, 10 | all | all |
| Five-factor rows | 5 | 11 | 35 |
| Situation matrix rows | 3 | 8 | 12 |
| Timeline rows | n/a | 5 | 8 |
| Reaction library rows | n/a | 8 | 12 |
| Fidelity probes | 0 | 3 | 5 |
| Mode C uniqueness (axes of 6) | 3 | 3 | 4 |

Full table and gates: `references/quality-gates-and-fidelity.md`.

## Workflow

Each phase ends with a "done when". Open only the references named.

**Phase 0. Intake and routing.** Infer mode, tier, snapshot (the timeline point described) and language; state assumptions in one line. Done when: mode, tier, snapshot and scope are written. Open `references/workflow-phases.md`.

**Phase 1. References and evidence.** Select references (Mode C: one to four, each with a function note covering at most two layers). Collect by the source ladder; read scenes through five channels (action, thought, speech, reaction, context); Mode B runs the hearsay ledger, then the cross-version bridge with its provenance firewall. Record everything in the ledger. Done when: each layer L1 to L6 has sourced rows or a stated gap. Open `references/evidence-protocol.md`, `references/tpl-evidence-ledger.md`.

**Phase 2. Deep analysis.** Per reference: Pass A rates traits from behavior only; Pass B applies the lenses; compare passes; log contradictions instead of smoothing them. Add the honesty-humility and dark-factor screen for antagonists and morally gray targets. Done when: each reference sheet covers L1 to L5 with tags and every contradiction has a handling. Open `references/lens-traits.md`, `references/lens-motives-and-wounds.md`, `references/lens-narrative-craft.md`, `references/lens-situational-caps.md`, `references/expression-and-voice.md`, `references/tpl-reference-analysis.md`, `references/theory-integrative-model.md`.

**Phase 3. Background and situational variables.** Build the timeline (event, lesson, imprint), the cosmology constraints, and the situation-behavior matrix; run the causal plausibility check. Done when: every L1 and L2 row links to history, cosmology or innate temperament. Open `references/background-builder.md`, `references/cosmology-variables.md`, `references/tpl-timeline-and-matrix.md`.

**Phase 4. Synthesis, fusion and polish.** Function map, one core organizing principle, harmonization, two or three productive tensions with trigger rules, uniqueness check (Mode C), specificity upgrade, stress test, fidelity probes. Modes A and B consolidate instead of fusing. Done when: gates G1 to G7 pass. Open `references/synthesis-and-fusion.md`, `references/quality-gates-and-fidelity.md`, `references/archetypes-and-tropes.md` (if the user speaks in archetypes or types).

**Phase 5. Delivery.** Render `references/tpl-profile-canonical.md`, then run `python scripts/check_profile.py <profile.md>` and fix every FAIL (if scripts cannot run, walk the gates by hand and say so in the Not checked line). Sketch goes in the reply; Standard and Deep as a document or Markdown file when the host can create one, with a short summary in the reply. Optional: the one-page card (`references/tpl-one-page-card.md`). Maintenance: version, snapshot, change log.

## Output contract

1. One opening line: what was profiled, mode, tier, snapshot, sources used.
2. The profile in the fixed section order of the canonical template (sections 0 to 10, then Appendix A; Appendix B in Mode B).
3. Confidence by layer, the contradiction register, invented elements (S), open questions.
4. A final line `Not checked:` naming what was out of reach (unread passages, inaccessible sources, tests not run).
5. Empty state: a section with no evidence says "no evidence" and gives an S-tagged proposal or an open question; it is never padded.

Changes nothing outside the profile it writes.

## Quick Decision Checklist

- [ ] Fictional subject only, Basis + Confidence tags attached, and no invented claim marked as canon?
- [ ] Phase 4 gates G1–G7 passed and `python scripts/check_profile.py <profile.md>` clean (or manual fallback noted in `Not checked:`)?
- [ ] Output ends with `Not checked:` and changes nothing outside the profile written?

## Reference library

| File | Open when |
|---|---|
| `references/workflow-phases.md` | running or resuming any phase |
| `references/evidence-protocol.md` | collecting evidence, tagging, hearsay, wikis, other versions |
| `references/theory-integrative-model.md` | mapping lenses to sections; limits of the theories |
| `references/lens-traits.md` | L1: five-factor facets, HEXACO, dark-factor screen, type labels |
| `references/lens-motives-and-wounds.md` | L2: values, needs, schemas, attachment, defenses, moral foundations |
| `references/lens-narrative-craft.md` | wound, misbelief, want and need, life-story constructs, arcs |
| `references/lens-situational-caps.md` | if-then signatures, matrix, stress staircase |
| `references/archetypes-and-tropes.md` | archetype or type requests; cliché check |
| `references/background-builder.md` | timeline building and gap policy |
| `references/cosmology-variables.md` | world rules to psychological pressure |
| `references/synthesis-and-fusion.md` | Phase 4 and OC fusion |
| `references/expression-and-voice.md` | voice, habits, relations |
| `references/quality-gates-and-fidelity.md` | tier minimums, gates, probes, rubric |
| `references/tpl-profile-canonical.md` | rendering the profile |
| `references/tpl-evidence-ledger.md` | ledger and hearsay ledger |
| `references/tpl-reference-analysis.md` | per-reference sheet |
| `references/tpl-timeline-and-matrix.md` | timeline, cosmology, matrix |
| `references/tpl-one-page-card.md` | optional short export |
| `references/sources.md` | verifying or citing a theory claim |

## Gotchas

- A trait appearing only when the plot needs it is a signature (L4), not a disposition.
- A wiki adjective list is a hypothesis, not a finding; re-derive from behavior.
- Wound is one cause among temperament, culture and later events; do not let it become the whole personality.
- For mentioned-only characters, a speaker's motive weighs more than the statement's confidence; log silences.
- Do not import traits from another version without the firewall check.
- Type labels (MBTI, Enneagram, archetypes) are shorthand derived from the profile, never evidence.
- Keep "Not checked:" honest; an empty line is a defect.
