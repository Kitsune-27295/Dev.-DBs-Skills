---
topic: anime-rendering-conventions
scope: Industry-practice conventions of anime rendering (cel shading, lineart, highlights, flat vs gradient, compositing layer, effects drawing, key-visual and color-script practice) plus a sparse, evidence-gated matrix of three looks.
read_when: Deciding shading tone count, line treatment, highlight shapes, post-processing words, effects style and which era/look to specify in the prompt.
---
# Anime Rendering Conventions

Confidence note: this topic is almost entirely [I] (industry practice). Sources are mostly digital-painting tutorials (Clip Studio Paint official tips), trade interviews (Anime News Network) and film-analysis blogs (Tier B/C). No standards or peer-reviewed sources exist for it. Where a number is not in a source it is omitted.

## Contents
1. Definitions
2. Rules (2.1 shading, 2.2 lineart, 2.3 highlights, 2.4 flat vs gradient, 2.5 compositing, 2.6 effects, 2.7 key visual and color script, 2.8 look matrix)
3. Failure modes
4. Prompt translation
5. Verification checklist
Sources

## 1. Definitions
- **Cel shading**: filling a form with a few flat, uniform-color areas separated by crisp edges, instead of a continuous tonal ramp.
- **Base**: the unshaded local color of a surface. **Shadow tone (1st shadow)**: one flat darker color laid over the base. **2nd shadow**: an optional flat, still darker tone nested inside the first.
- **Hard threshold**: the edge between two tones is a sharp line, with no blend zone.
- **Lineart**: the drawn outline and detail strokes over the color. **Contour**: the outer silhouette line. **Inner line**: line for interior detail (folds, features).
- **Line weight**: stroke thickness; **taper**: stroke thinning toward one or both ends.
- **Satsuei (photography/compositing)**: the final digital stage where drawn layers, backgrounds and effects are merged and processed (glow, blur, grading, texture). It is the descendant of the film-camera stage of cel production.
- **Rim light (flat)**: a thin lit edge painted as its own flat shape, not a gradient.
- **Impact frame**: a single stylized drawing, often near monochrome, flashed for a very short time at a hit. **Smear**: a stretched drawing of a fast-moving part, used on one or two frames.
- **Color script**: a sequence of color/mood studies for a whole film or episode. **Key visual**: a single promotional illustration fixing the look and mood of a work.
- Lighting physics lives in light-and-shadow.md; material physics in materials-and-rendering.md; hue/value theory in color-theory.md.

## 2. Rules

### 2.1 Cel shading
1. [I] The style uses flat tone areas, not gradients. Sources: a Pixivision tutorial index describes cel shading as flat tones from the era of limited palettes; Clip Studio's anime-coloring article describes "shading without blending". Confidence: medium (two Tier C/B tutorial sources, not studio documents).
2. [I] Tone count is not standardized. One Clip Studio skin tutorial uses two shadow tones over the base (so up to 3 tones plus highlight) and sometimes blends between them; no source fixes a rule. Practical default: base + 1 shadow, optional 2nd shadow. Confidence: low.
3. [I] The shadow edge is hard: painting with an opaque pen tool keeps edges crisp, and soft airbrush is added sparingly (hair, cloth, cheeks). Clip Studio advises keeping airbrush gradients subtle.
4. [I] Shadow shapes are drawn following the light direction in the sketch and the form beneath (neck under jaw, under hair fringe, around eyes and nose, far side of limbs). A Clip Studio skin tutorial places the light at upper left and shadows opposite.
5. [I] Shadow tone is darker than the base; one tutorial deliberately paints the base brighter than the target color to leave room. No source in this set gives a hue-shift rule; for hue/saturation of shadows see color-theory.md. Sources disagree or are silent on whether shadow is a multiplied copy of the base or a separately chosen color: Clip Studio describes choosing shadow colors separately; Pixivision is silent. Do not assert either.
6. [I] Production uses a color specification sheet per character (base colors), with variant sheets per scene or time of day made by modifying a master sheet (ANN interview with a color designer; Sakugabooru pre-production article). Consequence: color of a given surface is constant within a scene; only the scene variant changes.

### 2.2 Lineart
7. [I] Outer contours are bolder than interior lines: bold holding lines give solidity and read as nearer; thin interior lines keep the contour dominant (Clip Studio line-art article). Same source: thicker strokes on the shadow side or in creases, thinner on the lit side. Confidence: medium (instructional source, digital illustration, not cel-production documentation).
8. [I] Taper strokes: thick-to-thin strokes that end in a thin tip are standard in inked drawing (Clip Studio). Source set gives no numeric taper ratios.
9. [I] Heavier lines pull attention or suggest nearness; faint thin lines push secondary elements back (two Clip Studio articles agree).
10. [I] Pixivision describes classic cel shading outlines as thick black. Colored or darkened-hue lines are common in modern digital finishing but no source in this set documents them; treat as unverified.
11. No source in this set relates absolute line width to image scale. Omitted.

