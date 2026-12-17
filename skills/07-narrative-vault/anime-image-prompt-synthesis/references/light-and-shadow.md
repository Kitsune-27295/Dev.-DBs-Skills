---
topic: light-and-shadow
scope: How light reveals form, how its direction, quality, ratio and color are chosen, and how value structure and volumetric/glow effects are planned.
read_when: Deciding lighting setup, contrast level, light color, shadow treatment, glow/shafts and overall light-dark pattern of a prompt.
---
# Light and Shadow

## Contents
1. Definitions 2. Rules 3. Failure modes 4. Prompt translation 5. Verification checklist 6. Sources

## 1. Definitions
- **Highlight**: bright mirror-like reflection of the source on a glossy surface; absent on matte surfaces. Shape/material behaviour is in materials-and-rendering.md.
- **Light (center light)**: area of the form facing the source most directly.
- **Halftone**: lit zone where the surface turns progressively away from the source and darkens gradually.
- **Terminator**: the edge where lit surface turns to shadow. Abrupt with hard light, gradual with soft light.
- **Form shadow (core shadow)**: the unlit side of the form; the core shadow is its darkest band, along the terminator.
- **Reflected (bounce) light**: light returned from nearby surfaces into the form shadow. Always weaker than the main light.
- **Cast shadow**: shadow a body throws onto another surface. Has umbra (darkest core), penumbra (soft gradient edge). Blurrier farther from the caster.
- **Occlusion shadow (ambient occlusion)**: darkest value, in crevices and at contact points where little light of any kind arrives.
- **Key / fill / rim (back) light**: key = main source; fill = weaker source lightening shadows; rim = source behind the subject outlining its edge.
- **Lighting ratio**: key-side brightness vs fill-side brightness on the subject. Written key+fill : fill (ASC convention) or key : fill (common loose use); 1 stop = 2x.
- **Kelvin (K)**: correlated color temperature of a source. Low K = orange/warm light, high K = blue/cool light.
- **Notan**: abstract light/dark pattern (2-4 values) underlying a picture, independent of color and subject.
- **Chiaroscuro**: strong light-dark contrast used for composition or modelling; **tenebrism**: extreme form with heavy darkness surrounding a spot-lit subject.
- **Volumetric light**: light made visible by scattering in haze, dust or mist. **Veiling glare / bloom**: stray light adding a low-contrast haze around bright areas.

