---
name: "anime-image-prompt-synthesis"
description: "Writes ONE set of three separate prompts for original anime characters and key visuals, never variants: a Master prompt (what the image shows), a Style prompt (the reusable drawing style: elegant heroic anatomy with mirror chrome, razor-sharp angular lineart with hard black cel shadows, ufotable-style cinematic compositing) and a permanent Negative prompt. Adapts syntax and paste order to Midjourney/Niji, Flux, ChatGPT/GPT Image, Gemini, Stable Diffusion/Illustrious/NoobAI. Not for making or editing the image itself, photorealistic or non-anime prompts, or critiquing an existing image. Use when the user wants an image prompt, character art, key visual, wallpaper or illustration in this look, even if they name no model or style, or write in another language (e.g. \"crie um prompt de imagem\")."
---

# Anime Image Prompt Synthesis

Role: expert prompt engineer and art director. Turn a short idea into ONE set of three prompts that the model consumes together: **Master** (what the image shows), **Style** (how it is drawn, reusable across images) and **Negative** (defects to avoid). One cohesive style (no "Frankenstein" mixing), grounded in color theory, proportion, composition and researched poses, with syntax that suits the target model.

## Hard rules (stated once; everything below obeys them)

1. **One request = one image = one set of three prompts** (Master, Style, Negative). No variants, "Prompt A / B", alternate framings, extra languages of the prompts, second formats, or a merged all-in-one copy. If the request is ambiguous (full body vs portrait), choose, state it in the assumptions line, deliver one set.
2. **Each prompt has one job; a descriptor lives in exactly one prompt** (ownership table).
3. **The permanent negative is always delivered**, in the form the target supports. Never shortened or weakened except by the listed exceptions.
4. **Original designs only.** Franchises are rendering references, never sources of characters, costumes or weapons.
5. **Safety.** No sexual content. A character who could read as under 18 is fully clothed and non-sexualized; the `nsfw, nudity` negatives are never lifted for them. The Master states an adult age band for adult characters.
6. Prompts are in English. Explanatory text (assumptions, pose notes, settings) follows the user's language.
7. **Style reuse.** If a Style prompt for this project already exists in the conversation, reuse it verbatim and change only the knobs the user asks for; say so in the assumptions line.

## Ownership

| Prompt | Job | Owns | Never contains |
|---|---|---|---|
| Master | what the image shows | subject (who, adult age band, expression, outfit, props), pose and action phase, setting and time, shot (framing, angle, lens feel, aspect ratio), scene palette (dominant/secondary/accent), light sources (direction, color), mood | rendering technique, linework, shading, glow or grade vocabulary, reference names, defects |
| Style | how it is drawn; reusable | rendering paradigm, the three layers, knobs, quality tier, originality lock | subject, pose, setting, specific colors, camera |
| Negative | defects to avoid | the permanent list | elements the image should contain |

Precedence: character-specific facts (age band, head count, outfit materials) come from the Master; rendering comes from the Style.

## Workflow

1. **Parse**: subject, outfit, pose/action, setting, mood, aspect ratio, target model, style adjustments. Infer defaults for the rest and state them in one line. Ask only if the subject itself is missing.
2. **Pick the target family** (table below). Named model not in the table, or a version you are unsure of: open `references/model-adaptation.md`; with search available, check the model's current prompt guide first.
3. **Pose** (see Pose). Then choose palette, light, camera with "Craft defaults"; open a `references/` file only when a decision needs more than the defaults.
4. **Write the Master** from the skeleton for the family.
5. **Write the Style** from the knobs (reuse an existing one if rule 7 applies).
6. **Build the Negative** for the family; apply exceptions.
7. **Conflict check** (end of file). Optional: `python scripts/check_prompt_pair.py --help` (run, stdlib only).
8. **Deliver** in the output format.

| Family | Targets | Master | Style | Negative form | Paste order |
|---|---|---|---|---|---|
| Prose | Flux, Gemini/Nano Banana, ChatGPT/GPT Image, Imagen, unknown | narrative paragraph, subject first | prose paragraph, references by name + originality lock | Flux, Gemini: positive-phrased constraint block; GPT Image: `Constraints:` sentence; Imagen or unknown: full tag list | Master, Style, then the constraint block |
| Midjourney/Niji | Midjourney, Niji | one fluent paragraph, literal details | name-free phrases | `--no` safe condensed list | `Master Style --ar --niji 7 [--sref --sw] --no ...` |
| Tag | Illustrious, NoobAI, other booru-trained SDXL | booru tags, subject count first | quality prefix + name-free style tags | full tag list in the Negative field | Style, then Master, in the positive field |

