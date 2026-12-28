---
topic: materials-and-rendering
scope: How surfaces (metal, skin, hair, fabric, glass, water, emissive FX) reflect, transmit and emit light, and how to describe that visibly in a prompt.
read_when: Choosing material wording, highlight type and size, reflection content, fold structure, transparency and glow cues, or edge hardness for any object or character in a prompt.
---
# Materials and Rendering

## Contents
1. Definitions
2. Rules (2.1 Reflection basics, 2.2 Metal vs dielectric, 2.3 Chrome, 2.4 Skin, 2.5 Hair, 2.6 Fabric, 2.7 Glass/gem/water, 2.8 Emissive, 2.9 Edges)
3. Failure modes
4. Prompt translation
5. Verification checklist
Sources

Out of lane: cel-shade steps and lineart go to anime-rendering-conventions.md; global light setup goes to light-and-shadow.md; hue/value choices go to color-theory.md.

## 1. Definitions
- **Diffuse**: light that enters a surface, scatters, exits in all directions. Carries the body color. Soft, view-independent.
- **Specular**: light mirrored at the surface. Takes the light's color (dielectrics) or the metal's tint (conductors). Depends on viewer position.
- **Roughness**: micro-surface disorder. Low = small, tight, bright highlight; high = wide, dim, soft highlight. Same total energy, different spread.
- **Fresnel**: reflection strength rises as the viewing angle nears grazing (surface edge-on to the viewer).
- **F0**: base reflectance when viewed head-on, as a fraction (0.04 = 4%).
- **Conductor**: metal. **Dielectric**: non-metal (skin, cloth, plastic, glass, water, gems, wood).
- **SSS (subsurface scattering)**: light entering translucent material, spreading inside, leaving nearby.
- **Anisotropic highlight**: stretched highlight across a fibre/brushed surface, perpendicular to the grain direction.
- **Tension point**: spot where fabric is pulled or pinned (joint, belt, clasp) and from which folds radiate.
- **Emissive**: surface that is itself a light source. **Bloom**: soft halo of scattered light around very bright areas.
- **Lost edge / found edge**: boundary that dissolves into its neighbour / one that is crisp again further along.

## 2. Rules

### 2.1 Reflection basics
1. [F] Smooth surface -> small, bright, sharp highlight; rough surface -> larger, dimmer, softer one. Highlight size is the main roughness cue. (Learn OpenGL PBR; Adobe PBR Guide)
2. [F] Reflection strengthens toward grazing angles, so silhouettes of rounded objects show a lighter reflective rim, even on matte-ish dielectrics. A rim/edge glow is therefore physically plausible only when light or bright environment is behind or beside the object. (Learn OpenGL; Clip Studio transparent-materials article)
3. [F] Head-on, most dielectrics reflect little; surface looks like its diffuse color. Do not paint a strong mirror reflection on the face-on part of a plastic, skin or cloth surface.
4. [C] One material per surface needs three decisions: base color, highlight size/sharpness, highlight color. State all three when the material matters.

### 2.2 Metals vs dielectrics
5. [F] Typical dielectric F0 is about 0.04 (4%); common range 0.02-0.05, liquids 0.02-0.04, gemstones about 0.05-0.17. (Adobe PBR Guide; Learn OpenGL gives 0.04 and "below ~0.17")
6. [F] Metals reflect roughly 70-100% and tint the reflection with the metal's own color (gold reflects warm, silver neutral). Their reflections carry the color; they show no separate diffuse body color. (Adobe PBR Guide; Learn OpenGL)
7. [F] Consequence: a dielectric has colored body + white/light-colored highlight; a metal has no body color, only tinted reflections of its surroundings. Dark metal shadow areas are dark reflections, not "shaded gold paint".
8. [F] Dirt, oxidation, paint and wear on metal behave as dielectric patches: matte, body-colored, no mirror. Worn/painted metal armor is therefore two materials. (Adobe PBR Guide: oxidized metal lowers toward dielectric)