## 2. Rules
1. [F] Form reads through a value sequence: highlight (if glossy) > light > halftone > terminator > core shadow > reflected light > occlusion at contact. Order of the sequence is what makes a form look round.
2. [F] The reflected light stays darker than the darkest light-side value, and the lightest shadow value stays darker than the darkest lit value. Shadows never exceed the lit side (squinting shows this). Breaking it flattens form.
3. [F] Core shadow persists because the main light outweighs bounce; reflected light is weak. Strong bounce means a large bright neighbor surface.
4. [F] Hardness depends on apparent source size relative to the subject: a small or distant source gives hard light, a large or close source gives soft light. Direct sun (~0.5 degrees of sky) is hard; overcast sky is near shadowless.
5. [F] Diffusion only softens if the diffuser is large compared with the subject and sits away from the fixture; a small diffuser at the lamp changes little. Bouncing off a big surface also softens.
6. [F] Intensity from a point source falls with 1/d^2 (4 ft to 8 ft = one quarter). Soft/large sources fall off differently and the law is only exact for points. Close sources give a steep brightness gradient across a subject; distant ones give even light.
7. [F] Shadow edges blur with distance from the caster; contact edges are crisp, far edges soft. Penumbra width grows with source size.
8. [F] Outdoors, shadows are lit by sky (cool, indirect) while lit areas get warm direct sun; the effect is strongest at dawn and dusk, weaker at midday when the sun dominates. [C] Warm light / cool shadow is a convention that reverses (cool key, warm fill) for night or colored sources.
9. [C] Direction heuristics (not laws): front light = flat, few shadows, face features read by line/color; three-quarter (about 30-60 degrees off the view axis) = best balance of light, halftone and shadow; side (about 90 degrees) = strong form and texture, half the face lost; back/rim = silhouette and edge glow, front side in shadow unless filled; top = deep eye/nose sockets, dramatic; under = unnatural, associated with menace. Angle numbers are common teaching values, not measured.
10. [C] Lighting ratios (cinematography/portrait convention, ASC-style key+fill : fill; sources differ whether 2:1 is key:fill or total:fill): 1:1 flat, 0 stops; 2:1 about 1 stop, gentle; 4:1 about 2 stops, dramatic; 8:1 about 3 stops, stylized/noir; roughly 10:1 and higher, very moody. Verify the convention before quoting numbers.
11. [C] Three-point lighting: key at about 30-45 degrees to the side and above, fill opposite and weaker, rim behind and above to separate subject from background. A starting scaffold, adapted to the scene's real sources.
12. [F] Typical source temperatures (planetpixelemporium table, approximate): candle about 1900 K; 40 W tungsten 2600 K; 100 W tungsten 2850 K; halogen 3200 K; high noon sun 5400 K; direct sunlight about 6000 K; overcast sky 7000 K; clear blue sky up to about 20000 K. Sources disagree by several hundred K; treat as bands. Perceived color is relative to other lights in the scene.
13. [C] Complementary logic: pair a warm key with a cool fill/rim (or the reverse) for color separation; weaker light is better separated by temperature than by value. Palette rules live in color-theory.md.
14. [F] Occlusion is darkest where surfaces meet and in recesses (under chin, folds, ground contact); bounce adds color from the neighbor (a red surface tints nearby shadow red). Add bounce after setting main shadow shapes and keep it subtle.
15. [C] Value planning: reduce the picture to 3-5 values; let one value cover more than half the area; link darks (or lights) into a few big connected shapes. Fewer values = stronger structure. Squint test: blur detail and sort shapes into nearest value; a design that fails in grayscale will fail in color.
16. [C] Detail and gradation stay inside a value group; smooth blends use a narrow range. Detail that crosses groups breaks the plan.
17. [C] Chiaroscuro: contrast of lit vs dark masses organizes the image; tenebrism: dark surrounds a small lit focus. High ratio plus dark surround pushes attention to the lit area.
18. [F] Volumetric shafts need a scattering medium (haze, dust, fog, mist; Tyndall effect: particles at least wavelength-size scatter light, making the beam visible). Shafts are nearly parallel but appear to fan out from the source by perspective. Low sun on long air paths scatters blue away, so shafts look orange/red. Shafts are visible only against darker surroundings and need occluders/gaps to shape them.
19. [F] Bloom/glow is veiling glare: stray light lowers contrast near bright regions and washes out faint detail beside them. Strong bloom therefore also lifts nearby blacks and softens edges. [C] In painting and anime, glow is an added soft halo and color spill, applied on top of a finished render.
20. [F] Emissive sources light surrounding surfaces in their own color, strongest on nearest planes, falling off with distance (rule 6); the source itself is the brightest value, often clipped to white with colored halo.
21. [I] Anime cel work simplifies tone into 2-3 hard-edged steps (light, shadow, sometimes deeper shadow) with shapes following the terminator; sources are production-style guides and blogs, low confidence. Details in anime-rendering-conventions.md.

## 3. Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Flat, sticker-like figure | Front light, ratio near 1:1, no halftone | Move key to three-quarter side/above; state shadow side |
| Shadow side lighter than lit side | Fill/bounce too strong, shadows color-lightened | Keep shadow value below light; weaken fill |
| Light seems to come from several directions | Multiple unrelated highlights/rims without sources | Name one key; justify rims as specific secondary sources |
| Muddy, blotchy values | Too many value groups, equal areas | Pick 3-5 values, one dominant |
| Shadows pure black, dead | No bounce/ambient | Add reflected light and colored shadow, keep darker than light |
| Rim light pasted on, wrong color | Rim ignores any source in scene | Tie rim to a visible lamp, sky or fire color |
| Fog shafts without cause | No occluder or gap, no haze | Add window/foliage gaps and visible haze particles |
| Glow kills detail | Bloom over whole frame | Limit to emissive areas; keep subject edges sharp |
| Wrong-looking night | Warm key, same ambient as day | Use cool ambient, warm local practical sources |
| Soft shadow edges on a "hard sun" scene | Prompt mixes "soft diffused" and "harsh sun" | Pick one source size; keep terminator hardness consistent |