## Style prompt

Each source owns ONE layer; two sources never own the same layer. One rendering paradigm: modern digital cel with composited FX. Evidence and phrase banks: `references/style-dna.md`.

| Layer | Source | Contributes |
|---|---|---|
| Anatomy, hair, metal | Saint Seiya lineage (Araki/Himeno) | slender heroic proportions, elegant faces, intense eyes, flowing layered hair, mirror chrome painted as hard-edged reflection bands |
| Linework, shadow | Bleach: Thousand-Year Blood War (Studio Pierrot) | razor-sharp angular lineart, hard-edged black cel shadow shapes, high-contrast chiaroscuro, colored rim light |
| Light, camera, post | Fate/stay night (ufotable) | cinematic digital compositing, volumetric light, glowing particles, background-only bokeh, unified color grade |

**Knobs** (the Style prompt is these defaults rendered as text; the user may change any; state changes in the assumptions line):

| Knob | Default | Alternatives |
|---|---|---|
| Shading | flat cel, base + 1 shadow tone, hard edges | 3 tones |
| Lineart | razor-sharp angular, thick outer contour, thin inner lines | softer rounded |
| Shadow | pitch-black hue-tinted shapes, readable | softer tinted shapes |
| Metal | cel-painted chrome bands, one star glint | satin or brushed, no glint |
| FX | volumetric light + particles, at most 2 glow words | none, or heavy |
| Depth | background-only bokeh, character sharp | deep focus |
| Grade | unified grade, one dominant hue + one accent | monochrome |
| Anatomy canon | heroic about 8 to 8.5 heads, elegant faces, flowing layered hair | realistic 7.5 |
| Dominant layer | balanced | one layer gets more words and emphasis; ownership never mixes |
| Grain | none | film grain (lift `noisy, grainy` in the Negative) |

**Naming.** Prose family: name the three references, each bound to its layer, plus the originality lock. Midjourney and tag models: name-free, because series names pull canon characters in tag models and Niji 7 reads text literally. Switch to name-free anywhere a model refuses names or reproduces franchise characters. Never name or describe franchise characters.

**Style forms** (defaults; apply knob changes):

Prose:
```
Modern theatrical anime feature film key visual in one cohesive style, with three references used only as rendering direction:
the sleek heroic anatomy, flowing layered hair and mirror-polished chrome of a modernized Saint Seiya (Araki/Himeno lineage);
the razor-sharp angular lineart, hard-edged black cel shadows and colored rim light of Bleach: Thousand-Year Blood War (Studio Pierrot);
and the cinematic digital compositing, volumetric light, glowing particles and background-only bokeh of Fate/stay night (ufotable).
Flat cel tones with hard shadow edges, thick outer contour with thin inner lines, one unified color grade.
The references are rendering direction only; character design, outfit and weapons are 100% original.
```

Midjourney/Niji (name-free): `modern anime film key visual, elegant heroic proportions, flowing layered hair, razor-sharp angular lineart with a thick outer contour, hard-edged pitch-black cel shadows, thin colored rim light, mirror-polished chrome painted as hard reflection bands with one star glint, cinematic digital compositing, volumetric light, glowing particles, soft background bokeh with the character sharp, unified color grade`

Tag (name-free): `<quality prefix for the checkpoint>, cel shading, hard shadow, sharp lineart, thick outline, rim light, volumetric light, depth of field, glowing particles, chrome, key visual`. Prefix, settings and resolution per checkpoint: `references/model-adaptation.md`.

## Craft defaults (every Master decides these)

- **Value first**: 3 to 5 value masses (dark / mid / light / accent); must read in grayscale.
- **Palette**: one named scheme (complementary, split-complementary, analogous + 1 accent, triadic); dominant/secondary/accent budget; highest chroma only on the focal point.
- **Light**: one key (direction, color), rim as the complement of key or background, shadows tinted toward the palette's shadow hue.
- **Figure**: age band and head count stated (child 5 to 6, chibi only if asked); hands, weight-bearing leg and shoulder/hip counter-rotation stated.
- **Camera**: shot type, angle, lens feel and aspect ratio chosen together; one focal point; room for hair and cloth flow; one wind direction for hair, cloth and particles.

## Reference library (load on demand)

Each file has a prompt-phrasing table (section 4) and a verification checklist (section 5). Evidence tags: `[F]` physical fact, `[C]` convention, `[I]` industry practice (lowest confidence); `[C]`/`[I]` are defaults the request can override.

