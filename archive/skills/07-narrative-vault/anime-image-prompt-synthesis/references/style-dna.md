---
topic: style-dna
scope: The Style prompt: the three-layer style synthesis (Saint Seiya lineage, Bleach TYBW, ufotable): what each layer contributes, how well each claim is evidenced, one-paradigm coherence rules, by-name and name-free phrase banks.
read_when: Building or repairing the style block, a model refuses franchise names or reproduces franchise characters, the user asks to change a layer, or the render mixes eras.
---
# Style DNA

Confidence note: style descriptions of commercial anime rest on trade interviews and secondary articles (tier C). The layers are prompt choices, not documented studio standards. Where this file says "uncorroborated", describe the trait in prose and do not claim it as fact.

## Contents
1. Rendering paradigm
2. Layers and evidence
3. Coherence rules
4. Phrase bank
5. Verification checklist
Sources

## 1. Rendering paradigm
All three layers render in one paradigm: **modern digital cel with a composited FX layer**. Characters are flat tones with hard-edged shadow shapes and sharp lineart; glow, volumetric light, particles, bokeh and grade live on top. Words from other paradigms (airbrushed gradient skin, soft realistic shading, photographic or 3D-render finish) break the style and are covered by the negative.

## 2. Layers and evidence

| Layer | Claim used in prompts | Evidence status |
|---|---|---|
| 1 Saint Seiya lineage | Slender heroic proportions, elegant faces, flowing layered hair | The 1986 series was designed by Shingo Araki and Michi Himeno together; sources credit Araki with dynamic drawing and Himeno with elegant, soft features. Corroborated, tier C. |
| 1 | Mirror chrome with star glints | Uncorroborated [I]. Kept as a prompt choice; materials-and-rendering.md rules 9 to 15 govern how to paint it. |
| 1 | "Modernized" | Araki died 2011-12-01; his last Saint Seiya work was the Hades Chapter OVAs (2002 to 2008). "Modernized" therefore means a contemporary digital finish of that lineage, not recent Araki art. |
| 2 Bleach TYBW | Angular linework, intense black shadows, sparse backgrounds | One 2026 secondary source describes these as Kubo's hallmarks. Below the two-source bar in anime-rendering-conventions.md; use as prose. Studio Pierrot as producer: corroborated. |
| 2 | Colored rim light on the silhouette | Uncorroborated [I]; justified physically by light-and-shadow.md rule 13, so tie it to a source. |
| 3 ufotable | Digital compositing, 3D backgrounds lit so characters blend in | Corroborated by an ANN interview with ufotable's director of photography (2018). |
| 3 | Glow, bloom, volumetric light, particles | Bloom and diffusion as compositing-layer devices: two sources (anime-rendering-conventions.md rule 18). Particles: uncorroborated. |

## 3. Coherence rules
1. One paradigm (section 1). No "soft shading", "realistic rendering", "oil painting".
2. Chrome is cel-painted: two or three hard-edged tone bands reflecting the palette's sky and ground, one star glint on the brightest specular only.
3. Black shadow shapes keep a hue tint and stay readable (a reflected-light sliver in the core shadow); pure black only in the deepest cast and core shapes.
4. Glow comes from named emissive sources and sits in the compositing layer: halo around the source, character lineart stays sharp.
5. Bokeh and defocus apply to the background only.
6. Rim light is the complement of the key or the color of a visible source.
7. Each descriptor appears once; do not repeat layer vocabulary across the prompt.

## 4. Phrase bank

Name-free (default for Midjourney and tag models):
- Layer 1: slender heroic proportions, elegant refined face, intense eyes, long flowing layered hair, mirror-polished chrome painted as hard-edged reflection bands with one star glint
- Layer 2: razor-sharp angular lineart, hard-edged pitch-black cel shadow shapes, high-contrast chiaroscuro, thin colored rim light, sparse simple background
- Layer 3: cinematic digital compositing, volumetric light shafts, glowing energy particles, soft background bokeh with the character sharp, unified color grade

By name (prose family): use the skeleton in SKILL.md; keep the originality lock ("character design, outfit and weapons are 100% original").

Tag form: `cel shading, hard shadow, sharp lineart, thick outline, rim light, volumetric light, depth of field, glowing particles, chrome, key visual`

## 5. Verification checklist
0. Does the Style contain only rendering words (no subject, pose, setting, specific color, camera)?
1. Is exactly one rendering paradigm described?
2. Does each layer appear once and own only its own contribution?
3. Is chrome described as bands plus a single star glint, not gradients everywhere?
4. Is glow tied to a source, with the character kept sharp?
5. Are franchise names absent for Midjourney and tag models, and no characters named anywhere?
6. Is the originality lock present in the prose family?

## Sources (retrieved 2026-12-12)
- Shingo Araki, Wikipedia: https://en.wikipedia.org/wiki/Shingo_Araki - C
- Mike Toole, "Saint Shingo" (ANN, 2011): https://www.animenewsnetwork.com/the-mike-toole-show/2011-12-04 - C
- Listal, Shingo Araki (Araki and Himeno duo): https://www.listal.com/shingo-araki - C
- IMDb, Michi Himeno trademark note: https://www.imdb.com/name/nm0385393 - C
- Hypebeast, Tite Kubo cover story (2026-10): https://hypebeast.com/2026/10/tite-kubo-bleach-hypebeast-magazine-issue-38-cover-story - C
- ANN, Interview: Yuichi Terao, ufotable digital team (2018): https://www.animenewsnetwork.com/feature/2018-01-10/interview-yuichi-terao-chief-of-ufotable-digital-team/.125658 - C