### 2.3 Polished chrome / mirror metal (2D)
9. [C] Paint chrome as a mirror wrapped on the form: it shows a distorted environment, usually as bands and loops, not fine detail. (Clip Studio chrome tutorial; heuristic)
10. [C] Horizon split: the reflected ground/sky boundary is a line that curves around the form; place reflected silhouettes (trees, buildings, rooms) along it. Disagreement: sources vary on how dark the ground half is; tune per scene.
11. [C] Contrast is extreme: near-white accents beside very dark values, often with a crisp edge that then softens. Deepest darks sit in crevices and faces turned from the light.
12. [C] The reflected palette equals the environment palette (warm sky, cool ground, colored lights), tinted by the metal color. Chrome with no environment colors reads as gray plastic.
13. [C] Each separate part reflects a different slice of the environment; break complex pieces into planes/cylinders with separate horizon splits.
14. [F] Star/cross glints: spikes come from diffraction at an aperture or support structures in the optics, not from the object. A camera aperture with n blades gives n spikes if n is even, 2n if odd; small apertures give more pronounced stars. (Wikipedia Diffraction spike; SLR Lounge) So a starburst on a tiny sharp specular is a photographic/lens convention applied to the brightest point; keep it on the single brightest specular only.
15. [C] Add highlights last: a large soft main reflection plus smaller sharp accent from bounced light near an edge.

### 2.4 Skin
16. [F] Skin is translucent: light scatters under the surface, so the light-to-shadow transition runs warm (orange-red) and shadows stay saturated, not gray. Backlit thin parts (ears, fingers, nose edge) glow warm. (Clip Studio "Science of Skin Tone")
17. [F] Skin highlights are soft and subtle, not mirror-sharp; oily areas (forehead, nose bridge, cheekbone, lower lip) can be a little sharper. Oil-specific claim: source did not cover it; treat as [C].
18. [C] Highlight color follows the light source (start from skin tone, push toward white, then toward the light hue). Shadow color is a tinted dark with bounced light from sky/ground, not black.
19. [C] Place specular on convex planes facing the light: forehead, nose tip, cheekbone, lip center, shoulder. Keep it off cheeks in matte makeup-free styles if the intent is "soft/matte skin".

