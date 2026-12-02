# Coverage map: user-level `design-taste-frontend` folded into this skill

Read when you need to know where a rule from the user-level `design-taste-frontend` skill (a copy of an MIT-licensed public skill, `Leonxlnx/taste-skill`) now lives, whether anything was dropped, or whether the user-level copy can be deleted. Source: one file, 1,208 lines, 14 numbered sections plus three appendices, no bundled files. Verdict at the end. Every row gives either the pack file that holds the content or `dropped: reason`. "Pack" means files that existed before this fold; "taste-*" means files added by it.

## 1. Section map

| Source section | Where it lives now |
|---|---|
| 0.A signals to read | [taste-dials-and-presets.md](taste-dials-and-presets.md) section 1; authority order in [modes-and-direction.md](modes-and-direction.md) sections 1 and 5 (pack) |
| 0.B one-line "Design Read" | taste-dials section 1 (short form); the full direction block is pack [modes-and-direction.md](modes-and-direction.md) section 7 |
| 0.C ask one question | pack modes-and-direction section 5 (one-time ask) |
| 0.D anti-default discipline | pack [floor-and-gates.md](floor-and-gates.md) reflex list; pack [genres-and-themes.md](genres-and-themes.md) section 3 (spent looks) |
| 1 dials, 1.A inference, 1.B presets, 1.C variable names | taste-dials sections 2, 2.1, 2.2 |
| 2.A brief to official system, honesty rule, one system per project | [taste-design-system-map.md](taste-design-system-map.md) section 1 |
| 2.B aesthetics without an owner | taste-design-system-map section 3; [taste-liquid-glass-and-honest-aesthetics.md](taste-liquid-glass-and-honest-aesthetics.md) |
| 3.A stack (React, Tailwind v4, Motion, fonts) | [taste-stack-and-conventions.md](taste-stack-and-conventions.md) sections 1-2 |
| 3.B state, continuous values | taste-stack section 3 |
| 3.C icon libraries, no hand-drawn SVG icons, one family, stroke width | taste-stack section 1; pack floor item 12 |
| 3.D emoji policy | taste-stack section 1; pack floor item 12 |
| 3.E breakpoints, `100dvh`, grid over flex arithmetic | taste-stack section 1; pack floor items 7 and 9, pack [responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 1 |
| 3.F dependency verification | taste-stack section 4; taste-design-system-map section 2 |
| 4.1 typography, serif discipline, emphasis, descender clearance | [taste-type-color-shape-locks.md](taste-type-color-shape-locks.md) section 1; pack genres-and-themes section 4 (reflex faces) |
| 4.2 colour, lila rule, consistency lock, premium-consumer palette trap | taste-type-color section 2 and 2.1; pack genres-and-themes section 3 (cream spent look) |
| 4.3 anti-centre bias | taste-dials section 4; [taste-layout-and-cta-rules.md](taste-layout-and-cta-rules.md) |
| 4.4 cards, tinted shadows, shape lock | taste-type-color section 3; pack floor items 11 and 21 |
| 4.5 states, tactile press, button and form contrast, CTA wrap, duplicate CTA intent | taste-layout-and-cta section 6; pack [interaction-states-and-motion.md](interaction-states-and-motion.md) sections 1-3; pack floor items 18, 22, 23 |
| 4.6 label above, error below, no placeholder-as-label | pack interaction-states-and-motion section 2; taste-layout-and-cta section 6 |
| 4.7 hero rules, nav, bento rhythm, cell count, background diversity, section repetition, zig-zag cap, eyebrow cap, split header, mobile collapse | taste-layout-and-cta sections 1-5 (conflicts marked there) |
| 4.8 visual asset strategy, logo wall, fake screenshots | [taste-imagery-and-social-proof.md](taste-imagery-and-social-proof.md); pack [imagery-and-material.md](imagery-and-material.md) |
| 4.9 content density, long lists, spec sheets, copy self-audit, fake-precise numbers, one register | [taste-content-and-copy-tells.md](taste-content-and-copy-tells.md) sections 1-2 |
| 4.10 quotes | taste-content-and-copy section 3 |
| 4.11 page theme lock | taste-type-color section 3 |
| 5 context-aware proactivity (glass, magnetic, perpetual, motion claimed, motivated, marquee) | [taste-motion-patterns.md](taste-motion-patterns.md) section 1; glass in the liquid-glass file |
| 5.A sticky stack, 5.B horizontal pan, 5.C reveal stagger | taste-motion-patterns sections 4-6 (re-implemented, not copied; untested) |
| 5.D forbidden animation patterns | taste-motion-patterns section 3; pack interaction-states-and-motion sections 6-7 |
| 6.A hardware acceleration, `will-change` | taste-stack section 5; pack floor item 3 |
| 6.B reduced motion | pack floor item 4 (stricter than the source's gate); taste-dials section 4 |
| 6.C dark mode | taste-stack section 6 (conflict resolved to the pack); pack responsive-dark-and-dataviz section 2 |
| 6.D Core Web Vitals | taste-stack section 5; measurement is `application-performance` |
| 6.E DOM cost (grain on a fixed layer, bundle weight) | taste-stack section 5; pack imagery-and-material section 8 (texture budget) |
| 6.F z-index restraint | taste-stack section 5 |
| 7 dial definitions | taste-dials section 3 |
| 8.A token strategy | taste-stack section 6 |
| 8.B-8.D contrast, parity, brand fidelity, no pure black or white, test both modes | pack responsive-dark-and-dataviz section 2; pack floor item 13 |
| 9.A visual and CSS tells | pack floor items 13 and 21; custom cursors: pack interaction-states-and-motion section 7 |
| 9.B typography tells | taste-type-color section 1; pack floor item 14 |
| 9.C layout tells, equal three cards | pack floor reflex list; taste-layout-and-cta |
| 9.D "Jane Doe" effect, startup names, filler verbs | pack [gates-extended.md](gates-extended.md) G19 (placeholder names, cliche names, buzzwords); taste-content-and-copy section 4 (demo-data realism, with reconciliation) |
| 9.E external resources (shadcn never default, broken stock links) | taste-design-system-map section 1 (shadcn row); taste-imagery section 2 (stock link advice, see there) |
| 9.F production-test tells | pack gates-extended G66 (decoration text, scroll cues, version pills, locale strips, credit lines, `01 / 4`), pack [ui-antipattern-catalogue.md](ui-antipattern-catalogue.md) rule 25, floor items 15, 19, 20; the remainder (counters, step labels, poetic labels, micro-meta sentences, overlays on photographs, version footers) in taste-content-and-copy section 5 |
| 9.G em-dash ban | pack gates-extended G19 (em and en dashes fail) and ui-antipattern-catalogue rule 26 (advisory threshold); substitutes and the strict-form note in taste-content-and-copy section 6 |
| 10 reference vocabulary and library choice | [taste-pattern-vocabulary.md](taste-pattern-vocabulary.md); taste-motion-patterns section 2 |
| 11 redesign protocol (11.A-11.F) | [taste-redesign-levers.md](taste-redesign-levers.md); pack redesign-and-audit-verbs |
| 12 block library contract | taste-pattern-vocabulary section 3 (template kept). Dropped: the file location `skills/taste-skill/blocks/` and the claim that blocks "will land iteratively" (no blocks exist, the folder is not part of this pack) |
| 13 out of scope | taste-design-system-map section 1; pack [modes-and-direction.md](modes-and-direction.md) (Operate and Read modes) |
| 14 pre-flight matrix | section 2 below |
| Appendix A install commands | taste-design-system-map section 2 |
| Appendix B canonical sources | taste-design-system-map section 4 (entry points only; deep URLs dropped: they were not re-verified and go stale; re-find from the entry points) |
| Appendix C Liquid Glass | taste-liquid-glass-and-honest-aesthetics (skeleton rewritten with tokens, not copied) |
| Frontmatter (`model: sonnet`, `effort: high`) | dropped: machine tier settings of the local copy, not content |
| "Marrow cookware" worked example names | dropped: an anecdote from the author's test runs; the rule it illustrated (spec-sheet alternatives) is kept |

## 2. Pre-flight matrix (source section 14), item by item

| Source checklist item | Held by |
|---|---|
| Brief inference declared; dials explicit; design system or labelled aesthetic; redesign mode and audit | taste-dials sections 1-2; taste-design-system-map section 5; taste-redesign-levers |
| Zero em dashes | gates-extended G19; taste-content-and-copy section 6 |
| Page theme lock; colour lock; shape lock | taste-type-color section 3 and 2 |
| Button contrast; CTA wrap; form contrast | taste-layout-and-cta section 6 |
| Serif discipline; palette trap; italic descender clearance | taste-type-color sections 1-2.1 |
| Hero fits; top padding; stack of four; eyebrow count; split header; zig-zag; duplicate CTA intent | taste-layout-and-cta sections 1, 4, 3, 6 |
| Logo wall logos only, under the hero, real marks | taste-imagery section 1; taste-layout-and-cta section 1 |
| Bento background diversity, rhythm, exact cell count | taste-layout-and-cta section 5 |
| Copy self-audit | taste-content-and-copy section 2 |
| Motion motivated; marquee limit; motion claimed equals shown; sticky-stack and pan skeletons; no scroll listener; reduced motion | taste-motion-patterns sections 1, 3-7 |
| Nav on one line and height; section-layout repetition; long lists; real images; no overlays on images; no photo-credit decoration | taste-layout-and-cta sections 2-3; taste-content-and-copy section 1 and 5; taste-imagery |
| No version footers, micro-meta sentences, hero bottom strips, floating top-right text, scoring bars, locale strips, scroll cues, version labels in the hero, section numbering, decorative dots, doubled row borders | gates-extended G66 and catalogue rule 25 for the decoration-text group; the rest in taste-content-and-copy section 5 (and section 1 for bars and borders) |
| Content density; quotes at most three lines | taste-content-and-copy sections 1 and 3 |
| Dark mode tokens tested in both modes | taste-stack section 6; pack responsive-dark-and-dataviz |
| Mobile collapse; `min-h-[100dvh]`; effect cleanup; empty, loading and error states; cards omitted; icon library; client leaves for motion | taste-layout-and-cta section 3 and 6; taste-stack sections 1-2 and 7 |
| No AI tells (Inter default, AI purple, three equal cards, Jane Doe, Acme, "Quietly in use at") | taste-type-color; pack reflex list; taste-content-and-copy sections 2, 4, 5 |
| Core Web Vitals plausibly met; one design system per project | taste-stack section 5; taste-design-system-map section 1 |

## 3. Where the taste skill and the pack disagree (pack wins, taste item kept as a default)

| Topic | Taste skill | Pack | Resolution |
|---|---|---|---|
| Eyebrows | allowed, at most one per three sections | none (floor item 15, tier D) | pack; the cap is a fallback when a brief pins eyebrows |
| Split section header | banned as default | allowed as one head-block layout | pack is owner; taste is a caution |
| Dual light and dark mode | mandatory for consumer pages | only when asked or already present | pack |
| Reduced motion | needed above motion level 3 | every animation | pack |
| Generated images | use a generation tool whenever available | only on request | pack |
| Placeholder photo URLs | use seeded placeholder service | never write URLs from memory; mark stand-ins | pack; draft-only exception recorded |
| Logo walls | open icon sets, invented monograms | owner's logos only | pack; icon sets only for real "built on" rows |
| Demo data | realistic, "messy" names and numbers | samples read as samples | both, by context (taste-content-and-copy section 4) |
| Layout family reuse | each family once per page | no more than two same neighbours | stricter form for portfolio and agency pages only |
| Stack | React, Next, Tailwind v4, Motion | tool-agnostic | taste stack is a greenfield default only |

## 4. Verdict

**Fully folded.** Every substantive rule is held in a pack file or marked `dropped` with a reason above. Nothing is only in the user-level copy except its frontmatter tier keys and the anecdotal names listed under "dropped". The user-level copy can be deleted after the orchestrator adds the pointer rows to `SKILL.md`; the local tier-policy entry (`design-taste-frontend` in `~/.claude/tools/skill-model-tiers/policy.json`) should be removed with it (the tool only prints a note otherwise).

## 5. Provenance (to be mirrored into `sources.md` by the orchestrator)

- **Source:** user-level skill `~/.claude/skills/design-taste-frontend/SKILL.md` (1,208 lines, no other files, no LICENSE file in the folder). The user's skills lock names it as installed from the GitHub repository `Leonxlnx/taste-skill`, path `skills/taste-skill/SKILL.md`, titled "tasteskill" inside. GitHub API metadata read on 2026-12-02: licence MIT, "Copyright (c) 2026 Leonxlnx" (licence text first lines only; repository content was not re-read online).
- **Author status:** third-party, not the user's own work.
- **Method:** the local copy was read in full; rules, thresholds and decision tables were **restated in the pack's own words**, code samples were re-implemented rather than copied, and no passage is reproduced verbatim. The MIT notice is therefore not required, and is acknowledged here as provenance. Thresholds from the source are marked taste defaults. No claim was re-verified online.
- **Not taken:** the author's block-library plan, anecdotes from his test runs, tier frontmatter, deep documentation URLs (stale-prone).

## 6. Trigger-eval lines (mirror into `trigger-evals.md`)

- Should trigger: "Set the variance, motion and density for this agency landing page and tell me what each setting changes." [`frontend-design-craft`]
- Should trigger: "Does this brief need Carbon or Fluent, or should we build our own styling?" [`frontend-design-craft`]
- Near miss: "Which component library should our whole product adopt, and how do we split frontends across teams?" Expected: `micro-frontends-architecture` for the split; this skill only for the look.
- Near miss: "The hero image makes LCP 4 seconds." Expected: `application-performance`.