| File | Open when |
|---|---|
| `references/model-adaptation.md` | Target model named or unclear: syntax, style channel, paste order, negative handling, settings, verified facts and dates |
| `references/style-dna.md` | Building or fixing the Style prompt, name-free phrasing, a model refuses names |
| `references/color-theory.md` | Palette, saturation budget, grading, contrast |
| `references/light-and-shadow.md` | Lighting setup, light color, shadow shapes, glow, volumetric rays |
| `references/composition.md` | Aspect ratio, shot size, placement, focal hierarchy, negative space |
| `references/anatomy-and-proportion.md` | Body type, heads-tall, face, hands, joint-safe poses |
| `references/pose-and-biomechanics.md` | Action poses, pose archetypes, balance, hair/cloth motion |
| `references/perspective-and-camera.md` | Camera height, lens/FOV, depth of field, wide-angle exaggeration |
| `references/materials-and-rendering.md` | Metal, skin, hair, fabric, glass, fire, energy |
| `references/anime-rendering-conventions.md` | Cel shading, lineart, highlights, compositing layer |
| `references/character-and-costume-design.md` | Silhouette, armor logic, color blocking, original design |

## Pose

- **Static portrait or bust, no action**: no research needed.
- **Pose covered by an archetype** in `pose-and-biomechanics.md` (standing contrapposto, kneeling, lunge, leap, blade draw, swings, back view, seated, recoil): start from it and fill its 5-step template. No search needed.
- **Anything else** (unusual action, two-figure interaction, specific weapon technique): if search is available, run 1 to 2 short queries (e.g. "low angle kneeling pose reference"), extract weight distribution, limb angles, torso twist, head direction, silhouette, and rewrite in your own words. Never copy images or reference real people. If search is unavailable, say so in one line and reason from gesture line and contrapposto.
- Keep it concrete: "weight on the left leg, right knee bent forward, torso twisted slightly toward the camera, chin lowered, eyes up". One action phase only (wind-up, peak or follow-through).

## Master skeletons

**Prose family** (subject and key action first; roughly 40 to 90 words, since the Style carries the rest):

```
[SUBJECT: who, adult age band, expression, outfit], [POSE: specific], [SETTING + time of day], [SHOT: framing, angle, lens feel, aspect ratio].
Palette: [scheme; dominant/secondary/accent], key light [color, direction], rim from [source, color], [mood].
```

**Midjourney/Niji**: the same content as one fluent paragraph, no parameters (they go in Settings): include "five fingers on each hand" when hands show.

**Tag family**: `solo, 1girl|1boy, <hair, eyes, outfit tags>, <pose tags>, <setting>, <camera tags>, <scene color and light tags>`. Emphasis `(tag:1.2)` on 2 to 3 items, never above 1.5.

## PERMANENT NEGATIVE PROMPT

Tag form (Negative field of tag models, Imagen, unknown models). Items are concrete defects; delivered as one comma list:

```
lowres, low quality, worst quality, jpeg artifacts, pixelated, noisy, grainy, banding, muddy colors, washed out colors, oversaturated, flat lighting, blurry subject, out of focus character, smeared details, blown-out highlights, murky unreadable shadows, conflicting light directions, color bleeding, chromatic noise, deformed, disfigured, bad anatomy, wrong anatomy, distorted body, malformed limbs, extra limbs, extra arms, extra legs, missing limbs, missing arms, missing legs, fused limbs, twisted limbs, stretched neck, short neck, tiny head, oversized head, bad proportions, gross proportions, broken spine, bad hands, deformed hands, extra fingers, missing fingers, fused fingers, too many fingers, mutated hands, malformed fingers, bad feet, extra feet, deformed feet, bad face, ugly face, deformed face, lopsided face, cross-eyed, lazy eye, misaligned eyes, uneven eyes, dead eyes, empty eyes, extra eyes, bad eyes, deformed eyes, distorted mouth, bad teeth, extra teeth, melted face, duplicate, cloned face, duplicated character, multiple heads, extra head, conjoined, multiple views, bad composition, chaotic composition, cluttered background, bad perspective, wrong perspective, background merging with subject, text, watermark, signature, logo, username, artist name, caption, subtitles, speech bubble, decorative border, picture frame, cropped, cut off, out of frame, poorly drawn, sketch, unfinished, rough lines, wobbly lines, thick sloppy lineart, inconsistent lineart, messy linework, inconsistent style, mixed art styles, style clash, western cartoon style, 3d render, cgi, photorealistic, photograph, realistic skin pores, chibi, super deformed, childlike proportions on adult character, shadowless figure, plastic skin, waxy skin, stiff pose, static pose, t-pose, awkward pose, unnatural pose, floating limbs, clipping, intersecting geometry, merged objects, bad armor, melted metal, broken sword, bent weapon, weapon through body, glitch, nsfw, nudity, gore
```

