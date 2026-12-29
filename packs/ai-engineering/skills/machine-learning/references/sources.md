# Sources

| Source | Contributed, or why nothing | Licence |
|---|---|---|
| `upstream/ecc/skills/ml-adoption-playbook` | heuristic first, decoupled boundary with fallback and flag, baseline before MLOps | MIT |
| `upstream/ecc/skills/mle-workflow` | prediction and data contracts, mistake costs, error loop, gates, operation; product tables and task simulations not carried; its example gate passed NaN (reproduced comparison semantics 2026-12-28) | MIT |
| `upstream/ecc/skills/pytorch-patterns` | loop, loader, checkpoint and precision pitfalls; corrected: its seed snippet does not make runs deterministic by itself, and averaging by batch count | MIT |

PyTorch statements were not executed (not installed). Text and code are rewritten.

## Executed 2026-12-29

Gate and seed function; PyTorch 2.16.0 CPU in `python:3.13-slim` (dropout under `no_grad`, shape warning, scaler,
checkpoint, `_orig_mod.`). This replaces the "not executed" note above. Not run: CUDA, distributed training.
