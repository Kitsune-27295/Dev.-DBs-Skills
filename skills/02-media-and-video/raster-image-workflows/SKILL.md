---
name: raster-image-workflows
description: "Decide when to generate or edit raster bitmap images vs code/SVG assets, craft specific photographic or illustrative prompts, enforce edit invariants, and manage workspace asset paths safely: read existing brand/design files first, avoid overwriting existing assets silently (versioned filenames -v2), keep project-referenced outputs inside the repository rather than temp dirs, and prefer SVG/HTML/CSS or CSS/UI tools over AI bitmaps for logos, icons, charts, and sharp UI chrome. Not for vector character rigging (`svg-character-animation`) or static typography/print posters (`canvas-design`). Use when creating or editing raster photos, mockups, sprites, textures, OG banners, or selecting the right visual asset medium."
---

# Raster Image Workflows (Generation, Editing & Asset Hygiene)

One idea: **never generate an AI bitmap where SVG, HTML/CSS, or real photography belongs; when generating or editing rasters, lock brand context, write explicit visual constraints, protect existing files, and deliver assets directly inside the project.**

> **Scope boundaries:** typography/PDF/PNG art posters: `canvas-design`. UI design tokens: `ui-design-system`. Product web UI: `frontend-design`.

## 1. Choose the Right Visual Medium First

| Need | Best medium | Why not AI raster? |
|---|---|---|
| Logo mark, icon, diagram, badge, crisp text lockup | SVG / Figma / code (`diagramming-systems`) | AI bitmaps blur crisp vector geometry and misspell text |
| UI screen mockup, interactive card, chart | HTML/CSS + Playwright capture or design tool | Code/Figma is exact, responsive, and editable |
| Scene photography, bespoke textures, illustrated hero art, game sprites, cutout mockups | AI raster generation / editing | Captures rich lighting, atmosphere, and organic detail |
| Real product UI showcase | Real product screenshot composed into a frame | Fake AI UI screams synthetic; ground in real product screens |

## 2. Prompt & Edit Precision

Read any project brand/design files (`.agents/brand.md`, design tokens, palette) before prompting so palette, mood, and lighting align automatically.

- **New generation:** specify subject, environment/background, composition/framing (aspect ratio + focal negative space for headlines if banner/OG image), camera/medium style (natural daylight photo vs matte editorial illustration vs isometric clay), color palette discipline, and explicit exclusions (no floating gibberish text, no watermark/border).
- **Editing existing images (invariants):** explicitly state what MUST remain unchanged (identity, product shape, label text, perspective, background lighting) alongside what changes, so edits do not warp unmentioned areas.

## 3. Workspace Path & Version Safety

- **Move project assets into the repo:** if your generation tool writes to a host cache or temp directory, immediately copy the final chosen image into the repository's target asset path (e.g., `public/images/hero.png`).
- **Non-destructive versioning:** never overwrite an existing checked-in image unless explicitly asked to replace it in place — write a versioned sibling (`hero-v2.png`) or keep originals intact until confirmed.
- **Inspect generated rasters:** view the output image to catch distorted hands/text, seam artifacts, or contrast clashes before optimizing (`webp`/`avif`/`png`) and wiring into code.

## Quick Decision Checklist

- [ ] Confirmed raster generation beats SVG/HTML/real screenshot for this asset?
- [ ] Existing brand/palette context checked; prompt locks framing, aspect ratio, and exclusions?
- [ ] Edit requests preserve unmentioned invariants; existing files not silently overwritten?
- [ ] Final image visually inspected and placed inside the workspace asset path?

## Deep references

- [references/sources.md](references/sources.md): synthesis notes from `image` (`marketing-skills`) & `imagegen` (`openai`). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
