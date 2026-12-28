# SVG, character rigs and video

## SVG

- Draw-on: animate the dash offset (`pathLength`, DrawSVG); fills do not draw.
- Morphing without a morph plugin interpolates cleanly only between paths with the same command structure.
- Character rig: nest groups as the body is jointed (torso, arm, hand) so parents carry children. Give each joint an explicit pivot (`svgOrigin: "390 310"`) before rotating, and check extreme angles for detachment. Keep blink, pupils and mouth on their own groups so they do not overwrite head motion.

## Video and motion graphics

Plan first: size and aspect, fps, duration, opaque or transparent; then the beats, each with its asset, move and hold. Collect real assets (logos, screenshots, exact copy) before animating; do not invent data for a chart. Open on the focal point, not on an empty fade. Hold text long enough to read twice: about 1 second per 3 to 4 words as a floor to tune.

Every frame must be a pure function of the frame number, because frames may render out of order and in parallel:

- no wall-clock timers, `requestAnimationFrame` loops, CSS transitions or keyframes, unseeded randomness or fetches during render;
- Remotion: derive from `useCurrentFrame()` with `interpolate` or `spring`, and use its `random(seed)`;
- GSAP: build the timeline `{ paused: true }` and seek it each frame, `tl.seek(frame / fps)`. With progress, divide by `durationInFrames - 1` or the last frame never reaches the end.

Check vertical formats for platform overlays covering edges, and supply captions if the video carries speech.

## Encoding

```bash
ffmpeg -i in.mov -c:v libx264 -pix_fmt yuv420p -movflags +faststart out.mp4
ffmpeg -i in.mov -c:v libvpx-vp9 -pix_fmt yuva420p overlay.webm   # keeps alpha
ffmpeg -i out.mp4 -vf fps=2 frame_%02d.png                        # stills to inspect
```

- `yuv420p` needs even width and height, else the encoder fails.
- MP4 with H.264 has no alpha. Some players and editors ignore WebM alpha: test in the target, or export ProRes 4444 or a PNG sequence.
- `-y` overwrites without asking; keep the source.
