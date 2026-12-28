# Syntax per model family

Snapshot of vendor documentation read on 2026-12-12; version and retirement notes re-checked 2026-12-28. Image models change monthly: check the vendor's current prompt guide before relying on a flag, default or limit, and say what you changed.

| Family | Positive form | Negative | Names | Settings to state |
|---|---|---|---|---|
| Midjourney / Niji | one fluent literal paragraph, parameters last | `--no` short list | leave out | `--ar`, `--niji` with the current version (8 as of 2026-12) |
| FLUX.2 | prose, subject first | not supported: phrase positively | allowed | ratio in words |
| ChatGPT / GPT Image | prose or labelled sections | final `Constraints:` sentence | allowed | ratio in words |
| Gemini image models | narrative paragraph starting with "Create an image of" | phrase positively | allowed | ratio in words |
| Illustrious / NoobAI / Pony (tag SDXL) | booru tags | full list in the Negative field | leave out | steps, CFG, sampler, size |
| Unknown | prose | list, plus a note on how to append it | allowed | aspect ratio |

## Midjourney / Niji
- Parameters at the end, a space before the dashes, no punctuation inside, no text after.
- Each word in `--no` is moderated on its own, so never put nudity or gore terms there; state "fully clothed" in the prompt.
- Since Niji 7 the model follows text more literally: describe exact details, lighting and glow included.
- Style references: `--sref` and `--sw` (0 to 1000, default 100). Add only codes or images the user supplied; never invent a code.

## FLUX.2
- Word order matters: subject, action, style, context. About 30 to 80 words is usually enough.
- Hex colours work when tied to an object ("cape in color #1B2A4A").

## ChatGPT / GPT Image
- DALL-E 2 and 3 were retired from the API in 2026; do not pin a model version.
- State the aspect ratio and composition; put constraints last.

## Gemini image models
- Describe what you want ("an empty street"), not what you do not.
- Imagen endpoints were deprecated during 2026: do not start new work on them (check current docs).

## Tag-trained SDXL checkpoints
- Order: quality prefix and style tags, then `solo, 1girl` or `1boy`, then appearance, pose, setting, camera, light.
- The quality prefix must match the checkpoint family (Illustrious: `masterpiece, best quality, very aesthetic, absurdres, newest`; Pony: `score_9, score_8_up, score_7_up`). Read the model card.
- Resolutions near 1024x1024 total area, for example 832x1216. NoobAI card: CFG about 4 to 6 and 25 to 35 steps depending on variant.
- Keep emphasis weights at or below 1.5, on two or three tags.
- Skip character, series and artist tags for original work.

## Positive wording for models without negatives

| Instead of | Write |
|---|---|
| not blurry | sharp focus, crisp linework |
| no extra fingers | five fingers on each hand |
| no duplicates | a single character with one head |
| no text or watermark | clean unmarked artwork edge to edge |
| not photorealistic | hand-drawn flat-cel illustration |
| no nudity | fully clothed |