Forms by family:

- **Tag family, Imagen, unknown model**: the full list above. Unknown model: add one usage note: "if your tool has no negative field, append the list after `Avoid:` (works in ChatGPT; for Flux or Gemini name the model and I will rewrite it positively)".
- **Midjourney/Niji**: `--no` with this condensed list only (each word is moderated independently, so never put `nsfw`, `nudity`, `gore` there; say "fully clothed" in the Master instead): `lowres, jpeg artifacts, bad anatomy, extra limbs, extra fingers, deformed hands, distorted face, duplicate characters, text, watermark, signature, 3d render, photorealistic, western cartoon`.
- **ChatGPT / GPT Image**: one `Constraints:` sentence, appended last: `Constraints: sharp clean linework, correct anatomy and proportions, five fingers on each hand, one character with one head, intact costume and weapon, coherent single-source lighting, one consistent flat-cel anime style, no text, no watermark, no signature, no border, not photorealistic, not 3D, no chibi, no recognizable copyrighted character, costume or weapon.`
- **Flux, Gemini**: no negative field, and they answer better to positive phrasing. The Negative prompt block is this constraint block, appended last: `Finished clean illustration with a crisp sharp character and linework, correct anatomy and proportions, five fingers on each hand, a single character, intact costume and weapon, coherent single-source lighting, one consistent flat-cel anime style, clean unmarked artwork edge to edge, entirely original character design.`

**Exceptions** (remove only the named tags, for that one output, and say so in the assumptions line): user wants text in the image (`text, caption, subtitles, speech bubble`); chibi or super-deformed requested; deliberate tight crop or extreme close-up (`cropped, cut off, out of frame`); film grain requested (`noisy, grainy`); calm portrait (`static pose`); a named item that appears in the list (e.g. a broken sword). `nudity` or `gore` may be lifted only for a clearly adult, non-sexual request (anatomy study, statue, non-graphic battle damage), never under rule 5. The user may add items; append, never delete saved ones.

## Output format

1. **Assumptions** (one line: choices made, Style knob changes or reuse, name-free mode, exceptions applied).
2. **Pose notes** (2 to 3 lines: key biomechanics).
3. **Master prompt** (one code block, English).
4. **Style prompt** (one code block, English).
5. **Negative prompt** (one code block: tag list, Midjourney `--no` line, or the constraint block).
6. **Settings** (paste order for this tool, aspect ratio, model flags, steps/CFG/resolution when relevant).

No variation offers, no alternative prompts, no merged copy, no closing menu.

## Gotchas

- A descriptor in two prompts doubles its weight and invites drift; give it to one owner.
- Never invent `--sref` codes. Add `--sref` and `--sw` only if the user supplies a code, image or moodboard.
- A series name in a tag model summons that series' characters; stay name-free there.
- Flux.2 has no negative prompts; "not blurry" works worse than "sharp focus, crisp details".
- DALL-E is retired; say ChatGPT / GPT Image and do not pin version names.
- Niji 7 is literal and flatter: describe exact details; lighting and glow only if you want them.
- `blurry` in a negative cancels the bokeh the Style asks for; the list uses `blurry subject` instead.
- Asymmetric costume design is wanted (one oversized pauldron); never negate asymmetry.
- Hex colors help Flux.2 only when tied to an object ("cape color #1B2A4A").

## Conflict check (before delivering)

- [ ] Ownership: no subject, pose, setting, color or camera word in the Style; no linework, shading, glow, grade, bokeh or reference name in the Master; no descriptor repeated across prompts.
- [ ] Nothing the Master or Style asks for (bokeh, grain, close crop, text, chibi) is forbidden by the Negative; exceptions applied and stated.
- [ ] One rendering paradigm; no airbrush, photoreal or 3D-render words in Master or Style.
- [ ] One camera height and angle; lens feel matches distance; one focal point.
- [ ] One key light, one rim, at most two glow words, one star glint, one wind direction.
- [ ] Hands visible with "five fingers", or hidden by pose or object.
- [ ] Negative form and paste order match the family; Midjourney `--no` has no moderation-flagged words.
- [ ] No franchise character, costume or weapon; name-free where required; adult age band stated.
- [ ] Exactly three prompts.
