# Hosted video services (VideoDB)

Facts below come from a vendored copy of VideoDB SDK documentation; method names, limits and plans change, so check current docs. Nothing here was run.

## Contents
- Before using it
- Ingest and index
- Search
- Timeline editing
- Live streams and desktop capture

## Before using it

Uploading sends the user's media to a third party, and generation, dubbing, transcription and indexing can cost money: authorize first. Use FFmpeg when the work is local and simple. The user sets `VIDEO_DB_API_KEY`; do not read or write it. Setup: `pip install videodb python-dotenv` (`videodb[capture]` for desktop capture), then `videodb.connect()`.

## Ingest and index

- `coll = conn.get_collection()`; `coll.upload(url=...)` or `coll.upload(file_path=...)`.
- The `index_*` calls below are the legacy indexing API: the SDK's package page tells new applications to use
  `video.understand(...)` then `video.index(...)` (read 2026-12-28 for 0.5.5; check current docs).
- `video.index_spoken_words(force=True)` is safe to repeat.
- `video.index_scenes(...)` has no `force`; it raises if an index exists, and the message carries the existing ID.
- `conn.transcode(source_url, callback_url=..., ...)` is asynchronous and requires the callback.
- `video.reframe(start, end, target="vertical")` is slow: pass a short range or a `callback_url` (then it returns `None`).

## Search

- `video.search(...)` raises `InvalidRequestError` "No results found" instead of returning empty. Catch that message only; re-raise the rest.
- Scene search: `search_type=SearchType.semantic` with `index_type=IndexType.scene`, plus `scene_index_id` and a `score_threshold` around 0.3 to cut noise.
- Collection-wide search is semantic only.
- `results.compile()` returns a playable HLS URL. Treat stream URLs as shareable access to the footage.

## Timeline editing

- Two incompatible APIs: `videodb.timeline.Timeline` (`add_inline` takes video only; `add_overlay(t, asset)` for audio, image, text) and `videodb.editor` (tracks and clips, animated captions).
- Validate `0 <= start < end <= video.length`: negative values are accepted silently and produce broken output.
- Overlays sit at absolute times and do not move with inline clips; accumulate offsets yourself.
- `AudioAsset` mutes the other audio by default (`disable_other_tracks=True`).
- Not available in the timeline editor: transitions, speed changes, crop or zoom, colour work, volume levels, animated text outside the editor API, blank clips. Do those locally.

## Live streams and desktop capture

- RTSP/RTMP: `coll.connect_rtstream(url, name, store=True)`, `start()`, `stop()`, `generate_stream(start, end)` with Unix timestamps, `export()`.
- Check current docs for which platforms desktop capture supports. It records screen, microphone and system audio: tell everyone recorded and get consent.
- The process holding the capture client must stay alive; if it exits, recording stops silently. Stop capture, wait for the exported event, only then stop the event listener.
- Real-time results arrive over a WebSocket; persist events privately (they contain transcripts and screen descriptions) and reconnect with bounded retries. Authentication errors are fatal, not retryable.
- Alerts: create an event, attach it to an index; `callback_url` is required (empty string when only the WebSocket is used).
