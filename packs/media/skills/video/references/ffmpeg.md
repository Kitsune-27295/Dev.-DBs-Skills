# FFmpeg

Commands below ran on FFmpeg 9.0.2 (2026-12) unless marked otherwise. Options change between versions; check `ffmpeg -h filter=NAME` and current docs.

## Contents
- Web baseline
- Cut, speed, join
- Frame and size changes
- Audio
- Analysis
- Scripting

## Web baseline

```bash
ffmpeg -i in.gif -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -pix_fmt yuv420p \
  -movflags +faststart -c:a aac -b:a 128k out.mp4
```

Default to `-crf 23 -preset medium` (lower CRF is better quality; about 28 for throwaway previews). Use a target bitrate only when there is a file-size ceiling. In `scale=1280:-2`, `-2` keeps the aspect ratio and an even number.

## Cut, speed, join

```bash
# accurate cut: -ss before -i seeks fast and is still accurate when re-encoding
ffmpeg -ss 00:00:30 -i in.mp4 -t 15 -c:v libx264 -pix_fmt yuv420p -c:a aac cut.mp4
# 4x speed
ffmpeg -i in.mp4 -filter_complex "[0:v]setpts=PTS/4[v];[0:a]atempo=2,atempo=2[a]" -map "[v]" -map "[a]" fast.mp4
```

- `-ss ... -c copy` starts on a keyframe: the cut drifts or begins frozen (a 2 s request produced 2.13 s in a test).
- `atempo` accepts 0.5 to 100 per instance. Above 2 it skips samples instead of blending them, so chain `atempo=2,atempo=2` for quality. Below 0.5 always chain.
- Concat demuxer with `-c copy` only for clips with identical codec, size, pixel format, frame rate and audio rate:

```bash
printf "file '%s'\n" a.mp4 b.mp4 > list.txt     # relative names resolve against the list file
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
```

For differing clips normalize inside one filter graph: per video `scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30`, per audio `aresample=48000`, then `concat=n=2:v=1:a=1`. A clip without audio needs a silent track first (`-f lavfi -i anullsrc=r=48000:cl=stereo ... -shortest`).

## Frame and size changes

```bash
# fill 1920x1080 by cropping (use decrease + pad to letterbox instead)
ffmpeg -i in.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" -c:a copy fill.mp4
# 16:9 to 9:16 centre crop
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:a copy vertical.mp4
# GIF with its own palette
ffmpeg -i in.mp4 -vf "fps=15,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" out.gif
# burn subtitles; extract one frame
ffmpeg -i in.mp4 -vf "subtitles=subs.srt" -c:a copy subbed.mp4
ffmpeg -ss 12.5 -i in.mp4 -frames:v 1 frame.png
```

- These commands keep the source pixel format; add `-pix_fmt yuv420p` when the source may not be 4:2:0.
- A centre crop can lose the subject; look at frames, and set the crop `x` per shot if needed.
- Windows drive letters and colons inside filter arguments need escaping; running from the file's folder with a relative name avoids it.
- Partial grade: `split=2[a][b];[b]lut3d=file=look.cube[g];[a][g]blend=all_mode=normal:all_opacity=0.5`.
- Screen or add blends: `format=gbrp` on both inputs before `blend`. Screening black over grey in YUV gave RGB (240,59,255); in gbrp it stayed grey.
- A single still image used as the overlay input stays on screen for the whole video (`overlay` repeats its last
  frame by default). Add `-loop 1` only when the still needs its own timeline (a fade, a moving expression), and
  then `shortest=1`, or the output never ends.

## Audio

```bash
ffmpeg -i in.mp4 -vn -c:a libmp3lame -q:a 2 out.mp3
ffmpeg -i in.mp4 -vn -c:a pcm_s16le -ar 16000 -ac 1 speech.wav          # for transcription
ffmpeg -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:v copy loud.mp4
```

One-pass `loudnorm` upsamples (a test produced 96 kHz), hence `-ar 48000`. For an exact target run once with `print_format=json` and `-f null -`, then pass the measured values back (`measured_I`, `measured_TP`, `measured_LRA`, `measured_thresh`). -16 LUFS is a common web target; check the platform's current requirement.

## Analysis

```bash
ffmpeg -i in.mp4 -vf "select='gt(scene,0.3)',showinfo" -fps_mode vfr -f null -   # scene changes
ffmpeg -i in.mp4 -af silencedetect=noise=-30dB:d=2 -f null -                     # dead air
```

Both report on stderr. Thresholds are material-dependent: moody footage hides cuts under 0.3. Try several and compare the count against what you see.

## Scripting

Use `-nostdin -loglevel error -y` in loops (without `-nostdin`, FFmpeg eats the loop's input), check every exit code, quote paths, and pass arguments as a list from code, never as a shell string built from file names.
