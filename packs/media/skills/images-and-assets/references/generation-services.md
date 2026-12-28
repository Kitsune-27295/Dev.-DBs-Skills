# Generation services (image, video, audio)

Example provider: fal.ai through its MCP server or SDK. Model IDs, parameters, tool names and prices change quickly: search and fetch the model's current schema before promising anything. Nothing here was run.

## Contents
- Setup and gates
- Calling
- Media notes
- Code around a paid API

## Setup and gates
- fal hosts its own MCP server at `https://mcp.fal.ai/mcp-relay` and signs in through the browser (OAuth), billing
  that account (read 2026-12-28; check current docs). The SDK uses `FAL_KEY`, which the user sets; never write a
  key into a file you create or commit, a prompt or a log.
- Prefer the vendor's server. A third-party MCP package runs code on the user's machine: installing it needs their
  agreement, a pinned version and a look at its publisher.
- Before each paid run: model, count, resolution, duration and an estimated cost (`get_pricing`), then authorization. Video costs far more per run than stills.
- Uploading a source image, video or voice sample sends it to the provider: authorize that too.

## Calling
- Discover (`search_models`, `get_model_schema`), `upload_file` for inputs, then `run_model`, or `submit_job` with
  `check_job` and `get_job_result` for long jobs.
- Set and record the `seed` to iterate on a prompt; draft on a cheap model, finish on a better one.
- A timeout or lost reply may still have created a billed job. Check job status before submitting again; do not retry automatically.
- Parse the response by its documented key: a thumbnail URL downloads fine when you expected the asset.
- Download results only over HTTPS from the provider's hosts, with a size limit, into a temporary file renamed on success.

## Media notes
- **Video:** image-to-video is more controllable than text-to-video. Describe motion and camera, keep it short. Allowed durations and aspect ratios differ per model and may be rounded.
- **Reference conditioning:** one clean subject reference works better than a collage.
- **Speech:** voice cloning or imitating a real person needs that person's consent. Say when a voice is synthetic where it matters.
- **Sound and music:** check the licence of the output for the intended use.
- **3D from images:** a front view alone leaves the back invented; label extra views correctly or omit them. A preview image is not a mesh.

## Code around a paid API
- One function owns all network calls, with an explicit live-run switch and a dry run that needs no key.
- Keep endpoint IDs in one place; log no payloads, signed URLs or keys.
- Cache uploads by content; bound concurrency and spend.