### 2.3 Highlights
12. [I] Eye structure (Clip Studio eye tutorial): base iris fill; darker rim at the iris edge; the upper half of the iris darkened by a soft gradient; darker lower tone; pupil at center, partly darkened; highlights on a separate layer above the lineart, in pale tint rather than pure white, placed by light source. Highlight position (often upper side) defines gaze direction; removing it makes the eye look lifeless.
13. [I] Skin and hair highlights are painted like shadows: flat shapes on the lit side on their own layer (Clip Studio, two articles). Whitish for light skin, pale tint for darker skin.
14. Rim light as a flat separate shape, metal glints as hard star or streak shapes: no source in this set documents these. Omitted from rules; see materials-and-rendering.md for metal.

### 2.4 Flat color vs gradient
15. [I] Older cel production is flat by necessity (hand-mixed paint on acetate limited palette and consistency; ANN-forum/blog level source, one source). Airbrushed gradients in hand-painted cel work: widely asserted in fan and forum material, but no usable source was opened. Treat as unverified.
16. [I] Modern digital finishing keeps flat character tones but adds gradients mostly in the compositing stage (glow, sky, shadow depth; see 2.5).

### 2.5 Compositing / photography layer
17. [I] Satsuei merges characters, backgrounds, CG and effects and does color correction/grading, atmosphere (fog, fireworks) and CG-to-2D blending (ANN interview with a studio digital chief). It can build layered gradients inside dark shadows to suggest depth. Confidence: medium.
18. [I] Bloom, diffusion, lens flare and volumetric light are used as deliberate style devices in some cinematic anime (film-analysis article on one 2016 film); Animation Obsessive describes film-era glow as bloom (soft, often cool haze) and halation (red-orange fringe around bright sources). Two independent sources agree glow/bloom is a compositing-layer addition. Halation specifically: one source.
19. [I] Defocus blur with circular chromatic fringing on bokeh imitates real lenses (one film-analysis blog); deep focus in establishing shots (same source). Single source: weak.
20. [I] Grain/texture overlays: Animation Obsessive treats film grain as part of the glow look; Animenation attributes older-anime wear (dust, scratches, shifting alignment) to the physical film process. Digital modern finishing is cleaner.
21. [I] Restraint is also practiced: one director of photography avoids default diffusion filters, preferring sharp images, and keeps animator-drawn effect outlines instead of blurring them (ANN interview). Sources disagree on how much glow is desirable; style-dependent.
22. [I] Grading: unify characters and backgrounds with final-image color adjustment (ANN interviews); an S-curve, lifted-contrast, rolled-off highlight grade is described for one film (blog). Details: color-theory.md.

### 2.6 Effects drawing
23. [I] Effects (smoke, fire, energy) are drawn by specialist animators with recognizable personal shapes: smoke in scattered clusters with thin trailing strands; fire as fluid, flowing shapes (Sakugabooru, effects-animator profile).
24. [I] Impact frames are stylized, often monochrome, flashed briefly (Sakugabooru). Smear frames: stretched drawings on one or few frames during fast motion (several animation-education articles; not anime-specific). Speed lines: no usable source opened; omitted.
25. [I] Compositing makes effects interact with the scene: beams change exposure on nearby surfaces and smoke follows physical logic (ANN photography interview).

### 2.7 Key visual and color script
26. [I] The color designer sets the master palette to mood, defines exact color per element and compiles reference sheets; art boards fix mood for key situations (Sakugabooru pre-production; ANN interview).
27. [I] Character/prop colors must harmonize with backgrounds; mismatch results when roles are split across companies (Sakugabooru).
28. [C] Color script = per-scene mood/color progression across a work (general animation practice; no source opened for it, heuristic only). For a single image it implies: one dominant palette temperature, one accent.

### 2.8 Look matrix (evidence-gated)
Only cells corroborated by two independent sources are filled. "n/c" = not corroborated; do not assert.

| Parameter | (a) 1980s hand-painted cel, heroic | (b) 2020s high-contrast graphic | (c) digital composited cinematic |
|---|---|---|---|
| Shading | flat tones, few; no blending (2 sources, general cel style) | n/c | flat character tones kept; depth via compositing gradients (1 source: weak, omitted) |
| Edge | hard | n/c | n/c |
| Line | thick dark outline (1 source) -> n/c | n/c | n/c |
| Glow/bloom | n/c | n/c | bloom/diffusion/flare used (2 sources) |
| Defocus | n/c | n/c | camera-like blur (1 source) -> n/c |
| Grain/texture | film grain and wear (2 sources) | n/c | cleaner (1 source) -> n/c |
| Anatomy, metal | n/c (no source) | n/c | n/c |
Most distinguishing parameters (slender anatomy, mirror metal, angular line, flat black shadow shapes) have no corroboration; describe them in prose from other reference files, not from this matrix.

Cross-check 2026-12-12: one secondary source for angular linework and intense shadows (Bleach) and one trade interview for compositing-integrated 3D backgrounds (ufotable) were found, still below the two-source bar. The three-layer synthesis, its evidence and coherence rules live in style-dna.md.

