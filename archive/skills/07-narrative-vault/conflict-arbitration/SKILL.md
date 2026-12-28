---
name: conflict-arbitration
description: "Formal protocol for arbitrating canon collisions, source contradictions, and Point of Divergence (POD) branchings. Not for routine chapter drafting (use scene-drafting). Use when two sources, a baseline and a fanfiction rule, or a point of divergence contradict each other."
---

# conflict-arbitration

Use this skill whenever two sources present conflicting assertions, or when the fanfiction storyline deliberately diverges from official canon.

## Purpose & Context
Maintains vault epistemic integrity by preventing silent retcons, unresolved plot holes, or unacknowledged contradictions between raw canon sources and creative fanfiction divergence.

## The Canonical Hierarchy of Truth
When two assertions collide, resolve them using the strict 4-Tier Hierarchy:
1. **Tier 1 — Deliberate Fanfiction Divergence (POD):** Points of Divergence in `20_Divergence/` take absolute precedence over Canon (`AGENTS.md` invariant). A declared AU POD is the project's ground truth.
2. **Tier 2 — Primary Source Canon:** Frozen raw text in `10_Sources/` and consolidated in `15_Canon/`. Authoritative un-diverged baseline.
3. **Tier 3 — Secondary Author Statements & Databooks:** Interviews, authorial notes, and databooks. Subservient to Tier 2 if a direct contradiction occurs in primary manga/novel text.
4. **Tier 4 — In-Universe Unreliable Narrators:** Characters can lie, misremember, hold flawed metaphysical models, or possess partial knowledge. A character claiming "technique X cannot be learned" does not override an established baseline proving X is possible.

## Step-by-Step Execution Workflow

### Step 1: Document the Collision
Record the contradiction in `00_Cockpit/04_Continuity_Audits.md`:
| ID | Date | Topic | Assertion A (with Link) | Assertion B (with Link) | Status | Governing Resolution |
|---|---|---|---|---|---|---|
| CONT-001 | YYYY-MM-DD | <Topic> | *"Quote A"* [[Link]] | *"Quote B"* [[Link]] | Investigating | [PENDING ARBITRATION] |

### Step 2: Apply Governing Resolution Rule
Select the appropriate outcome:
- **Case A — Canon Supersession:** Source B is later or more authoritative primary canon.
  - *Action:* Update affected Baseline in `15_Canon/`. Record superseded status in the baseline's uncertainty section.
- **Case B — In-Universe Epistemic Limitation:** Both quotes are canon, but Assertion A was spoken by a misinformed or biased character.
  - *Action:* Document character knowledge boundary in cast notes. Mark contradiction resolved.
- **Case C — Creative AU Point of Divergence:** The fanfiction intentionally departs from canon.
  - *Action:* Formalize a POD note in `20_Divergence/DIV_<Name>.md` and link the POD directly to the diverged Baseline (`[[15_Canon/Baseline_<Topic>|Baseline - <Topic>]]`).

### Step 3: Vault Integrity Check
Run vault and canon validators (`Done when:` both exit 0 with zero unresolved link/schema errors):
```bash
nv audit
nv lore-check
```

## Gotchas
- Never resolve a canon collision by silently overwriting primary `10_Sources/` or `15_Canon/` text; record supersession or formalize a `20_Divergence/DIV_*.md` POD note.
- In-universe dialogue from biased or misinformed characters (Tier 4) does not override established metaphysical or physical baselines.

## Quick Decision Checklist
- [ ] Collision logged in `00_Cockpit/04_Continuity_Audits.md` with literal quotes and wikilinks to both assertions?
- [ ] Governing rule applied strictly by the 4-Tier Hierarchy (POD > Primary > Secondary > Unreliable Narrator)?
- [ ] Observable verification (`nv audit` and `nv lore-check`) re-run and clean after arbitration?
