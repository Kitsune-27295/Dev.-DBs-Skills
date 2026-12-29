---
name: images-and-assets
description: "Use when an image or generated media asset is needed: a photo, illustration, hero or social banner, texture, sprite art, character art or wallpaper, an edit to an existing picture, a prompt for an image model, AI-generated b-roll, voice or sound, or the question whether it should be generated, drawn in SVG or CSS, or screenshotted, even if no model or style is named or the request is in another language. Covers choice of medium, prompt and edit invariants, master, style and negative prompt sets, syntax per model family, art direction, original character design, generation APIs, cost gates and asset file hygiene. Not for assembling or editing video (`video`), or 3D, CAD and game engine animation (`3d-and-games`)."
---

# Images and assets

One idea: choose the medium first, state exactly what must appear and what must not change, and look at the result before it enters the project.

> **Kind:** procedure, model-invoked. **Role:** art director and asset engineer; the user owns taste, rights and spending.

## 1. Choose the medium

| Need | Use |
|---|---|
| Logo, icon, diagram, chart, badge, exact text lockup | SVG or code: generated bitmaps blur geometry and misspell |
| UI mockup or product showcase | HTML/CSS render or a real screenshot in a frame; a generated UI reads as fake |
| Scene photography, texture, illustrated art, sprites, atmospheric mockup | raster generation or editing |
| A real person, place or product must be shown faithfully | real photography, with rights |

Done when: the medium is named with the reason, before any prompt is written.

## 2. Gather constraints

Read the project's brand file, design tokens and existing art. Fix: subject, use and size (aspect ratio, where headline or UI will sit), style, palette, what must be excluded, target model or tool, output path and format. Infer the small things and state them in one line; ask only when the subject is missing or a wrong guess costs money.

Done when: the constraints and assumptions are written.

## 3. Write the prompt

- **One-off image:** subject and action first, then setting, shot and framing, light, palette, medium, exclusions, aspect ratio.
- **Edit:** say what changes and list what must stay unchanged (identity, shape, label text, perspective, background light), or the model drifts.
- **Character art, key visuals or a reusable series:** deliver one set of three prompts: Master (what is shown), Style (how it is drawn, reusable verbatim), Negative (defects). Read [references/prompt-sets.md](references/prompt-sets.md) when building such a set.
- Read [references/model-syntax.md](references/model-syntax.md) when a target model is named or a negative prompt is involved: several models ignore negation.
- Read [references/art-direction.md](references/art-direction.md) when choosing palette, light, composition or camera, and [references/figures-and-materials.md](references/figures-and-materials.md) when a body, pose, costume, material or anime rendering matters.

One request gives one image and one prompt or set, unless variants were asked for.

Done when: no descriptor contradicts another and every exclusion is expressed the way the target understands.

## 4. Generate only when authorized

Writing a prompt is free. Calling a paid or hosted model, uploading a reference image or voice, or spending credits needs the user's authorization; estimate the cost first. Read [references/generation-services.md](references/generation-services.md) before calling an image, video or audio generation API or MCP server.

Done when: the call is authorized with a cost estimate, or the deliverable is the prompt.

## 5. Inspect and place

View the output: hands, faces, text, limbs, seams, lighting logic, brand colours, accidental logos or lookalikes. Copy the chosen file from any cache or temp folder into the project. Never overwrite an existing asset unless asked: write `name-v2.ext`. Optimize (WebP, AVIF or PNG) after approval, set real dimensions and alt text where it is used, and record model, prompt and seed beside it when the series must be reproducible.

Done when: the file is in the repository path, was looked at, and nothing was silently replaced.

## Safety and rights

- No sexual content. A character who could read as under 18 is fully clothed and never sexualized; adults are stated as adults.
- No real person's likeness or voice without their consent. No impersonating brands or documents.
- Original designs: references guide rendering only, never copy a franchise character, costume, weapon or logo. Do not add or remove a watermark to disguise origin.

## Gotchas

- "No X" can summon X on models without a negative channel; describe the wanted thing.
- A series or artist name in tag-trained models pulls that property's characters.
- A negative term can cancel a requested effect (`blurry` kills background bokeh).
- Image models invent the back of objects and the text on labels; give views or draw text in code.
- Model names, parameters and prices change within months: confirm them before promising.

## Quick Decision Checklist

- [ ] Raster generation beats SVG, code or a real photo here
- [ ] Constraints and unchanged elements stated
- [ ] Prompt form matches the target model
- [ ] Spending and uploads authorized
- [ ] Output viewed, saved in the project, originals intact

Sources: [references/sources.md](references/sources.md) (read when auditing where a rule came from).
