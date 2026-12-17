---
name: foreshadowing-audit
description: "Track clues, setups, red herrings, and payoffs across serialized chapters and arcs to prevent orphaned Chekhov promises. Not for line-level prose polish (use prose-revision). Use when setups, clues, and payoffs must be audited before drafting or revising."
---

# foreshadowing-audit

Use this skill to track narrative setups, clues, abilities introduced, and their eventual payoffs across chapters.

## 1. Audit Clue Trajectories
Inspect the manuscript draft or scene for:
1. **Explicit Setups:** A weapon drawn, a secret technique glimpsed, a mysterious artifact pocketed, or a cryptic warning spoken.
2. **Implied Promises:** Romantic chemistry established, rivalry ignited, or looming political threats introduced.
3. **Payoff Deadlines:** Immediate (same chapter/scene), Short-term (same arc), or Long-term (future volume).

## 2. Check for Orphaned Promises
- Has a weapon or technique been introduced that vanishes when needed without explanation?
- Has a character's foreshadowed arrival failed to materialize?
- Are red herrings clearly resolved or left lingering as unintended confusion?

## 3. Audit Report
Format findings:
| Setup / Clue | Location Introduced | Expected Payoff Window | Current Status | Action Needed |
|---|---|---|---|---|
| The sealed scroll | C01_S01 | Act I Climax | Pending | Reinforce seal restriction |

Update scene audit notes in `50_Manuscript/pt-BR/` only if requested; otherwise this audit changes nothing on disk (`Done when:` every setup has an explicit location citation and payoff window).

## Gotchas
- Do not confuse atmospheric texture with an active Chekhov promise; only flag items that create reader expectation.
- Never silently delete or resolve an open setup in the audit report without author confirmation.

## Quick Decision Checklist
- [ ] Every explicit and implied setup cited by chapter/scene (`Cxx_Sxx`)?
- [ ] Orphaned weapons, techniques, and unresolved red herrings listed with concrete payoff windows?
- [ ] Read-only boundary respected unless manuscript audit updates were explicitly requested?
