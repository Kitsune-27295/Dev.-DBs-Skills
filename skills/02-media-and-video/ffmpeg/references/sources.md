# Sources

Clean-room synthesis (ideas only, pack wording) from `ffmpeg` (`claude-code-video-toolkit`):
- Preserved Remotion/web compatibility flags (`-pix_fmt yuv420p`, `+faststart`, even-dimension scaling), re-encode vs `-c copy` keyframe warning, `setpts`/`atempo` chaining, heterogeneous `concat` normalization, and stream probing.
