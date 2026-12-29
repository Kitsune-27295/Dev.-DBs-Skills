# Remotion

React video. APIs move quickly (the media components and several packages are recent): check the installed version and current docs before trusting a prop name. Remotion also has its own licence: free for individuals, non-profits and for-profit organisations of up to 3
people; larger ones need a paid Company License (read 2026-12-28; check current terms).

## Contents
- Determinism
- Timing
- Media and assets
- Sequences and transitions
- Metadata and props
- Captions, text, 3D
- Render

## Determinism

- Every motion derives from `useCurrentFrame()`. CSS `transition`/`animation`, Tailwind `animate-*`/`transition-*`, chart-library animations and R3F `useFrame()` render as flicker.
- Express times in seconds times `fps` from `useVideoConfig()`.
- Use `Img` from `remotion` (not `<img>`, framework image components or CSS `background-image`) and `Video`/`Audio` from `@remotion/media`, so frames wait for loading.
- Your own async work (fetching JSON, Lottie, SRT) holds the frame with `delayRender()`, releases with `continueRender()`, fails with `cancelRender(error)`.
- Local files live in `public/` and are referenced through `staticFile()`. Remote media needs CORS.
- Add official packages with `npx remotion add <package>` so versions match.

## Timing

- `interpolate` does not clamp by default: pass `extrapolateLeft` and `extrapolateRight: "clamp"`. Easing defaults to linear.
- `spring` defaults to mass 1, damping 10, stiffness 100, which bounces. `damping: 200` is smooth; `durationInFrames` stretches it.
- Delay a spring with `delay` or with `frame - n`, not both.
- Outro: subtract a second spring delayed to `durationInFrames - n`.
- Typewriter: slice the string; per-character opacity shifts layout.

## Media and assets

- `trimBefore` is in frames. `trimAfter` is deprecated: use `durationInFrames` on the media component.
- Delay audio or video by wrapping it in a `Sequence`. In a `volume={(f) => ...}` callback, `f` starts when the media starts, not at composition frame 0.
- `playbackRate` changes speed; reverse is not supported. `toneFrequency` changes pitch and is lost when the preview
  falls back to the HTML5 media element.
- Looped volume curves restart each loop unless `loopBehavior="extend"` (older name `loopVolumeCurveBehavior`).
- Animated GIF, APNG, AVIF, WebP: `AnimatedImage` (not in every browser), else `Gif` from `@remotion/gif`.
- Duration, dimensions, decodability and frame extraction: Mediabunny (`Input`, `computeDuration()`, `getPrimaryVideoTrack()`, `canDecode()`, `VideoSampleSink`). Set `getRetryDelay: () => null` to fail fast, and give extraction an `AbortSignal`.

## Sequences and transitions

- Inside `Sequence`, `useCurrentFrame()` restarts at 0. It wraps children in an absolute fill unless `layout="none"`.
- Add `premountFor` so media is loaded before it appears.
- Negative `from` trims the start; `durationInFrames` trims the end; nest to trim and delay.
- `Series` plays one after another; a negative `offset` overlaps.
- `TransitionSeries` overlaps scenes: total = sum of scenes minus sum of transitions. Ask the timing object with `getDurationInFrames({fps})`; spring timing depends on fps.

## Metadata and props

- `calculateMetadata` sets duration, size, fps, props and default output name from data; pass its `abortSignal` to `fetch`.
- `defaultProps` must be JSON-serializable (Date, Map, Set and `staticFile()` allowed). Declare props with `type`, not `interface`, to keep type checking.
- `Still` renders single-frame images.

## Captions, text, 3D

- `@remotion/captions`: `parseSrt({input})`; `createTikTokStyleCaptions({captions, combineTokensWithinMilliseconds})` returns pages whose token `fromMs`/`toMs` are absolute, so add `page.startMs` to the local time. Render with `white-space: pre`.
- Transcription options: local whisper.cpp, in-browser whisper, or a paid cloud API (authorization needed).
- Load fonts (`@remotion/google-fonts`, `@remotion/fonts`) before measuring. Measure and render with identical font properties; `measureText`, `fitText`, `fillTextBox` come from `@remotion/layout-utils`.
- The preview container is scaled: divide `getBoundingClientRect()` by `useCurrentScale()`.
- 3D: `ThreeCanvas` with explicit `width`, `height` and lights; a `Sequence` inside it needs `layout="none"`.

## Render

```bash
npx remotion render src/index.ts CompositionId out.mp4
```

Preview one frame or a short range first, then render, then probe the file.
