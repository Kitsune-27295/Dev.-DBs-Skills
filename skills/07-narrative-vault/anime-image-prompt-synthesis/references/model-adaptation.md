---
topic: model-adaptation
scope: Per-target syntax for the Master, Style and Negative prompts, style channel and paste order: Midjourney/Niji, Flux, ChatGPT/GPT Image, Gemini/Imagen, Illustrious/NoobAI/Pony; negative handling, settings, positive-inversion table, troubleshooting.
read_when: A target model is named or unclear, a model refuses or ignores the negative, a setting or version is in doubt, or the negative must be folded into the prompt.
---
# Model Adaptation

Verified 2026-12-12 against vendor pages (see Sources). This is the most time-sensitive file in the skill: model names, defaults and limits change. When the user names a newer model or a setting here looks off, and search is available, read the vendor's current prompt guide first and say what you changed.

## Contents
1. Decision table
2. Midjourney / Niji (incl. style references)
3. Flux
4. ChatGPT / GPT Image
5. Gemini / Imagen
6. Illustrious / NoobAI / Pony
7. Positive-inversion table
8. Troubleshooting
9. Style channel and paste order
Sources

## 1. Decision table

| Target | Positive | Negative | Names | Settings to state |
|---|---|---|---|---|
| Midjourney / Niji | one fluent paragraph, literal details, params last | `--no` condensed safe list | name-free | `--ar`, `--niji 7` |
| Flux | prose, subject first | none (fold in positively) | by name | aspect ratio in words |
| ChatGPT / GPT Image | prose or labeled sections | `Constraints:` sentence | by name | aspect ratio in words |
| Gemini / Nano Banana | narrative paragraph | none (fold in positively) | by name | aspect ratio in words |
| Imagen (Vertex AI) | prose | field `negativePrompt` if the model supports it, else fold in | by name | aspect ratio |
| Illustrious / NoobAI / Pony | booru tags | full tag list in Negative field | name-free | steps, CFG, sampler, resolution |
| Unknown | prose | full tag list + usage note | by name | aspect ratio |

