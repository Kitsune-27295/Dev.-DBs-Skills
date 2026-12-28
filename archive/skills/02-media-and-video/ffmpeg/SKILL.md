---
name: ffmpeg
description: "Process, transcode, resize, trim, sync, extract audio from, or concatenate video and audio files reliably with FFmpeg: apply web/Remotion-safe H.264 defaults (-pix_fmt yuv420p, -movflags faststart, even-dimension trunc filter), choose accurate re-encoded trimming over -c copy keyframe drops, chain atempo audio scaling for 2x/0.5x speeds, normalize codecs before concat, and optimize GIFs via palettegen/paletteuse. Not for animated SVG rigging (`svg-character-animation`) or repo status slide videos (`ketchup-video`). Use when converting, compressing, resizing, trimming, extracting audio from, burning subtitles into, or debugging media pipelines with FFmpeg."
---

# FFmpeg Media Processing

One idea: **enforce compatible pixel formats, even dimensions, and keyframe-safe re-encoding by default so outputs never silently break web players, Remotion, or A/V sync.**

## 1. Apply Safe Video Defaults (`yuv420p`, Even Dimensions, `faststart`)

Most playback failures in browsers, mobile apps, and Remotion come from odd dimensions or `yuv444p` pixel formats:
- **Even dimensions:** `-vf "scale=trunc(iw/2)*2:trunc(ih/2)*2"` (or `-2` as the auto dimension in `scale=1280:-2`).
- **Web/player baseline:** `-c:v libx264 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 128k`.
- **Two-pass / bitrate vs CRF:** default to `-crf 23 -preset medium` (lower CRF = higher quality; `28` for lightweight previews); switch to target bitrate (`-b:v`) only when meeting an explicit byte-size ceiling.

## 2. Core Media Operations

Read [references/ffmpeg-recipes.md](references/ffmpeg-recipes.md) for tested command templates (resize pad/crop, audio extraction/normalization, `atempo` speed chains, multi-file `concat`, two-pass palette GIF export, subtitle burn-in, and silence/frame probes).

Key correctness traps:
- **Trimming accuracy (`-ss` + `-c copy` trap):** stream-copy (`-c copy`) snaps to keyframes and can drop leading frames or produce frozen starts. Default to re-encoding (`-ss <start> -t <dur> -c:v libx264 -c:a aac`); use `-c copy` only when exact cuts aren't needed and keyframe cadence is known.
- **`atempo` bounds:** FFmpeg's `atempo` audio filter only accepts `0.5` to `2.0` per stage — chain filters (`atempo=2.0,atempo=2.0` for `4x`, `atempo=0.5,atempo=0.5` for `0.25x`).
- **Concatenating heterogeneous clips:** `-f concat -c copy` fails silently or corrupts timestamps unless resolution, fps, pixel format, codec, and audio sample rate match identically. Normalize clips or use the `concat=n=N:v=1:a=1` filter graph when sources differ.

## 3. Probe Input & Verify Output Before Finishing

1. Inspect streams first (`ffprobe -v error -show_streams -show_format <input>`) so you never reference missing audio streams (`-map 0:a` fails if a clip is silent!).
2. After rendering, inspect duration, dimensions, codec (`ffprobe`), and extract 1-2 spot frames (`-ss ... -frames:v 1`) if visual cropping/padding/subtitles matter.

## Quick Decision Checklist

- [ ] Probed source streams (`ffprobe`) before mapping audio/video channels?
- [ ] Output uses even dimensions (`-2` / `trunc`), `yuv420p`, and `+faststart` for web/MP4 playback?
- [ ] Re-encoded cuts when frame accuracy matters; matched codecs/rates before `concat -c copy`?
- [ ] Verified output duration, dimensions, and playback integrity with `ffprobe`?

## Deep references

- [references/ffmpeg-recipes.md](references/ffmpeg-recipes.md): copy-ready FFmpeg recipes for resize, compression, audio, trim, speed, concat, GIF palette, and probing. Read when composing filter graphs.
- [references/sources.md](references/sources.md): origin attribution (`claude-code-video-toolkit` concepts). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