### 2.5 Hair
20. [F] Hair fibres are semi-transparent cylinders with scaly surface; measured hair shows multiple specular highlights, which simple single-highlight models miss. (Marschner et al. 2003, abstract) Practical reading: a primary highlight (light colored) plus a secondary, colored and shifted highlight toward the root or tip. Source abstract does not give placement or color; the rest is [C].
21. [F] Highlight is a band running across the hair mass, perpendicular to fibre direction, curving with the head volume (anisotropic). (Kajiya-Kay/Marschner line of work, via the paper's abstract)
22. [C] Describe hair as clumps (4-8 large lock shapes per side) with finer strand lines inside, layered front to back; highlight band breaks wherever clumps part.
23. [C] Tips and thin edges are translucent and take the backlight or background color; roots and inner layers are darkest (occlusion).

### 2.6 Fabric
24. [C] Fold names (heuristic taxonomy from art instruction, not law; sources list slightly different sets: Proko lists pipe, diaper, half-lock, spiral, compression, flag, inert; others add zigzag and drop):
| Fold | Cause | Look |
|---|---|---|
| Pipe | Cloth hanging from one or two tension points | Tubes, cylinder cross-section, parallel |
| Diaper | Cloth hung from two separated points, sagging between | Curved, radiating from points, U-shaped sag |
| Spiral | Cloth wrapped around a twisting limb/torso | S-curve running around the form |
| Half-lock | Limb bends and cloth bunches at the joint | Bent-knee crease, V/Y pattern, one-sided |
| Zigzag | Fabric compressed along a bent limb, alternating | Z-shaped stack of short folds |
| Drop | Cloth hanging freely from a support, little tension | Soft heavy hang, ends in a curve |
| Inert | Cloth at rest, little structure | Small, low-contrast wrinkles |
(Proko lessons confirm: tension points, gravity and movement generate folds; spiral folds follow an S-curve through anatomical tension points.)
25. [F] Gravity pulls folds downward from supports; motion/wind adds direction-of-travel streaks and trailing edges. Tight cloth shows few, small folds; loose cloth shows large, deep ones.
26. [C] Fold density is highest at tension points (elbow, knee, waist, strap), thinning with distance.
27. [C] Material read by fold + sheen: **matte cloth** = soft broad shading, no highlight; **leather** = stiff, few large rounded folds, tight sharp small highlights at fold crests; **silk/satin** = long smooth folds, elongated bright sheen bands that shift with fold angle, deep contrasts; **heavy wool/canvas** = fat rounded folds; **thin cotton** = many small sharp folds.

### 2.7 Glass, gems, water
28. [F] Seen-through content is bent and distorted; keep the outer silhouette crisp while interior edges are softer or partly lost. (Clip Studio transparent-materials)
29. [F] Thick regions (rims, edges) pass less light, so edges are darker or more saturated; thin/flat face-on regions look clearest. Grazing angles add a lighter Fresnel reflection rim.
30. [F] The main specular on glass sits where it would on an opaque sphere with the same light; light may also focus into a bright caustic pattern on nearby surfaces or inside the cast shadow.
31. [F] Water seen from low angle reflects more toward the horizon and is clearer nearby (Fresnel). Water surface = reflection + refracted view; submerged parts shift and distort at the waterline.
32. [C] Gems: F0 higher than most dielectrics (about 0.05-0.17); show facets as hard-edged value planes, a bright sharp point highlight, internal color gradient darker at depth, colored light spill on neighbours.

### 2.8 Fire, energy, glow
33. [F] Emissive surfaces are brightest at the core and cool/shift in hue and value toward the edge; the glow falls off gradually, not as a flat outline. Color-by-temperature specifics belong in color-theory.md.
34. [F] Bloom is a local halo of scattered light around very bright areas, strongest around bright sources on dark backgrounds. (Dehancer bloom article, photographic origin)
35. [C] An emitter casts colored light onto nearby surfaces and rims objects in front of it with its hue; contact surfaces brighten, far side stays in ambient color. If nothing nearby takes the color, the glow looks pasted on.
36. [C] Keep the core nearly white or desaturated (overexposed), saturating outward; smoke/sparks/embers are small, dark-to-bright points that gain hue near the source.

### 2.9 Edge control
37. [F] Hard edges draw attention and advance; soft edges recede. Use strongest contrast and sharpest edges at the focal point. (artstudiolife edges article, Tier B)
38. [C] Lost-and-found: let edges between similar values dissolve (shadow side of a form into background) and restore them where contrast rises. Alternation moves the eye and suggests form.
39. [C] Materials map to edge behavior: metal and glass = hard crisp reflections and silhouette; skin and cloth = softer interior transitions; glow, fog, fur = soft or lost outer edges.

## 3. Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Everything looks plastic or oily | Same sharp highlight on skin, cloth, metal | Assign highlight size per material; matte skin and cloth get soft or no highlight |
| "Gold" armor looks yellow paint | Diffuse shading used on metal | Write reflected environment, dark and bright bands, warm tint |
| Chrome looks gray | No environment palette or horizon split | Name sky/ground colors and reflected shapes |
| Starbursts everywhere | Applied to all highlights | Limit to one or two brightest specular points |
| Metal and "matte" requested together | Contradictory roughness | Choose brushed (anisotropic, medium roughness) or polished |
| Glow looks stuck on | No light cast on neighbours, no falloff | Add colored spill, rim light, gradient halo |
| Hair is flat or one mass | Single highlight, no clumps | Add band highlight, 4-8 clumps, translucent tips |
| Cloth folds look random | No tension points or gravity | Name support points and fold type |
| Glass is opaque white | No dark thick edge, no refraction | Dark rim, distorted background, small sharp specular |
| Skin looks gray or dead | Shadows desaturated | Warm saturated shadow edge and tinted bounce |

## 4. Prompt translation
| Intent | Concrete English prompt phrasing |
|---|---|
| Polished chrome | mirror-polished chrome reflecting a bright sky above a dark horizon line |
| Reflection with environment palette | reflections of warm orange sunset and cool blue ground tint on the metal |
| Brushed metal | brushed steel with stretched horizontal highlight streaks, medium glossiness |
| Gold | polished gold with warm yellow reflections, no flat painted yellow surface |
| Worn painted metal | chipped paint over bare metal, matte painted areas, shiny scratched edges |
| Sharp glint | tiny sharp white specular point with a four-point star glint |
| Matte skin | soft matte skin with faint highlights on nose tip and cheekbones |
| Skin glow | warm reddish transition between light and shadow on skin, glowing thin ear edges |
| Hair sheen | glossy hair with a curved highlight band across the crown, separate strand clumps |
| Translucent hair | translucent hair tips catching backlight, darker roots |
| Silk | long smooth folds with elongated bright satin sheen bands |
| Leather | stiff leather with sharp small highlights on fold crests and edges |
| Matte cloth | soft matte fabric, broad soft shading, no highlights |
| Fold logic | pipe folds hanging from the shoulder, half-lock creases at the bent knee |
| Wind cloth | cloth streaming sideways with diagonal folds from the pinned shoulder |
| Glass | clear glass with dark thick rim, distorted background, small sharp highlight |
| Water | clear shallow water in front, mirror reflections toward the horizon |
| Gem | faceted gem with hard-edged planes, bright white sparkle points, color gradient inside |
| Fire/energy | white-hot core fading to saturated color at the edges, soft bloom halo |
| Light cast | glowing light casting colored rim light and warm spill on nearby surfaces |
| Edge control | sharp edges at the face, edges dissolving softly into shadow elsewhere |

## 5. Verification checklist
1. Does each important material have a stated highlight type (sharp, soft, none, band, star)?
2. Are metals described by reflected environment and tint rather than body color?
3. Do skin shadows have a warm, saturated transition rather than gray?
4. Is any glow paired with color spill or rim light on nearby objects?
5. Are there no contradictory pairs (matte + mirror-polished, soft + razor-sharp reflections on one surface)?
6. Are starburst glints limited to the brightest points?
7. Do fabric descriptions name a tension point, fold type or sheen, not just "folds"?
8. Is the sharpest edge contrast reserved for the focal area?

## Sources
- Learn OpenGL, PBR Theory - https://learnopengl.com/pbr/theory - B
- Adobe Substance 3D, The PBR Guide Part 2 - https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2 - B
- Marschner et al., Light Scattering from Human Hair Fibers (abstract page) - https://graphics.stanford.edu/papers/hair/ - A
- Clip Studio Tips, Techniques for Painting Chrome - https://tips.clip-studio.com/ja-jp/articles/2018?org=1 - B
- Clip Studio Tips, The Science of Skin Tone for Artists - https://tips.clip-studio.com/es-es/articles/4437?org=1 - B
- Clip Studio Tips, Transparent Materials - https://tips.clip-studio.com/es-es/articles/3467?org=1 - B
- Proko, A Review of the 7 Folds - https://www.proko.com/lesson/a-review-of-the-7-folds - B
- Proko, Spiral Folds - https://www.proko.com/lesson/spiral-folds - B
- Art Studio Life, Edges in Painting - https://artstudiolife.com/edges-in-painting/ - B
- Diffraction spike - https://en.wikipedia.org/wiki/Diffraction_spike - C
- SLR Lounge, Diffraction, Aperture, and Starburst Effects - https://slrlounge.com/diffraction-aperture-starburst-effects/ - C
- Dehancer, Bloom: what it is and how it works - https://www.dehancer.com/learn/articles/bloom-how-it-works - C