## 2. Midjourney / Niji
1. [F] Niji 7 launched 2026-01-09; it follows prompts more literally and has a cleaner, flatter look; broad "vibey" prompts no longer behave as in earlier Niji. Niji 6 remains selectable. Use `--niji 7` by default; `--niji 6` if the user asks for the older look.
2. [F] Parameters go at the end, after the text; a space before the dashes; no commas or periods inside parameters; no text after parameters.
3. [F] `--no` takes a comma list and equals a multi-prompt weight of -0.5. The moderation system reads every word in `--no` independently ("--no modern clothing" is read as "no clothing"). Therefore: no `nsfw`, `nudity`, `gore` in `--no`; state safety positively in the prompt ("fully clothed in plate armor"). Keep the list short (the skill's condensed list has 14 items).
4. [C] Leave `--stylize` at default unless asked. The Niji team suggests raising `--chaos` for more varied results; for a faithful single image keep it low.
5. [F] Docs list V7 as the current default and V8.1 (2026-04-30) as released; a third-party guide reports V8.2 as default since 2026-07-24 (not confirmed on the official page). Anime requests use Niji, so do not pin a numbered version unless the user asks.
6. [F] Midjourney has its own style channel: `--sref` (image URL, style code or moodboard) with `--sw` 0 to 1000 (default 100) and `--sv` for the style-reference version (`--sv 6` default in V7; codes found before 2025-06-16 need `--sv 4`). `--sw` is not compatible with moodboards. The skill never invents codes: add `--sref`/`--sw` to Settings only when the user supplies one; the text Style prompt still goes in the prompt.
7. Omni Reference was replaced by the Edit Model in V8.x; character consistency across images is out of scope for this skill.

## 3. Flux (FLUX.2)
1. [F] FLUX.2 does not support negative prompts (BFL help page, updated 2026-06-12): describe what you want ("sharp focus, crisp details" instead of "not blurry"). Treat other Flux variants the same unless the user's UI exposes a negative field.
2. [F] Word order matters: put subject first, then key action, critical style, essential context, secondary details. Framework: Subject + Action + Style + Context. Lengths: 10 to 30 words quick, 30 to 80 "usually ideal", 80+ for complex scenes. Trim the style block to fit.
3. [F] Hex colors work when tied to an object and signaled with "color" or "hex" ("cape in color #1B2A4A"); vague references are inconsistent.
4. Final sentence = the positive constraint sentence from SKILL.md; no separate negative block.

## 4. ChatGPT / GPT Image
1. [F] DALL-E 2 and 3 were retired from the API on 2026-05-12; ChatGPT moved to GPT Image models in 2025-12. Current model names change often (docs listed GPT-Image-2.5 and 2.6 in December 2026): write "ChatGPT / GPT Image", do not pin a version.
2. [F] Minimal prompts, paragraphs, JSON-like, instruction style and tag lists all work if intent and constraints are clear. For complex requests OpenAI suggests labeled sections: scene, subject, details, constraints. State aspect ratio and composition in the prompt.
3. Put the `Constraints:` sentence last. Short and concrete beats long.

## 5. Gemini / Imagen
1. [F] Gemini image models (Nano Banana family): write a narrative paragraph, not a keyword list. Formula: Subject + Action + Location/context + Composition + Style. Start with a verb ("Create an image of ..."), or the model may answer with text. Google's guidance: describe what you want, not what you don't ("an empty, deserted street" instead of "no cars").
2. [F] Supported aspect ratios listed in Google's guide: 1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9; ask for one in words.
3. [F] Imagen on Vertex AI exposes a `negativePrompt` request field for models that support it (supported list varies): use the tag list there; otherwise fold in positively.

## 6. Illustrious / NoobAI / Pony (booru-trained SDXL)
1. [F] These checkpoints were trained on booru tags and respond to tags better than sentences. Card order: quality prefix, subject count, character, series, artist and special tags, then general tags. The skill pastes STYLE (quality prefix + style tags) first and MASTER (starting with `solo, 1girl|1boy`) second, and skips character, series and artist tags (originality rule).
2. Quality prefix must match the checkpoint; the wrong family does nothing:
   - Illustrious XL: `masterpiece, best quality, very aesthetic, absurdres, newest` (community guide).
   - NoobAI XL: `masterpiece, best quality, newest, absurdres, highres, safe,` (model card prefix).
   - Pony V6: `score_9, score_8_up, score_7_up` plus `source_anime`.
   - Unknown checkpoint: `masterpiece, best quality, newest, absurdres` and tell the user to match their checkpoint's card.
3. [F] NoobAI card settings: CFG 4 to 5 (v-pred; Euler only) or 5 to 6 (eps variants, Euler a), steps 25 to 35, total area near 1024x1024: 768x1344, 832x1216 (default pick), 896x1152, 1024x1024, 1152x896, 1216x832, 1344x768. Unspecified SDXL anime default: 832x1216, Euler a, 28 steps, CFG 5.
4. [F] Weights above about 1.5 distort images; `solo` in the positive prevents duplicate characters better than a long negative list.
5. [F] The NoobAI card's own negative is short ("nsfw, worst quality, old, early, low quality, lowres, signature, username, logo, bad hands, mutated hands" plus species tags). The skill's permanent negative is far longer. If results look flat or stiff, tell the user which tail to trim first: the pose/props group, then the style-guard group. Never trim silently.

## 7. Positive-inversion table (for models with no negative field)

| Negative concept | Positive phrase |
|---|---|
| blurry, low quality | crisp sharp character and linework, finished high-budget key visual |
| bad hands, extra fingers | five fingers on each hand, hands clearly drawn |
| extra limbs or heads, duplicates | a single character with two arms, two legs, one head |
| text, watermark, border | clean unmarked artwork edge to edge |
| 3d render, photorealistic | hand-drawn flat-cel anime look |
| bad anatomy, proportions | correct heroic anatomy, about eight heads tall |
| cluttered, chaotic | simple uncluttered background, one clear focal figure |
| flat lighting | strong key and rim light, deep shadow side |
| mixed styles | one consistent style |
| nsfw | fully clothed, family-friendly |
| cropped | whole figure inside the frame with breathing room |
| chibi | adult heroic proportions |

## 8. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Flat, stiff output on a tag model | long negative over-constrains | trim as in 6.5; keep weights at or below 1.5 |
| Canon characters appear | series names or tags in the prompt | name-free mode, add "original character" |
| No background bokeh | `blurry` in the negative | keep `blurry subject`; add the tags `depth of field, blurry background` (common booru tags, not verified this session) |
| Midjourney rejects the prompt | flagged word inside `--no` | use the condensed list, move safety wording into the prompt |
| Niji 7 looks plain | literal model, sparse prompt | add concrete details; request lighting and glow explicitly |
| Hands wrong | hands hidden by a dense pose | show hands, simple grip on a clear object |

## 9. Style channel and paste order

The Style prompt is a separate, reusable asset. Every target still reads one positive text, so the skill delivers three prompts and states how to assemble them. Vendor evidence for separating style from content (retrieved 2026-12-12):

| Target | How style is separated | Paste order the skill states |
|---|---|---|
| Flux.2 | Guide frames prompts as Subject + Action + Style + Context; the JSON schema has separate `style`, `color_palette`, `lighting`, `mood` fields; word order matters (subject first) | Master, Style, constraint block |
| ChatGPT / GPT Image | Complex prompts as labeled sections (scene, subject, details, constraints) | Master, Style, `Constraints:` sentence |
| Gemini | Formula Subject + Action + Location + Composition + Style | Master, Style, constraint block |
| Midjourney / Niji | `--sref` + `--sw` style channel; text style words stay in the prompt | `Master Style --ar --niji 7 [--sref --sw] --no ...` |
| Illustrious / NoobAI | Fooocus and sdxl_prompt_styler ship styles as a template with a `{prompt}` slot plus a style negative; NoobAI card order puts quality and style tags before general tags | Style, then Master (positive field) |

Not used: splitting content and style across SDXL's two text encoders (`text_g`/`text_l`). Reports conflict: one blog finds the CLIP_L field works as a style slot, while a node author reports the bigG side dominates and the content prompt is ignored when separated. Treat as unproven.

Style-reuse note: because the Style prompt has no subject words, the same text can be pasted unchanged for a whole batch; only the Master changes.

## Sources (retrieved 2026-12-12)
- Midjourney docs, Models (Niji 7, versions): https://docs.midjourney.com/docs/models
- Midjourney docs, Parameter List: https://docs.midjourney.com/docs/parameter-list
- Midjourney docs, No parameter: https://docs.midjourney.com/hc/en-us/articles/32173351982093
- Niji 7 prompting guide (2026-01-26): https://nijijourney.com/blog/niji-7-prompting
- BFL, FLUX.2 negative prompting help: https://help.bfl.ai/articles/7734566352-does-flux-2-support-negative-prompting
- BFL, FLUX.2 prompting guide: https://docs.bfl.ai/guides/prompting_guide_flux2
- OpenAI, image prompting guide: https://developers.openai.com/api/docs/guides/image-prompting
- OpenAI, DALL-E 3 model page (shut down): https://developers.openai.com/api/docs/models/dall-e-3
- Google Cloud, Gemini image best practices: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/gemini-image-generation-best-practices
- Google, Nano Banana prompting guide: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- Google Cloud, Imagen negative prompt: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/omit-content-using-a-negative-prompt
- NoobAI XL v-pred 0.6 model card: https://huggingface.co/Laxhar/noobai-XL-Vpred-0.6/blob/main/README.md
- Tag prompting for Illustrious and NoobAI (community guide, lower confidence): https://civitai.com/articles/39923
- Midjourney docs, Style Reference: https://docs.midjourney.com/docs/style-reference
- Fooocus styles module (`{prompt}` template + negative): https://huggingface.co/spaces/IvanAbramov/Fooocus-image/blob/main/modules/sdxl_styles.py
- SDXL dual text prompts experiments (conflicting evidence, low confidence): https://mybyways.com/blog/two-text-prompts-text-encoders-in-sdxl-1-0
