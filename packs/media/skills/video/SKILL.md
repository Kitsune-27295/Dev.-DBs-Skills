---
name: video
description: "Use when the task produces or changes video: converting, trimming, joining, captioning or reframing clips with FFmpeg, a video in React with Remotion, an animated technical explainer, a screen-recorded product demo, editing long footage into shorts, matching the look or rhythm of reference videos, a timeline handoff to Resolve or another editor, or searching and clipping video through a hosted service, even when the person only says to make a clip or fix an MP4. Covers FFmpeg recipes and probes, Remotion rules, Manim, Playwright recording, measured grade and cut rhythm, beat math, EDL and FCPXML, Fusion presets, VideoDB. Not for still images or generative model prompts (`images-and-assets`), or 3D, CAD and game animation (`3d-and-games`)."
---

# Video

One idea: probe the source, make every cut and effect deterministic, then verify the rendered file, not the command that made it.

> **Kind:** procedure, model-invoked. **Role:** editor and pipeline engineer; the person owns taste and approves anything that leaves the machine or costs money.

## 1. Pick the route

| Task | Route | Read when |
|---|---|---|
| Convert, trim, join, speed, loudness, GIF, reframe, burn subtitles | FFmpeg | [references/ffmpeg.md](references/ffmpeg.md): any FFmpeg command |
| Programmatic video with layout, data, captions, templates | Remotion | [references/remotion.md](references/remotion.md): writing or debugging Remotion code |
| Product walkthrough from a real web app; diagram or math explainer | Playwright recording; Manim | [references/recording-and-explainers.md](references/recording-and-explainers.md): recording a demo or writing a Manim scene |
| Long footage into an edit; handoff to Resolve, Premiere or Final Cut; Fusion effects | edit list, FCPXML, EDL | [references/editing-handoff.md](references/editing-handoff.md): the result must stay editable |
| "Make it look and cut like this reference"; music-synced edit | measured style pack, beat math | [references/look-and-rhythm.md](references/look-and-rhythm.md): references, a mood or a song drive the work |
| Search inside video, hosted transcode, live streams, desktop capture | VideoDB SDK | [references/video-services.md](references/video-services.md): a hosted video service is used or proposed |

Use one route per job step and only the layers the job needs. Generating footage, stills or voice is `images-and-assets`.

Done when: the route, the deliverable (resolution, aspect ratio, fps, duration, container) and what is out of scope are stated.

## 2. Gate what is irreversible, paid or private

- Uploading footage, audio or screen content to any hosted service, generating with a paid model, posting or publishing: get the user's authorization for that action first. A dry run or plan is not authorization.
- Never read, type or store API keys; the user sets them in the environment.
- Screen recordings and references can carry credentials, personal data, other people's faces, watermarks and licensed music. Use seeded demo data, crop or mask, and ask about rights before reuse.
- Never overwrite source media. Write new names; save a versioned editor project before automating changes to it.

Done when: every external or paid step is either authorized or listed as waiting.

## 3. Probe before building

`ffprobe -v error -show_format -show_streams input.mp4` for every input. Check: audio stream present (mapping `0:a` on a silent clip fails), odd dimensions, pixel format, frame rate (NTSC rates are fractions such as 30000/1001), rotation, duration. In a browser or a UI, inspect the real elements before scripting against them.

Done when: the facts the command or composition depends on come from the probe, not from the file name.

## 4. Build deterministically, preview cheaply

- Keep cuts, timings and effect values in data (edit list, props, scene file) so a re-run gives the same result.
- Render the smallest proof first: a few seconds, low quality, one still frame.
- Cut at frame accuracy by re-encoding. Stream copy snaps to keyframes.
- Accumulate timeline positions in whole frames; round each beat from zero, never add rounded steps.

Done when: a proof render passed and the full render uses the same inputs.

## 5. Verify the output

1. `ffprobe` the result: duration, dimensions, codec, pixel format, streams, sample rate.
2. Extract and look at frames at the start, at each cut or effect, and at the end.
3. Listen to or measure audio (`silencedetect`, `loudnorm` with `print_format=json`).
4. In an editor, read back what was placed; a successful append call does not prove placement, and an API readback does not prove the project was saved.

Done when: the checks were run on the final file, and anything not checked is named.

## Gotchas

- `-pix_fmt yuv420p`, even dimensions and `-movflags +faststart` are the safe web and player baseline; libx264 refuses an odd height.
- `loudnorm` can write a higher sample rate than the input: add `-ar 48000`.
- `-vsync` is gone in current FFmpeg (checked on 9.0.2); use `-fps_mode`.
- Screen or other blend modes on YUV frames tint the whole picture magenta; convert both inputs to an RGB format first.
- CSS transitions and self-running animation libraries flicker in Remotion renders.
- Prompt words do not deliver a colour grade reliably; measure the reference and apply a LUT.
- A static rectangle or a luminance mask is not subject tracking. Say which one was used.

## Quick Decision Checklist

- [ ] Deliverable format and route stated
- [ ] Uploads, paid generation and publishing authorized or left waiting
- [ ] Inputs probed; sources not overwritten
- [ ] Proof render before full render
- [ ] Final file probed and frames looked at; unverified items named

Sources: [references/sources.md](references/sources.md) (read when auditing where a rule came from).
