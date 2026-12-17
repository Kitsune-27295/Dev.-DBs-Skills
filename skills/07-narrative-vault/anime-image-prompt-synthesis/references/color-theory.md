---
topic: color-theory
scope: Perceptual color attributes, mixing models, harmony schemes, temperature, contrast types, palette budgeting, shadow/light color, grading, mood evidence and legibility.
read_when: Choosing palette, hue relationships, saturation budget, value structure, color grading and accessibility wording of an image prompt.
---
# Color Theory for Prompting

## Contents
1. Definitions
2. Rules
3. Failure modes
4. Prompt translation
5. Verification checklist
Sources

## 1. Definitions
- **Hue**: the color family (red, yellow, green...). Measured as an angle around a wheel.
- **Value / lightness**: how light or dark a color is, independent of hue. Munsell value runs 0 (black) to 10 (white). CIELAB L* runs 0 to 100.
- **Chroma**: distance from neutral gray. Munsell chroma has no fixed ceiling; the achievable maximum depends on hue and value.
- **Saturation**: colorfulness relative to the color's own lightness. Used loosely by artists; in HSL/HSV it is a device-dependent formula. In this file "chroma" = perceptual intensity, "saturation" = the slider or the common-language word.
- **Munsell system**: hue/value/chroma solid built from measured visual response. Its solid is irregular because max chroma differs per hue and value (light yellow reaches far higher chroma than light purple).
- **CIELAB / LCh**: L* lightness, a* (green to red), b* (blue to yellow). LCh is its polar form: C* chroma, h° hue angle (red about 0°, yellow 90°, green 180°, blue 270°). The perceptual reference for this file.
- **HSL / HSV**: RGB re-expressed as hue, saturation, lightness/value. Convenient, not perceptual.
- **Additive mixing (RGB)**: lights summed; R+G+B gives white. Screens, stage light.
- **Subtractive mixing (CMY / pigment)**: media absorb light; more mixing gives darker, duller results. Print, paint.
- **RYB wheel**: red-yellow-blue primaries; a teaching approximation of subtractive mixing for paint.
- **Wheel convention used below**: hue angles are offsets on a 360 degree wheel. Fixed RGB wheel: red 0, yellow 60, green 120, cyan 180, blue 240, magenta 300. On an RYB art wheel the same offsets apply but the named hues sit differently (see rule 3).
- **Color temperature**: (a) physical: a light's Kelvin value; (b) artistic: perceived warm vs cool of a hue relative to its neighbors.
- **Local color**: the object's own surface color under neutral light. **Reflected color**: color bounced from a nearby surface into shadow.
- **Split toning**: tinting shadows and highlights with different hues in grading.

