# Sources

Rewritten by task; no file or paragraph copied. `ecc` means `upstream/ecc/skills/`.

| Source | Contributed, or why not | Licence |
|---|---|---|
| `archive/skills/02-media-and-video/ffmpeg/` (SKILL.md, recipes) | Web baseline, trim and concat traps, probe first. Its `atempo` 0.5 to 2.0 limit was wrong for current FFmpeg and was corrected | MIT (repository) |
| `archive/skills/02-media-and-video/ffmpeg/references/sources.md`, `trigger-evals.md` | Provenance and trigger examples only; no rule | MIT (repository) |
| `ecc/manim-video/` (SKILL.md, `network_graph_scene.py`) | Scene planning and low-quality smoke test. The product-specific example scene was not used | MIT |
| `ecc/remotion-video-creation/` (SKILL.md, all rules and example components) | Remotion reference. Fixed: trim units, double spring delay. The Tailwind rule adds only the class-name ban | MIT |
| `ecc/taste/` (SKILL.md, genre taxonomy) | Decide direction first, beat math, one accent. The project's own song, palette and genre list were left out as personal | MIT |
| `ecc/taste-distillation/` (SKILL.md, all scripts and requirements; `__init__.py` is empty) | Measurement, LUT, plate and take-cutting lessons, restated; no code shipped. Its fal endpoint and price tables were not adopted (they age) | MIT |
| `ecc/tasteforge-video/SKILL.md` | Offline and dry-run boundary, strict provenance. Its packaged engine and CLI are product-bound | MIT |
| `ecc/ui-demo/SKILL.md` | Discover, rehearse, record; pacing; overlay rules | MIT |
| `ecc/video-editing/` (SKILL.md, Fusion settings, installers, READMEs, provenance) | Edit workflow, checkpoints, Fusion pitfalls and starting values. Preset files and hashes not shipped | MIT |
| `ecc/videodb/` (SKILL.md, all references, `ws_listener.py`) | Hosted-service reference. Its instruction to avoid local tools was not adopted | MIT |

FFmpeg statements marked as tested were run locally on 9.0.2 (2026-12).

Added from general knowledge, not from these sources: the Remotion licence note and FFmpeg `-nostdin` and filter-path escaping advice.

Review pass, 2026-12-28: Remotion trim, loop, pitch and licence rules from `remotion.dev/docs/media/video`,
`.../media/audio` and the licence pricing page; VideoDB legacy indexing note from `pypi.org/project/videodb`;
the still-overlay rule corrected after running it on FFmpeg 9.0.2.

## Executed 2026-12-29

All FFmpeg commands on FFmpeg 9.0.2 with generated media; `remotion render` and `remotion add` with Remotion
4.0.552 (Playwright image v1.66.1-noble); `manim -ql`/`-s` with Manim 0.22.1 (`python:3.13-slim`).
Not run: `manimgl`, paid video services (account and money).
