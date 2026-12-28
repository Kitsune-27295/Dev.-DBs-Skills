# Editing footage and handing off a timeline

## Contents
- From long footage to an edit
- Editable handoff
- Time arithmetic
- Editor automation
- Resolve Fusion graphs

## From long footage to an edit

1. Transcribe, detect scene changes and silence (see [ffmpeg.md](ffmpeg.md)).
2. Decide structure from the transcript: segments to keep, order, dead sections. Output an edit list (`start,end,label`) the person can correct.
3. Cut from the list (re-encode), make low-resolution proxies for review (`scale=960:-2 -preset ultrafast -crf 28`), assemble.
4. Add only what is missing: overlays, captions, voice, music. Final pacing, grade and mix are the person's call.

Reframing per platform: 1920x1080 (16:9), 1080x1920 (9:16), 1080x1080 (1:1). Check each platform's current specification.

## Editable handoff

A flat MP4 freezes pacing and grade. When someone will keep editing, ship a timeline too:

- **FCPXML** (pick a version the target imports, such as 1.9; check current docs; Resolve: File > Import > Timeline): carries media references, offsets and format.
- **CMX3600 EDL**: cut points only, relinked by clip name; the universal fallback.

After writing either, import it and compare event count, total frames and media links.

## Time arithmetic

- NTSC rates are exact fractions: 23.976 is 24000/1001, 29.97 is 30000/1001, 59.94 is 60000/1001. Building on the decimal drifts over a long timeline.
- FCPXML times are rational strings (`1001/30000s`), quantized to whole frames. Accumulate integer frames, so the sequence length equals the sum of its clips.
- Never emit a zero-frame event: round to at least 1.
- Drop-frame timecode (29.97, 59.94) skips frame numbers each minute except every tenth; declare `FCM: DROP FRAME` or `NON-DROP FRAME` in the EDL. 23.976 is not drop-frame.
- Keep the reference's measured rhythm separate from the output frame rate.
- A planner that cycles through too few clips repeats footage. If repeats are not allowed, fail with the shortfall instead.

## Editor automation

- Save a versioned checkpoint and confirm the file exists before and after changing a live project.
- Overlapping effects need separate tracks; read back every start, end and duration before rendering.
- A created clip can still be silent (wrong note mapping, muted track, missing sample). Export and listen.
- Do not switch on upload or telemetry features to complete a creative task.

## Resolve Fusion graphs

- A `.setting` tool snippet has no MediaIn or MediaOut. Import with `TimelineItem.ImportFusionComp` into a new composition or a duplicated clip and wire both ends.
- The tool ID is `ChannelBoolean`; a wrong ID or input name yields a graph that does not do what its file name says. Read back connections after import.
- Restrained starting points that held up in one tested bundle: highlight glow with threshold about 0.7, gain about 0.1, clipping to frame; RGB fringe by offsetting red and blue about 0.001 of width in opposite directions with duplicated edges; edge halo from a Sobel/luminance mask.
- Watch for: blown highlights from stacked gain and glow, a green cast from channel remapping, black borders after translating the whole frame.
- Installers copy into the user's Fusion folders: refuse to overwrite a different file, verify the bytes after writing, and run only with the user's agreement.
- A static rectangle or edge mask neither detects nor follows a subject. Real tracking needs a tracker, and a stated behaviour for lost tracks (default: disable the effect until it recovers).

Check current Resolve scripting documentation; these points come from recorded runs, not repeated here.
