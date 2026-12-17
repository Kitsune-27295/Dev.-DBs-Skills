# Workflow phases in detail

Read when: running or resuming any phase; deciding what a mode changes. SKILL.md carries the summary; this file carries the steps.

## Contents
1. Phase 0: intake and routing
2. Phase 1: reference selection and evidence collection
3. Phase 2: deep analysis
4. Phase 3: background and situational variables
5. Phase 4: synthesis, fusion and polish
6. Phase 5: delivery and maintenance
7. Mode differences
8. Resuming a job

## 1. Phase 0: intake and routing
Inputs: the request, purpose (fanfic or original), timeline point, allowed adaptations (anime, film, games, other versions), supplied texts or notes, desired depth.
Steps:
1. Infer mode (A shown canon, B mentioned only, C original, D variant overlay) and tier (default Standard).
2. Infer the snapshot: the point in the canon timeline the profile describes. Default: the character's state at the start of the user's story, else the end of the source work. State it.
3. Write the Profile Brief: mode, tier, snapshot, sources available, constraints, language. One line of assumptions.
4. Ask one question only if the subject or mode cannot be inferred. Never ask about depth or format; choose and state.
Done when: the brief exists and states mode, tier, snapshot and scope.

## 2. Phase 1: reference selection and evidence collection
Steps:
1. **Select references.** Mode A: the character. Mode B: the character plus proxies (see `evidence-protocol.md` section 5). Mode C: one to four base or inspiration characters, each with a function note ("contributes coping style and voice", at most two layers each) and a reason. Prefer references that differ on at least two axes, so fusion has material to harmonize.
2. **Collect** by the source ladder (`evidence-protocol.md` section 1): primary text first when the user supplied it or it is accessible, then author statements, adaptations, then wiki pages for personality descriptions (secondary, paraphrase only). Use search when available; never invent passages.
3. **Read with the five channels** (action, thought, speech, reaction, context). Prefer scenes under pressure, choices with costs, and private versus public contrast.
4. **Mode B:** fill the hearsay ledger; then bridge to other versions under the provenance firewall.
5. **Record** every observation in the ledger (`tpl-evidence-ledger.md`); fill the layer coverage matrix.
Done when: each layer L1 to L6 has sourced rows or a stated gap; tiers and access limits are recorded.

## 3. Phase 2: deep analysis
Steps (per reference, `tpl-reference-analysis.md`):
1. **Pass A**: rate traits from behavior only, before reading any summary or wiki description (`lens-traits.md`). Record anchors and ledger ids.
2. **Pass B**: apply the lenses: motives and needs, schemas and attachment, defenses, moral foundations (`lens-motives-and-wounds.md`); narrative themes (`lens-narrative-craft.md`); situational signatures (`lens-situational-caps.md`); expression (`expression-and-voice.md`). Antagonists or morally gray targets: add the honesty-humility and dark-factor screen.
3. **Compare passes.** Agreement raises confidence; divergence lowers it and is reported.
4. **Log contradictions** in the register; do not average them away. A contradiction is first treated as context dependence (an if-then), then as development over time, then as unreliable evidence.
Done when: each sheet covers L1 to L5 with tags, and every contradiction is logged with a handling.

## 4. Phase 3: background and situational variables
Steps:
1. **Timeline** (`background-builder.md`): periods, events, lessons, imprints. Mode A and B: events come from the ledger; mark gap-fills S and keep them inside canon bounds. Mode C: design events from the references' function map and the cosmology.
2. **Cosmology variables** (`cosmology-variables.md`): translate world rules into psychological consequences.
3. **Situation-behavior matrix** (`tpl-timeline-and-matrix.md`): rows that discriminate.
4. **Causal plausibility check**: every L1 and L2 element links to an event, a condition or innate temperament.
Done when: no L1 or L2 element is unexplained and the matrix meets the tier minimum.

## 5. Phase 4: synthesis, fusion and polish
Steps (`synthesis-and-fusion.md`):
1. Function map: keep, drop or invert per reference element.
2. Core organizing principle (one sentence).
3. Harmonize contradictions across traits, motives, beliefs, history and cosmology.
4. Design two or three productive tensions with trigger rules.
5. Uniqueness check (Mode C): thresholds in `quality-gates-and-fidelity.md`.
6. Specificity upgrade: every trait anchored in two behaviors; every adjective converted.
7. Stress test: three unseen scenarios; fidelity probes (`quality-gates-and-fidelity.md` section 3).
Mode A and B: consolidate, no fusion; the "tensions" come from the evidence.
Done when: gates G1 to G7 pass.

## 6. Phase 5: delivery and maintenance
1. Render the template (`tpl-profile-canonical.md`); fill the appendices.
2. Run `python scripts/check_profile.py <profile>`; fix every FAIL; read each WARN. If scripts cannot run, walk the gates by hand and say so in the Not checked line.
3. Deliver: Sketch in the reply; Standard and Deep as a document or Markdown file when the host can create one, with a short summary in the reply. Optional: the one-page card.
4. Maintenance: version number, snapshot point, change log. When new canon appears, repeat Phase 1 for the delta only and update affected rows.

## 7. Mode differences

| Phase | A shown | B mentioned only | C original | D variant overlay |
|---|---|---|---|---|
| 1 | primary text first | hearsay ledger, proxies, bridge | references and function notes | load base profile |
| 2 | analyze target | analyze reconstruction | analyze each reference | delta only |
| 3 | fill gaps, label S | mostly S; confidence cap M | design background and cosmology | what changes in background |
| 4 | consolidate | consolidate, caps apply | fuse, unique, stress test | write delta spec |

## 8. Resuming a job
If a job spans turns, keep the brief, ledger and coverage matrix as the state. On return, state the phase reached and its done-when, and continue; do not redo finished phases unless new evidence changes them.