## 4. Prompt translation
| Intent | Phrasing (<= 15 words) |
|---|---|
| Form-revealing default | three-quarter key light from upper left, soft shadow on right cheek |
| Hard sunlight | small hard sun, crisp cast shadows with sharp edges |
| Soft light | overcast diffuse light, soft gradual shadows, no hard edges |
| Strong contrast (4:1-8:1) | high contrast, deep shadow side, only one bright key light |
| Low contrast | even soft fill, gentle shadows, lifted shadow side |
| Rim separation | thin bright rim light on hair and shoulder edge from behind |
| Side drama | hard side light, half of face in shadow |
| Top light menace | overhead light, dark eye sockets, shadow under brow |
| Under-light | light from below, upward shadows on face, eerie |
| Warm key / cool fill | warm orange key light, cool blue shadows and rim |
| Candle/firelight | warm flickering firelight, dim orange glow, dark surroundings |
| Moonlit | cool blue moonlight, pale highlights, deep blue shadows |
| Bounce color | red cloth tints the underside of the chin with warm reflected light |
| Contact darkening | dark contact shadow where feet meet ground |
| Chiaroscuro/tenebrism | single spotlight on face, rest dissolving into black |
| Value plan | simple big shapes, three values, dominant dark mass, clear light focus |
| Light shafts | sunbeams through window gaps, dust in air, visible light shafts |
| Glow | soft bloom around bright lamp, faint halo, edges still sharp |
| Emissive spill | glowing blue crystal casting blue light on nearby face and hands |
| Cel simplification | hard-edged two-tone shadow shapes following form, no soft gradients |

## 5. Verification checklist
1. Is there exactly one named key light with a direction (and optional named rim/fill)?
2. Is light quality (hard/soft) stated once and consistent with the source (sun vs overcast)?
3. Is the shadow side described as darker than the lit side, not just recolored?
4. Does the light color match its source (warm candle/tungsten, cool moon/sky) and any colored rim/fill have a cause?
5. Is the contrast level stated (low / medium / high) consistent with the mood?
6. Are volumetric shafts or glow given a cause (haze, window gaps, emissive object)?
7. Are there 3-5 value masses with a clear lit focus rather than uniform brightness?
8. Is hard-edged cel-style tone simplification stated if the render is flat cel, and soft gradients avoided?

## Sources
- Elements of Light and Shadow (notes) - https://www.proko.com/course-lesson/elements-of-light-and-shadow/notes - B
- Looking at Light: The Anatomy of a Shadow - https://www.sessions.edu/notes-on-design/looking-at-light-the-anatomy-of-a-shadow/ - B
- Color Theory Part 9: The Anatomy of Shadows - https://muddycolors.com/2022/07/color-theory-part-9-the-anatomy-of-shadows - B
- Shot Craft: Light Quality 101 (ASC) - https://theasc.com/articles/shot-craft-light-quality-101 - B
- Lighting Ratios (StudioBinder) - https://www.studiobinder.com/blog/lighting-ratios/ - B
- Light color temperatures (Planet Pixel Emporium) - https://www.planetpixelemporium.com/tutorialpages/light.html - C
- Notan (Virtual Art Academy) - https://www.virtualartacademy.com/notan/ - B
- The Tyndall effect (Univ. of Bristol) - https://www.chm.bris.ac.uk/webprojects2002/pdavies/Tyndall.html - A
- Chiaroscuro (Wikipedia) - https://en.wikipedia.org/wiki/Chiaroscuro - C
- Veiling glare (Wikipedia) - https://en.wikipedia.org/wiki/Veiling_glare - C
- Crepuscular rays (Wikipedia) - https://en.wikipedia.org/wiki/Crepuscular_rays - C
