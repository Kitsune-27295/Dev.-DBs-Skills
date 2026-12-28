# Trigger evals for `ffmpeg`

## Should trigger
1. "Convert this 1080x1081 GIF into a Remotion-compatible MP4."
2. "Trim a clip accurately from 00:12 to 00:27 and normalize volume without losing the first frames."
3. "Concatenate three screen recordings of different resolutions into one 1920x1080 MP4."
4. "Extract clean WAV audio from an interview video and generate a crisp 15fps GIF preview."

## Should NOT trigger (near-miss)
1. "Rig a layered SVG character with rotating arms in GSAP." -> `svg-character-animation`
2. "Design a kinetic typography stat-reveal motion graphic." -> `motion-graphics`
3. "Make a silent slide summary video of our git progress." -> `ketchup-video`
