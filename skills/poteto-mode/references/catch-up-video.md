# Catch-up as a video

Read when the user asks for the catch-up as a video. Everything in [catch-up.md](catch-up.md) applies except the story and pictures, which the video replaces.

## Scope and reply

- The window starts at the user's last message before this request, not at an earlier catch-up.
- Read-only still holds; the only writes are the rendered artifacts, kept outside the repository.
- Reply with one opening sentence, the embedded video, one line of work you can still do, then the action items, naming options as the video does.
- If rendering fails, say so in one line and give only the pending decisions.

## Slides

- Build slides from the work's own screenshots, recordings, diffs and data, not from chat prose.
- Before drawing, write the one takeaway and one line per slide; drop slides that change nothing; use at most 10.
- One point per slide on one evolving picture, with consistent colour and shape meaning, arrows and highlights.
- Never bullets, status lists, tables or unconnected boxes.
- Use minimal plain-word labels on the thing named; no caption of what is already shown, and no fact twice.
- Never show as done what still waits on the user; show bugs found and fixed.
- Say when a visible change has no screenshot; never draw an uncaptured screen.
- Show what came of each thing the user asked for, and whether it is done, still running, failed or not checked;
  never invent a number or a result.

## Subtitles and render

- One subtitle of about ten words per slide states its point, in a fixed strip that never covers the slide, readable at chat size.
- Render a silent landscape video with motion, frames built from the slides (no screen recording) and subtitles burned in.
- Hold each slide at least 1 s per 3 newly added words; the first slide counts all its words, and text inside screenshots does not count.
- Check one frame per slide at chat size, measure each hold by matching frames to the slide (not still-frame detection), fix and re-render.
