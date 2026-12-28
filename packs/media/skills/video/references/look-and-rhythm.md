# Look and rhythm

## Contents
- Decide the direction first
- Beat math
- Measure a reference
- Apply the look
- Style packs and offline planning

## Decide the direction first

Before generating or cutting, write: one primary aesthetic (at most one accent), palette with where each colour may appear, light and texture, camera motion, cut grammar, an avoid list. Keep the look separate from the content brief. Keep distinct looks as distinct specs; blending them gives generic work. A named genre is a useful shorthand, but the user's references outrank it.

Plan per song or story section (mood, cut density, shots), generate or select many takes and keep few, and crop interface chrome out of screen-recorded references.

## Beat math

`seconds per beat = 60 / BPM`; `frame of beat n = round(n * 60 / BPM * fps)`. At 138 BPM and 30 fps a beat is 13.04 frames, so round from the start each time; adding 13 per beat drifts.

In a music edit the audio is the timeline: hard cuts land on beats or transients; longer holds and transitions belong to calm sections; a bloom or flash lands on the hit and decays in a few frames. Confirm the BPM and first-beat offset from the track.

## Measure a reference

Words such as "fast-paced" or "cinematic grade" cannot be reproduced; numbers can. In one upstream project three paid generations with escalating colour wording never approached the target grade, while applying a measured LUT did. Tell the generator to render neutral and grade afterwards.

- **Colour by luminance zone** (for example L* edges 0, 15, 35, 55, 75, 100), not one global cast: split-toning lives in a zone. Print the whole curve; the ends are near neutral anyway.
- **Median and MAD**, not mean and standard deviation: chroma is right-skewed and means over-saturate.
- **Contrast** is the standard deviation of L*; white minus black is near 100 for most footage.
- **Share of near-black pixels** (below L* 10): means can match while blacks are lifted to grey.
- **Mask interface and letterbox** first. Temporal variance drops static bars and text; animated icons survive it, so look at the result.
- **Cut rhythm:** detect shots at several thresholds and keep the distribution (mean, quartiles, variance), not only the mean. Reject thresholds that claim a cut every fraction of a second on a slow camera move. Sample new shot lengths from the distribution.
- Ground any vision-model description in the measurements; ungrounded it may report no grade at all. Ask it to commit to one choice per field and check that in code.

## Apply the look

- A 3D LUT encodes only per-pixel functions of RGB. Anything depending on the whole image (histogram match, percentile anchors) must be reduced to constants before baking.
- A LUT baked against a neutral stand-in is a starting node; a per-clip transfer measured on the actual source is more accurate.
- Matching the whole luminance histogram between scenes with different composition can lift black backgrounds into a muddy wash. Set black and white points only, unless the compositions are alike.
- OpenCV's Lab-to-RGB conversion clips silently, so it cannot report out-of-gamut colour.
- A numeric error score can pass on a visibly broken frame. Always look.
- Overlay elements (flares, streaks) come from a percentile selection, rejected when they cover much of the frame; otherwise the "element" is the original picture, sometimes with someone's face or title card. Reusing elements from others' footage needs rights.
- To cut generated material at a short mean shot length, generate longer takes and cut inside them: cheaper and more continuous than one clip per shot.

## Style packs and offline planning

Store per look: grade statistics, shot-length list, LUT, reference stills, a text spec, and provenance (which reference, measured or generated, dry run or live). Regenerate measurements rather than editing them.

Planning without a provider stays offline: mark outputs as dry run, never claim a remote job or saved workflow exists, and treat a model endpoint name in a file as a note, not as permission to call it. A 3D asset request is a plan, not a mesh; a subject-anchor field is a requirement, not evidence of tracking.
