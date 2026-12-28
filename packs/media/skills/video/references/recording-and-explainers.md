# Demo recordings and animated explainers

## Contents
- Playwright demo: discover, rehearse, record
- Script rules
- Manim explainers

## Playwright demo: discover, rehearse, record

Never record first.

1. **Discover.** On each page, dump the visible `input, select, textarea, button, [contenteditable]` with tag, type, name, placeholder and text. Custom dropdowns are not `<select>`; select placeholders often carry `value="0"` or "Select..."; fields can appear only after others are filled; numeric inputs in tables need their column header.
2. **Rehearse** without recording: assert every locator is visible, print what is visible when one is not, and exit non-zero.
3. **Record** only after a clean rehearsal.

Run against a demo or staging environment with seeded data: a recording clicks real buttons, and whatever is on screen (tokens, emails, customer names) ends up in the video.

## Script rules

- `browser.newContext({ viewport: {width: 1280, height: 720}, recordVideo: { dir, size: {width: 1280, height: 720} } })`. Set `size` to the viewport so the video is not rescaled.
- The WebM file is complete only after `context.close()`; then copy it to a stable name (`page.video().path()`).
- Popups and new tabs produce separate videos.
- There is no visible cursor in the recording: inject a `pointer-events: none` overlay that follows `mousemove`, and re-inject after every navigation (or register it with `page.addInitScript`, creating the element after `DOMContentLoaded`).
- Move before clicking: `page.mouse.move(x, y, { steps: 10 })`. Type with `locator.pressSequentially(text, { delay: 35 })`, not `fill`.
- Pace for a viewer: roughly 3 to 4 s after navigation or login, 1.5 to 2 s after a click or between steps, 3 s on the final state.
- Scroll with `behavior: "smooth"`. Captions: one short bar ("Step 2 - Dashboard"), under about 60 characters.
- No silent `catch`: a skipped step makes a plausible but wrong video. Fail the run.
- Story order: entry, context, main action, variation, result.

Check current Playwright docs for video options. These rules were not run here.

## Manim explainers

For graphs, system diagrams, math and state changes where precision matters more than photorealism. Manim Community (`manim`) and `manimgl` differ; confirm which is installed and check current docs.

1. Write one sentence the video must prove, then 3 to 6 scenes, each proving one thing. Outline before code.
2. Smoke test low quality: `manim -ql scene.py SceneClass`. Raise quality (`-qh`) only after layout and timing are settled. `-s` saves the last frame, useful as a poster.
3. Show the current state before the changed one; reveal progressively; animate to explain a change, not to keep the screen busy.
4. `Text` works without LaTeX; `Tex` and `MathTex` need a LaTeX installation.
5. Check frames for overlapping labels and off-screen objects; position with `next_to`, `to_edge` and `VGroup.arrange` rather than hand coordinates where possible.

Manim commands were not run here (not installed in the authoring environment).
