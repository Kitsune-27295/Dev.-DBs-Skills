# Three-prompt sets: Master, Style, Negative

Use for character art, key visuals and series. One request, one image, one set: no "Prompt A/B", no merged extra copy.

## Contents
- Ownership
- Style prompt
- Negative prompt
- Output
- Check before delivering

## Ownership

Each descriptor lives in exactly one prompt; a word in two places counts twice and drifts.

| Prompt | Owns | Never contains |
|---|---|---|
| Master | subject (who, adult age band, expression, outfit, props), pose and action phase, setting and time, shot (framing, angle, lens feel, aspect ratio), scene colours, light sources, mood | rendering technique, linework, shading or glow vocabulary, reference names, defects |
| Style | rendering paradigm, line, shading, effects, finish, quality tier, originality statement | subject, pose, setting, specific colours, camera |
| Negative | concrete defects | things the image should contain |

The Master decides character facts; the Style decides rendering. A project's existing Style prompt is reused unchanged, changing only what the user asks and saying so.

## Style prompt

- One rendering paradigm only (for example flat cel with composited effects; not also airbrush, photo or 3D render).
- When blending references, give each one a separate layer (anatomy, line and shadow, light and post), so two never fight over one trait.
- Expose the choices as knobs and state defaults: shading tones, line weight, shadow hardness, metal treatment, effects amount, depth of field, grade, proportions, grain.
- Name franchises or studios only as rendering direction, with "character design, outfit and weapons are original". Use name-free phrases for tag-trained models, for models that read literally, and whenever canon characters leak in.
- At most two glow words and one star glint; glow is tied to a visible source.

## Negative prompt

A permanent list of concrete defects, grouped: image quality (low resolution, artifacts, banding); anatomy (extra or fused fingers, extra limbs, distorted face, misaligned eyes); duplication (cloned or second character, multiple views); composition (cropped, cluttered, wrong perspective); overlays (text, watermark, signature, border); paradigm drift (3d render, photorealistic, other drawing styles); safety.

- Deliver it every time, in the form the target accepts (see [model-syntax.md](model-syntax.md)).
- Exceptions: remove only the terms the request contradicts (wanted text, tight crop, grain, chibi, calm static pose, a broken item that is part of the design) and say which.
- Never lift the age and nudity terms for a character who could read as a minor.
- Very long lists can make some tag models flat or stiff: trim the style-guard tail first and say so.

## Output

1. Assumptions, one line (choices, style changes, exceptions).
2. Pose notes, 2 or 3 lines.
3. Master, Style and Negative, each in its own block, in English; explanations in the user's language.
4. Settings: paste order, aspect ratio, model flags, resolution and sampler where relevant.

## Check before delivering

- [ ] No content words in Style, no rendering words in Master, nothing repeated
- [ ] Nothing requested is forbidden by the Negative
- [ ] One camera height, lens feel matches distance, one focal point
- [ ] One key light, one wind direction
- [ ] Hands shown with a stated finger count, or deliberately hidden
- [ ] No franchise character or item; adult age stated for adults
