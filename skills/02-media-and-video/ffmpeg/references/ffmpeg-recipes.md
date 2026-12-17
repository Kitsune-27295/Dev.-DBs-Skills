# FFmpeg Recipes & Probes

## Contents
- Probe input streams
- Resize, pad, crop, and GIF to MP4
- Trim, speed, audio, and concat

## Probe input streams

```bash
ffprobe -v error -show_format -show_streams input.mp4
```

Check whether an audio stream exists before using `[0:a]` in `filter_complex`.

## Resize, pad, crop, and GIF to MP4

```bash
# GIF to web/Remotion-safe MP4
ffmpeg -i input.gif -movflags +faststart -pix_fmt yuv420p -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" output.mp4

# Fit inside 1920x1080 with pillarbox/letterbox
ffmpeg -i input.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2" -c:v libx264 -pix_fmt yuv420p -c:a copy output.mp4

# Crop to fill 1920x1080
ffmpeg -i input.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" -c:v libx264 -pix_fmt yuv420p -c:a copy output.mp4
```

High-quality GIF via two-step palette:
```bash
ffmpeg -i input.mp4 -vf "fps=15,scale=640:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" output.gif
```

## Trim, speed, audio, and concat

```bash
# Frame-accurate trim (put -ss before -i for fast seek + re-encode)
ffmpeg -ss 00:00:30 -i input.mp4 -t 15 -c:v libx264 -pix_fmt yuv420p -c:a aac output.mp4

# 2x video + audio speed
ffmpeg -i input.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" output.mp4

# Extract MP3 / WAV
ffmpeg -i input.mp4 -vn -c:a libmp3lame -q:a 2 output.mp3
ffmpeg -i input.mp4 -vn -c:a pcm_s16le output.wav

# Concatenate differing sources safely
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1[v0];[1:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1[v1];[v0][0:a][v1][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -pix_fmt yuv420p output.mp4
```