## 3. Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Plastic airbrushed 3D look | Prompt asks for "soft shading", "realistic rendering" | Ask for flat tones, hard-edged shadow shapes, minimal gradient |
| Muddy gray shadows | Shadow described as "darker" only | Name a shadow tone family; see color-theory.md |
| Uniform line everywhere | No weight cue | Specify thicker outer contour, thin inner detail lines |
| Over-bloomed, washed image | Glow words stacked | One glow source plus clean drawn layer |
| Eyes dead or noisy | Highlight cluster missing or too many | One or two pale highlight shapes, placed by light direction |
| Photoreal blur on a cel image | "bokeh/DOF" applied to the character | Blur background only; keep drawn layer sharp |
| Era mix incoherent | Hand-painted-cel words plus 3D glow words | Choose one era in the prompt |

## 4. Prompt translation
| Intent | Phrasing |
|---|---|
| Cel shading | flat cel shading, two tones, hard-edged shadow shapes, no gradient blending |
| Shadow follows form | shadow shapes follow the light direction and under the jaw and hair |
| Line hierarchy | thick outer contour line, thinner interior detail lines, tapered stroke ends |
| Eye structure | layered iris with dark rim, pupil, one or two pale highlight shapes |
| Gaze | eye highlight placed on the light-facing side of the iris |
| Hair highlight | flat angular highlight band across the hair, painted as a separate shape |
| Rim light | thin flat rim-light shape along the shadow-side edge |
| Cinematic glow | soft bloom around bright sources, drawn layer kept sharp |
| Background blur | background defocus with soft circular bokeh, character in sharp focus |
| Old-cel texture | subtle film grain and faint dust, flat painted cel colors |
| Effects | hand-drawn smoke with scattered clusters and thin trailing strands |
| Impact | high-contrast impact frame, near-monochrome burst shapes |
| Grading | unified color grade, lifted shadows, gently rolled-off highlights |

## 5. Verification checklist
1. Does the prompt state a tone count and hard-edged shadows rather than "soft shading"?
2. Is there a line-weight hierarchy (outer thicker than inner)?
3. Are eye highlights specified as 1-2 shapes with a position, not as sparkle clutter?
4. Is only one era or look chosen (cel vs digital composited)?
5. Are glow/bloom words limited to one or two, tied to a stated light source?
6. Is defocus applied to background only, with the drawn subject sharp?
7. Does the prompt avoid claims this file marks n/c (e.g., specific line color, speed-line style)?
8. Is a single dominant palette plus one accent stated (key-visual practice)?

## Sources
- Simple Anime-style Coloring Techniques - https://www.clipstudio.net/how-to-draw/archives/162911 - B
- Paint Anime Eyes in 6 Steps - https://clipstudio.net/how-to-draw/archives/159611 - B
- Anime-Style Skin Coloring Tutorial - https://www.clipstudio.net/how-to-draw/archives/161037 - B
- Hints on How to Improve your Line Art and Line Quality - https://www.clipstudio.net/how-to-draw/archives/163108 - B
- Line art article (Clip Studio, archives 165695) - https://clipstudio.net/how-to-draw/archives/165695 - B
- 15 Cel Shading Tutorials - Learning the Basics - https://www.pixivision.net/en/a/2363 - C
- Anime Shading Tips and Tricks (Clip Studio Tips) - https://tips.clip-studio.com/en-us/articles/3044 - B (little usable content)
- Color design interview, Arisa Komatsu - https://www.animenewsnetwork.com/interview/2024-11-15/the-complicated-process-of-color-design-in-anime-an-with-nokotan-arisa-komatsu/.216975 - C
- Interview: Yuichi Terao, ufotable digital team - https://www.animenewsnetwork.com/feature/2018-01-10/interview-yuichi-terao-chief-of-ufotable-digital-team/.125658 - C
- SAO Alicization Director of Photography Kentaro Waki - https://www.animenewsnetwork.com/interview/2019-01-09/sword-art-online-alicization-director-of-photography-kentaro-waki/.140449 - C
- Dangerous Light (Animation Obsessive) - https://animationobsessive.substack.com/p/dangerous-light - C
- Your Name cinematography analysis (Color Culture) - https://colorculture.org/your-name-cinematography-analysis/ - C
- Ask John: Why Does Pre-Digital Era Anime Have an Aged Look? - https://www.animenation.net/blog/?p=26264 - C
- The Pre-Production of Anime #3: Design Work - https://blog.sakugabooru.com/2017/07/21/the-pre-production-of-anime-3-design-work/ - C
- Anime's Future: Kenta Yokoya - https://blog.sakugabooru.com/2017/11/30/animes-future-kenta-yokoya/ - C
- Demon Slayer Infinity Castle director/DP interview (Cartoon Brew) - https://www.cartoonbrew.com/anime/demon-slayer-infinity-castle-director-dp-interview-257634.html - C (no technical content found)
