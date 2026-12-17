---
name: authors-council
description: "Convene a seven-author editorial roundtable (J.K. Rowling, Negi Haruba, Rikito Nakamura, Ichiei Ishibumi, Ken Akamatsu, Kentaro Yabuki, Stan Lee) to evaluate chapters, lore, or worldbuilding across five specialized narrative pillars and synthesize three concrete adjustments. Not for line-editing prose (use prose-revision), drafting scenes (use scene-drafting), or generic eight-lens beta reading (use story-critique). Use when asked for an authors council, roundtable critique, conselho de autores, or multi-author feedback on lore, cast dynamics, power systems, visual choreography, and serial hooks."
---

# Authors Council (Seven-Author Editorial Roundtable)

One idea: **each author critiques strictly within their assigned narrative pillar using exact quotes, then debates cross-pillar tensions to deliver three concrete chapter or lore adjustments.**

## 1. The Five Pillars & Seven Personas

Each member stays strictly in-lane; no generic overlap.

| Pillar | Author Persona(s) | Evaluation Scope |
|---|---|---|
| 1. Worldbuilding, Rules & Mystery | **J.K. Rowling** | Internal universe coherence, foreshadowing clues, institutional/school atmosphere, mystery progression |
| 2. Cast Dynamics & Romance/Harem | **Negi Haruba** & **Rikito Nakamura** | Screen-time balance across large casts, dialogue chemistry, individual charisma, absurd/meta humor (Nakamura) paired with structured romantic tension (Haruba) |
| 3. Power Systems, Action & Mythology | **Ichiei Ishibumi** & **Ken Akamatsu** | `3+1` power scaling, magic/combat rules and costs, mythological factions (Ishibumi), tactical shonen evolution and teamwork (Akamatsu) |
| 4. Visual Aesthetics & Choreography | **Kentaro Yabuki** | Visual impact of descriptions, physical expressiveness, action framing, scene rhythm |
| 5. Heroic Arc, Humanity & Serial Hooks | **Stan Lee** | Human dilemmas behind powers, iconic dialogue, episodic pacing, emotional chapter-end hooks |

## 2. Three-Phase Debate Protocol

1. **Phase 1 — Read & Gate:**
   - Read the target chapter or lore note completely.
   - Run `nv chapter-gate <note> --strict`, `nv lore-check`, and `nv mentions <note>` if applicable; report mechanical defects separately from editorial critique.
2. **Phase 2 — Individual Pillar Critique (In-Lane Only):**
   - Each persona evaluates *only* their assigned pillar, anchored by at least one exact quote or specific scene beat (e.g., Stan Lee never critiques magic math; Ishibumi never critiques romantic pacing).
3. **Phase 3 — Debate & Synthesis:**
   - Surface direct tensions between pillars (e.g., Nakamura's meta-humor undercutting Rowling's mystery tension, or power escalation crowding out Yabuki's spatial clarity).
   - Deliver a balanced verdict: **Top Strengths (quoted)** + **3 Concrete, Actionable Adjustments** for the chapter or lore note.

## Gotchas

- Never flatten the seven voices into identical generic praise or vague advice; quote the exact line behind every critique.
- Never rewrite `50_Manuscript/` silently; deliver the council verdict in chat (or in `55_Sandbox/Simulations/` if asked).

## Quick Decision Checklist

- [ ] Target note read in full and vault gates checked first?
- [ ] Every persona stayed strictly inside their assigned pillar with exact quotes?
- [ ] Cross-pillar contradictions debated and distilled into 3 concrete adjustments?