## 2. Rules
1. [F] HSL/HSV are not perceptually uniform. Pure yellow and pure blue can have identical HSL "L" yet yellow looks far lighter (blue carries roughly 10% of white's luminance in sRGB). Reason about value in L* or luminance, never HSL L. CIELAB is itself imperfect, notably poor in blues, and omits the Helmholtz-Kohlrausch effect (saturated colors look brighter than gray of equal luminance). Oklab is reported more uniform.
2. [F] Max chroma varies by hue and value. Yellows peak at high value; blues and purples peak at low-mid value. A "vivid pale purple" or "vivid dark yellow" cannot exist; asking for it yields mud. Match chroma to value per hue.
3. [F] RYB is scientifically obsolete as a mixing model: it does not satisfy the definition of complementary (a pair mixing to neutral). CMY is more accurate for gamut and intensity. [C] RYB remains the common art-school wheel; treat its complements (red-green, blue-orange, yellow-purple) as teaching pairs, not physics. RGB light: complement of red is cyan, of blue is yellow, of green is magenta.
4. [F] Subtractive mixing darkens and desaturates; additive mixing lightens. Glowing effects (energy, fire, magic) read as additive: the core goes toward white, the hue lives in the falloff.
5. [C] Harmony schemes (offsets from a base hue, wheel degrees, source: color-scheme references). These are heuristics, not laws:
   | Scheme | Hue offsets | Fits |
   |---|---|---|
   | Monochromatic | 0 (one hue; vary value and chroma) | calm, unified, atmospheric or flashback mood |
   | Analogous | 0, +30, -30 (up to about 60 either side in loose use) | cohesive scenes sharing one temperature, low conflict |
   | Complementary | 0, 180 | maximum hue conflict; hero vs environment; strong focal pop |
   | Split-complementary | 0, 150, 210 | complementary punch with less tension |
   | Triadic | 0, 120, 240 | vivid balanced variety; needs one dominant |
   | Tetradic rectangle | 0, 60, 180, 240 | rich palette; one hue must dominate |
   | Tetradic square | 0, 90, 180, 270 | rich palette; hardest to balance |
6. [C] Scheme is applied to the large areas. Skin, metal and white/black neutrals sit outside the scheme and do not break it.
7. [F] Warm/cool is relative. A hue reads warm or cool only against its neighbors (a green-leaning red is cooler than an orange-leaning red). Physical light is inverted from the artistic words: low Kelvin (about 1,850 K candle/sunset, 2,400 K incandescent, 2,700-3,000 K warm lamp) is orange; high Kelvin (5,000-6,500 K daylight/overcast, higher for blue sky) is blue-white. Light colors are in light-and-shadow.md.
8. [F] Simultaneous contrast: a color's appearance shifts toward the complement of its surround, and a gray looks lighter next to a dark one. Whether the cause is physiological or psychological is debated; both seem to contribute. Practical result: the same patch looks different on different backgrounds; neutrals beside strong hues pick up the opposite tint.
9. [C] Itten's seven contrasts are a teaching taxonomy: hue, light-dark, warm-cool, complements, simultaneous, saturation, extension (relative area). Treat as a checklist of ways to create difference, not as measured perceptual categories. Of the seven, light-dark (value) has the strongest perceptual footing for legibility; extension is the basis of area budgeting (rule 11).
10. [F] Value carries form and readability; hue and chroma carry mood and grouping. The image must read in grayscale. Check by converting to luminance: figure/ground separation, focal point and shapes must survive.
11. [C] Area budgeting: dominant about 60%, secondary about 30%, accent about 10%. A decorator's heuristic with no perceptual measurement behind it; use as a starting ratio, vary freely. [C] Reserve the highest chroma and the strongest value contrast for the focal point; keep surroundings lower in chroma. Limited palettes (about 3-5 named hues plus neutrals) look designed; more hues need more control.
12. [C] Chroma attracts attention by contrast with its surround, not by absolute level: a small saturated patch in a muted field draws the eye; the same patch in a saturated field disappears.
13. [C] Shadows are rarely just darker local color. Common painter practice shifts shadow hue toward the opposite temperature of the light (warm key light, cool shadow) and lets chroma sit highest in the mid-tones. Strength of shift is a style choice; sources do not give fixed degrees. [F] Reflected color from nearby surfaces does tint shadow (green grass under a chin).
14. [C] Grading: split toning applies one tint to shadows and a different one to highlights; teal-shadow/orange-highlight is a familiar complementary example. [I] Anime finals add a photography/compositing pass (glow, bloom, color-balance, gradient overlays) for unification; see anime-rendering-conventions.md. Low confidence on exact recipes; no Tier A source.
15. [C] Mood associations (red = anger/energy, blue = calm/sadness, etc.) are learned and context-dependent. Cross-cultural studies show partial overlap (red-anger recurs across several countries) and many differences (purple, yellow, preferences). Claims of physiological effects (e.g. red improving motor performance) were not replicated. Use mood color as a convention for the target audience, and pair with lighting/pose cues rather than relying on color alone.
16. [F] WCAG contrast ratio = (L1 + 0.05) / (L2 + 0.05), L = relative luminance of the lighter and darker color; L = 0.2126 R + 0.7152 G + 0.0722 B on linearized sRGB; range 1:1 to 21:1. Thresholds: 4.5:1 text, 3:1 large text, 7:1 enhanced. Written for text/UI; as an art proxy, use about 3:1 or more for key shapes against ground that must read at small size. Use as a measurable check, not a quality score.
17. [F] Red-green color-vision deficiency affects about 8% of men and about 0.5% of women; protan types see reds dim, deutan types confuse similar hues without dimming; blue-yellow (tritan) is under 0.01%. [C] Safe practice: do not distinguish key elements (enemy vs ally, glow type, state) by red vs green alone; add value, shape, or pattern difference; blue-orange pairs survive better.

## 3. Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Flat image, figure vanishes in grayscale | Hues differ but values equal (e.g. yellow vs light green) | Specify clear light/dark gap between subject and background |
| Garish, tiring | Everything at high chroma; no dominant | One hue dominant; accent only on focal point; mute the rest |
| Muddy, gray-brown | Many hues all mid-value, mixed complements everywhere | Limit to 3-5 hues; keep complements separate in space |
| "Neon pastel" or "dark vivid yellow" ignored or muddy | Chroma requested outside hue/value gamut | Raise value for yellow, lower for blue/purple, or lower chroma |
| Everything one tint, no depth | Over-applied monochrome or grade | Keep neutrals and a small opposite-hue accent |
| Sunset scene with cold, blue-white light | "Warm/cool" confused with Kelvin | Say orange light, cool blue shadows in plain colors |
| Shadows look black or dirty | Shadow = local color + black | Name a hue for shadows and reflected color |
| Unreadable to color-blind viewers | Red vs green carries meaning | Add value/shape difference |
| Cliche color-mood mismatch for audience | Treating associations as universal | State mood in lighting and context too |

## 4. Prompt translation
| Intent | Phrasing |
|---|---|
| Complementary punch | deep teal environment, single orange-red subject accent |
| Analogous calm | warm analogous palette of amber, orange and red-brown |
| Dominant/accent budget | mostly muted slate blue, small saturated crimson accent on the focal point |
| Value-led readability | strong light-dark separation, subject much lighter than background |
| Limited palette | restricted palette of four colors plus neutrals, cohesive |
| Controlled chroma | muted background colors, highest saturation only on the focal area |
| Warm light, cool shadow | warm golden key light, cool blue-violet shadows |
| Reflected color | green bounce light tinting the shadow side of the face |
| Split-tone grade | teal shadows, warm orange highlights, subtle color grading |
| Monochrome mood | monochromatic blue image, varying only lightness and saturation |
| Glow as additive | bright white-hot core fading to saturated colored glow |
| Grayscale-safe | clear silhouette and value contrast that reads in black and white |
| Accessible state difference | enemy in red-orange with bright edges, ally in blue with dark edges |

## 5. Verification checklist
1. Does the prompt name one dominant hue or temperature rather than a list of unrelated colors?
2. Is high chroma assigned to only the focal point or a stated accent?
3. Is there an explicit value relationship (light subject on dark ground or reverse), not hue alone?
4. Are requested chroma levels plausible for each hue's value (no pale vivid purple, dark vivid yellow)?
5. Do shadows have a stated hue or reflected color, not just "dark"?
6. Are color temperatures stated as visible colors (orange, blue), not Kelvin or "warm/cool" alone?
7. Does any meaning rely solely on red vs green?
8. Are mood colors backed by lighting or context, not asserted as universal?

## Sources
- Understanding SC 1.4.3 Contrast (Minimum), WCAG 2.1 - https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html - A
- Munsell color system - https://en.wikipedia.org/wiki/Munsell_color_system - C
- CIELAB color space - https://en.wikipedia.org/wiki/CIELAB_color_space - C
- HSL and HSV - https://en.wikipedia.org/wiki/HSL_and_HSV - C
- RYB color model - https://en.wikipedia.org/wiki/RYB_color_model - C
- Color scheme - https://en.wikipedia.org/wiki/Color_scheme - C
- Color temperature - https://en.wikipedia.org/wiki/Color_temperature - C
- Johannes Itten - https://en.wikipedia.org/wiki/Johannes_Itten - C
- Contrast effect (simultaneous) - https://en.wikipedia.org/wiki/Simultaneous_contrast - C
- Color blindness - https://en.wikipedia.org/wiki/Color_blindness - C
- Color psychology - https://en.wikipedia.org/wiki/Color_psychology - C
